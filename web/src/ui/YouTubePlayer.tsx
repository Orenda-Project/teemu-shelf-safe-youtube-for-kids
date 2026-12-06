import { useEffect, useRef, useState } from 'react'

/* Minimal typings for the parts of the official IFrame Player API we use. */
interface YTPlayer {
  destroy(): void
  getDuration(): number
  playVideo(): void
}
interface YTEvent {
  data: number
  target: YTPlayer
}
interface YTNamespace {
  Player: new (el: HTMLElement, opts: unknown) => YTPlayer
}
declare global {
  interface Window {
    YT?: YTNamespace
    onYouTubeIframeAPIReady?: () => void
  }
}

export const PlayerState = { UNSTARTED: -1, ENDED: 0, PLAYING: 1, PAUSED: 2, BUFFERING: 3, CUED: 5 } as const

let apiPromise: Promise<YTNamespace> | null = null

/** Loads https://www.youtube.com/iframe_api once. */
function loadApi(): Promise<YTNamespace> {
  if (window.YT?.Player) return Promise.resolve(window.YT)
  if (apiPromise) return apiPromise
  apiPromise = new Promise<YTNamespace>((resolve, reject) => {
    const prev = window.onYouTubeIframeAPIReady
    window.onYouTubeIframeAPIReady = () => {
      prev?.()
      if (window.YT) resolve(window.YT)
    }
    const s = document.createElement('script')
    s.src = 'https://www.youtube.com/iframe_api'
    s.async = true
    s.onerror = () => {
      apiPromise = null
      reject(new Error('The YouTube player script could not load.'))
    }
    document.head.appendChild(s)
  })
  return apiPromise
}

export interface PlayerProps {
  videoId: string
  autoplay?: boolean
  /** Fires on every player state change; `playing` is true only in the PLAYING state. */
  onState?: (state: number, playing: boolean) => void
  onEnded?: () => void
  /** YouTube error codes: 101 and 150 mean the owner blocks embedding. */
  onError?: (code: number) => void
  onDuration?: (sec: number) => void
}

/**
 * The official embedded player (youtube-nocookie.com) through the IFrame API.
 * Nothing is ever drawn on top of it: the parent decides what sits beside or after it.
 */
export function YouTubePlayer({ videoId, autoplay = true, onState, onEnded, onError, onDuration }: PlayerProps) {
  const box = useRef<HTMLDivElement>(null)
  const cb = useRef({ onState, onEnded, onError, onDuration })
  cb.current = { onState, onEnded, onError, onDuration }
  const [loadError, setLoadError] = useState('')

  useEffect(() => {
    const host = box.current
    if (!host) return
    let player: YTPlayer | null = null
    let dead = false
    setLoadError('')
    loadApi()
      .then((YT) => {
        if (dead || !box.current) return
        const mount = document.createElement('div')
        box.current.appendChild(mount)
        player = new YT.Player(mount, {
          host: 'https://www.youtube-nocookie.com',
          videoId,
          width: '100%',
          height: '100%',
          playerVars: {
            autoplay: autoplay ? 1 : 0,
            playsinline: 1,
            rel: 0,
            modestbranding: 1,
            fs: 1,
            enablejsapi: 1,
            origin: window.location.origin,
          },
          events: {
            onReady: (e: YTEvent) => {
              const d = e.target.getDuration()
              if (d > 0) cb.current.onDuration?.(d)
            },
            onStateChange: (e: YTEvent) => {
              cb.current.onState?.(e.data, e.data === PlayerState.PLAYING)
              if (e.data === PlayerState.PLAYING) {
                const d = e.target.getDuration()
                if (d > 0) cb.current.onDuration?.(d)
              }
              if (e.data === PlayerState.ENDED) cb.current.onEnded?.()
            },
            onError: (e: YTEvent) => cb.current.onError?.(e.data),
          },
        })
      })
      .catch((err: Error) => !dead && setLoadError(err.message))
    return () => {
      dead = true
      cb.current.onState?.(PlayerState.PAUSED, false)
      try {
        player?.destroy()
      } catch {
        /* already gone */
      }
      host.replaceChildren()
    }
  }, [videoId, autoplay])

  return (
    <div className="player" ref={box} data-testid="player">
      {loadError && <p className="player-error">{loadError} Check your internet connection and try again.</p>}
    </div>
  )
}
