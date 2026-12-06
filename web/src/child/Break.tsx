import { formatMinutes } from '../lib/format'
import type { Profile } from '../lib/types'

/** "Time for a break": replaces the whole child screen (so no player can be on it). */
export function BreakScreen({ profile }: { profile: Profile }) {
  return (
    <main className="break">
      <img src="./teemu/teemu-waving.png" alt="" width={200} height={200} />
      <h1>Time for a break</h1>
      <p>
        {profile.name}, you have watched your {formatMinutes(profile.dailyLimitMin * 60)} for today. Go play, draw or read, and come back tomorrow.
      </p>
      <div className="stage-actions">
        <a className="btn btn-primary" href={`#/gate/bonus/${profile.id}`}>
          Grown-up: add 5 minutes
        </a>
        <a className="btn btn-secondary" href="#/">
          Switch child
        </a>
      </div>
    </main>
  )
}
