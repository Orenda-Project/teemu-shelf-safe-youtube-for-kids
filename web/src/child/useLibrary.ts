import { useMemo } from 'react'
import { useStore, videoIsShort } from '../lib/store'
import type { Profile, Video } from '../lib/types'

export interface ChannelEntry {
  key: string
  name: string
  avatarUrl?: string
  handle?: string
  count: number
}

/** What one child may see, split into the long-video shelf and the Shorts reel. */
export function useLibrary(profile: Profile) {
  const { state, videosFor } = useStore()
  return useMemo(() => {
    const all = videosFor(profile.id)
    const long = all.filter((v) => !videoIsShort(v))
    const shorts = profile.shortsEnabled ? all.filter(videoIsShort) : []
    const map = new Map<string, ChannelEntry>()
    for (const v of [...long, ...shorts]) {
      const e = map.get(v.channelKey)
      if (e) {
        e.count++
        e.avatarUrl ??= v.avatarUrl
      } else map.set(v.channelKey, { key: v.channelKey, name: v.channel, avatarUrl: v.avatarUrl, handle: v.handle, count: 1 })
    }
    const avatarOf = (key: string) => map.get(key)?.avatarUrl
    return { long, shorts, channels: [...map.values()], avatarOf }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [state.sources, state.videos, profile.id, profile.shortsEnabled])
}

export type { Video }
