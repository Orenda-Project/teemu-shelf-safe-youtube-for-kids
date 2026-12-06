import { AVATAR_COLORS } from '../lib/types'

export function ProfileAvatar({ name, color, size = 40 }: { name: string; color: string; size?: number }) {
  const c = AVATAR_COLORS[color] ?? AVATAR_COLORS.blue
  return (
    <span className="avatar" style={{ width: size, height: size, background: c.bg, color: c.fg, fontSize: Math.max(12, size * 0.42) }} aria-hidden="true">
      {name.trim().charAt(0).toUpperCase() || '?'}
    </span>
  )
}

const CHANNEL_HUES = ['#3860C1', '#0F7B3F', '#6B54C4', '#B02A5B', '#2F7D8C', '#475569']

/** Channel avatar: the real picture when the Data API gave one, otherwise the first letter on a steady colour. */
export function ChannelAvatar({ name, url, size = 36 }: { name: string; url?: string; size?: number }) {
  if (url) return <img className="avatar" src={url} width={size} height={size} alt="" loading="lazy" referrerPolicy="no-referrer" />
  let h = 0
  for (const ch of name) h = (h * 31 + ch.charCodeAt(0)) >>> 0
  return (
    <span className="avatar" style={{ width: size, height: size, background: CHANNEL_HUES[h % CHANNEL_HUES.length], color: '#fff', fontSize: Math.max(12, size * 0.42) }} aria-hidden="true">
      {name.trim().charAt(0).toUpperCase() || '?'}
    </span>
  )
}
