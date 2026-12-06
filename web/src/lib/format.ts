export function formatDuration(sec?: number): string {
  if (!sec || sec <= 0) return ''
  const h = Math.floor(sec / 3600)
  const m = Math.floor((sec % 3600) / 60)
  const s = Math.floor(sec % 60)
  return h ? `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}` : `${m}:${String(s).padStart(2, '0')}`
}

export function formatMinutes(sec: number): string {
  const m = Math.max(0, Math.round(sec / 60))
  return m === 1 ? '1 minute' : `${m} minutes`
}

/** Strips trailing hashtags that clutter titles ("... #sesamestreet"). */
export function cleanTitle(title: string): string {
  return title.replace(/(\s+#[\p{L}\p{N}_]+)+\s*$/u, '').trim() || title
}
