import { useCallback, useEffect, useRef, useState } from 'react'
import { YouTubePlayer } from '../ui/YouTubePlayer'
import { ChannelAvatar } from '../ui/Avatar'
import { ArrowLeftIcon, ChevronDownIcon, ChevronUpIcon, HomeIcon, ReplayIcon } from '../ui/Icons'
import { EmptyShelf } from './Home'
import { FavButton } from './FavButton'
import { usePlaytime } from '../lib/usePlaytime'
import { useStore } from '../lib/store'
import { cleanTitle } from '../lib/format'
import type { Profile, Video } from '../lib/types'

/** Builds this visit's finite list: starts at the tapped Short, wraps once through the rest, cut to the per-session count. */
function buildSession(shorts: Video[], startId: string | undefined, count: number): Video[] {
  const at = Math.max(0, shorts.findIndex((v) => v.id === startId))
  return [...shorts.slice(at), ...shorts.slice(0, at)].slice(0, Math.max(1, count))
}

export function Reel({ profile, shorts, startId }: { profile: Profile; shorts: Video[]; startId?: string }) {
  const { setVideoDuration } = useStore()
  const track = usePlaytime(profile.id)
  const [session] = useState(() => buildSession(shorts, startId, profile.shortsPerSession))
  const [index, setIndex] = useState(0)
  const [ended, setEnded] = useState(false)
  const [round, setRound] = useState(0)
  const [blocked, setBlocked] = useState(false)

  const total = session.length
  const done = index >= total
  const current = session[index]

  const move = useCallback(
    (delta: number) => {
      setIndex((i) => Math.min(Math.max(i + delta, 0), total))
      setEnded(false)
      setBlocked(false)
      setRound(0)
    },
    [total],
  )

  // Wheel, swipe and arrow keys. They work on everything except the player itself, which is a cross-origin iframe
  // that keeps its own events, so the buttons below are always there too.
  const page = useRef<HTMLDivElement>(null)
  useEffect(() => {
    const el = page.current
    if (!el) return
    let lock = 0
    let startY = 0
    const wheel = (e: WheelEvent) => {
      if (Math.abs(e.deltaY) < 20 || Date.now() < lock) return
      lock = Date.now() + 700
      move(e.deltaY > 0 ? 1 : -1)
    }
    const ts = (e: TouchEvent) => (startY = e.touches[0].clientY)
    const te = (e: TouchEvent) => {
      const dy = startY - e.changedTouches[0].clientY
      if (Math.abs(dy) > 56) move(dy > 0 ? 1 : -1)
    }
    const key = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement
      if (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA') return
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') move(1)
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') move(-1)
    }
    el.addEventListener('wheel', wheel, { passive: true })
    el.addEventListener('touchstart', ts, { passive: true })
    el.addEventListener('touchend', te, { passive: true })
    window.addEventListener('keydown', key)
    return () => {
      el.removeEventListener('wheel', wheel)
      el.removeEventListener('touchstart', ts)
      el.removeEventListener('touchend', te)
      window.removeEventListener('keydown', key)
    }
  }, [move])

  if (total === 0) return <EmptyShelf pid={profile.id} title="No Shorts yet" text="A grown-up chooses the Shorts that go here. Ask one to add some." />

  return (
    <div className="reel" ref={page}>
      <div className="reel-frame">
        {done ? (
          <ReelPanel title="That’s all" text={`You watched ${total} ${total === 1 ? 'Short' : 'Shorts'}. Time to do something else.`}>
            <a className="btn btn-primary" href={`#/c/${profile.id}`}>
              <ArrowLeftIcon size={20} /> Back to shelf
            </a>
          </ReelPanel>
        ) : blocked ? (
          <ReelPanel title="This one can’t play here" text="The owner does not allow it outside YouTube.">
            <button className="btn btn-primary" onClick={() => move(1)}>Next</button>
          </ReelPanel>
        ) : ended ? (
          <ReelPanel title="All done" text="Swipe or press Next for another one.">
            <button className="btn btn-primary" onClick={() => move(1)}>
              {index + 1 >= total ? 'Finish' : 'Next Short'}
            </button>
            <button
              className="btn btn-secondary"
              onClick={() => {
                setEnded(false)
                setRound((r) => r + 1)
              }}
            >
              <ReplayIcon size={20} /> Watch again
            </button>
          </ReelPanel>
        ) : (
          <YouTubePlayer
            key={`${current.id}:${round}`}
            videoId={current.id}
            onState={(_, playing) => track(playing)}
            onEnded={() => setEnded(true)}
            onError={(c) => (c === 101 || c === 150 || c === 100 || c === 5 ? setBlocked(true) : undefined)}
            onDuration={(d) => setVideoDuration(current.id, d)}
          />
        )}
      </div>

      {/* Beside the video on desktop, in a thin band under it on phones. Never over the player. */}
      <div className="reel-rail">
        <ReelInfo current={current} done={done} index={index} total={total} />
        <div className="reel-actions">
          <button className="rail-btn" onClick={() => move(-1)} disabled={index === 0} aria-label="Previous Short">
            <span className="round-btn"><ChevronUpIcon size={28} /></span>
            <span className="rail-label">Previous</span>
          </button>
          <button className="rail-btn rail-primary" onClick={() => move(1)} disabled={done} aria-label="Next Short">
            <span className="round-btn round-btn-primary"><ChevronDownIcon size={28} /></span>
            <span className="rail-label">Next</span>
          </button>
          {current && !done ? <FavButton profile={profile} videoId={current.id} variant="round" /> : <span className="rail-btn rail-ghost" aria-hidden="true" />}
          <a className="rail-btn" href={`#/c/${profile.id}`} aria-label="Back to home">
            <span className="round-btn"><HomeIcon size={26} /></span>
            <span className="rail-label">Home</span>
          </a>
        </div>
      </div>
    </div>
  )
}

function ReelPanel({ title, text, children }: { title: string; text: string; children: React.ReactNode }) {
  return (
    <div className="stage-panel reel-panel">
      <img src="./teemu/teemu-waving.png" alt="" width={112} height={112} />
      <h2>{title}</h2>
      <p>{text}</p>
      <div className="stage-actions">{children}</div>
    </div>
  )
}

function ReelInfo({ current, done, index, total }: { current?: Video; done: boolean; index: number; total: number }) {
  return (
    <div className="reel-info">
      {current && !done ? (
        <>
          <ChannelAvatar name={current.channel} url={current.avatarUrl} size={36} />
          <div className="reel-text">
            <p className="reel-title">{cleanTitle(current.title)}</p>
            <p className="reel-sub">
              {current.channel} · {index + 1} of {total}
            </p>
          </div>
        </>
      ) : (
        <p className="reel-sub">
          {total} of {total}
        </p>
      )}
    </div>
  )
}
