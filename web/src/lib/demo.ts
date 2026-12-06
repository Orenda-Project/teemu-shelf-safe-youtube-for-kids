/**
 * Sample videos for "Try with sample videos".
 * Every id below was checked with YouTube's oEmbed endpoint (HTTP 200) on 2026-12-06, and every
 * title and channel name is exactly what oEmbed returned. All come from official children's
 * education and entertainment channels. Durations were read from the player on 2026-12-06 (the player reports them again on every play).
 */
import type { Video } from './types'

interface DemoRow {
  id: string
  short: boolean
  title: string
  channel: string
  handle: string
  dur: number
}

const ROWS: DemoRow[] = [
  { id: 'XqZsoesa55w', short: false, title: 'Baby Shark Dance | #babyshark Most Viewed Video | Animal Songs | PINKFONG Songs for Children', channel: 'Baby Shark - Pinkfong Kids’ Songs & Stories', handle: '@Pinkfong', dur: 137 },
  { id: 'e_04ZrNroTo', short: false, title: 'Wheels on the Bus | @CoComelon Nursery Rhymes & Kids Songs', channel: 'Cocomelon - Nursery Rhymes', handle: '@CoComelon', dur: 229 },
  { id: 'mRzasmJ_RmU', short: false, title: 'Planets 101 | Planets Of Our Solar System | The Dr Binocs Show | Peekaboo Kidz', channel: 'Peekaboo Kidz', handle: '@Peekaboo_Kidz', dur: 2760 },
  { id: 'Z9mOrNcX4j0', short: false, title: 'Everything You Need To Know About Plants | Source Of Oxygen | The Dr Binocs Show | Peekaboo Kidz', channel: 'Peekaboo Kidz', handle: '@Peekaboo_Kidz', dur: 2251 },
  { id: 'lAmqsMQG3RM', short: false, title: 'Volcano | The Dr. Binocs Show | Learn Videos For Kids', channel: 'Peekaboo Kidz', handle: '@Peekaboo_Kidz', dur: 171 },
  { id: '8_q91cwRT-s', short: false, title: 'Alphabeats, ABC & Phonics Songs with Elmo and Friends! 🎵🎶 | 1 HOUR | Sesame Street', channel: 'Sesame Street', handle: '@SesameStreet', dur: 3769 },
  { id: 'TZEObQidVpg', short: false, title: 'Sesame Street: Elmo\'s Animal ABC\'s Compilation', channel: 'Sesame Street', handle: '@SesameStreet', dur: 3473 },
  { id: 'rHhSCO5-3Pg', short: false, title: 'Gorilla | Amazing Animals', channel: 'Nat Geo Kids', handle: '@natgeokids', dur: 107 },
  { id: '1lViKrWgTYk', short: false, title: 'Raccoon | Amazing Animals | Nat Geo Kids', channel: 'Nat Geo Kids', handle: '@natgeokids', dur: 107 },
  { id: '7IVHtph87pw', short: false, title: 'Lion vs. Giraffe vs. Zebra! | Whoa Factor | Nat Geo Kids', channel: 'Nat Geo Kids', handle: '@natgeokids', dur: 323 },
  { id: 'u5QHXd4up2Y', short: true, title: 'Sing the ABCs with Elmo! #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 69 },
  { id: 'u4heMK_sB7o', short: true, title: 'Elmo\'s Number of the Day is 3! #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 60 },
  { id: 'r65hiAj3k94', short: true, title: 'Counting Songs with Elmo! #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 173 },
  { id: 'nt9QGX4sUH4', short: true, title: 'Animals on the Farm! 🐄 🐔 🐎 #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 90 },
  { id: 'nq5rzG-LnSg', short: true, title: 'Peek-a-Boo Elmo! #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 9 },
  { id: 'p-h9HwHprRA', short: true, title: 'Elmo\'s Butterfly Friend 🦋 #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 105 },
  { id: 'oFolQoI7xmM', short: true, title: 'Puppies in the Park with Elmo! #sesamestreet', channel: 'Sesame Street', handle: '@SesameStreet', dur: 85 },
  { id: 'ItrBInyxET4', short: true, title: 'Peek-a-boo with a baby orangutan 🥰 #NatGeo #BabyAnimals #Shorts Video by Tim Laman', channel: 'National Geographic', handle: '@NatGeo', dur: 14 },
]

const key = (r: DemoRow) => r.handle.toLowerCase().replace(/[^a-z0-9]/g, '')

export function demoVideos(now: number): Video[] {
  return ROWS.map((r) => ({
    id: r.id,
    title: r.title,
    channel: r.channel,
    channelKey: key(r),
    handle: r.handle,
    short: r.short,
    durationSec: r.dur,
    fetchedAt: now,
  }))
}

export const DEMO_LONG_IDS = ROWS.filter((r) => !r.short).map((r) => r.id)
export const DEMO_SHORT_IDS = ROWS.filter((r) => r.short).map((r) => r.id)
