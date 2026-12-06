import { Logo } from '../ui/Logo'
import { ProfileAvatar } from '../ui/Avatar'
import { LockIcon } from '../ui/Icons'
import type { Profile } from '../lib/types'

export function Picker({ profiles }: { profiles: Profile[] }) {
  return (
    <main className="picker">
      <Logo size={40} />
      <h1>Who’s watching?</h1>
      <ul className="picker-list">
        {profiles.map((p) => (
          <li key={p.id}>
            <a href={`#/c/${p.id}`} className="picker-item">
              <ProfileAvatar name={p.name} color={p.color} size={112} />
              <span>{p.name}</span>
            </a>
          </li>
        ))}
      </ul>
      <a className="btn btn-quiet" href="#/gate/parent/-">
        <LockIcon size={20} /> Grown-ups
      </a>
    </main>
  )
}
