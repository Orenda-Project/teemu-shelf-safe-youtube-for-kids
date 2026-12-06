# Handoff: where we are and what to do next

Last updated: 2026-12-06. Read this first when picking the project back up.

## State

- **Web app first (owner, 2026-12-06).** `web/` is a working Vite + React app: parent gate, child profiles, add-by-link, YouTube-like home, watch page, Shorts reel, daily limit. See `web/README.md`. Android comes after the web app.
- Three critic rounds against live YouTube screenshots: after round 2 the critics preferred ours on 7 of 8 watch and Shorts comparisons. Channel and playlist adding is written but not yet run against the real Data API (needs a key).
- The plan is `docs/PLAN.md`. Its box at the top lists the decisions the owner must make.
- The design is `docs/DESIGN.md`: 36 screens at five sizes in `docs/design/screens/`, motion previews in `docs/design/motion/`.
- The repo is private. Before it is made public, the git history must be squashed (the first commit holds a personal first name) and the contact placeholders filled.

## What was checked, and what was not

| Checked | Result |
|---|---|
| Mockup layout script (`python3 docs/design/check.py`) | 0 findings on 180 renders (run 2026-11-30) |
| Blind comparison of the first 23 screens with PBS Kids, Khan Academy Kids and YouTube Kids store screenshots | Round 1 split, round 2 both judges chose ours. Judges were AI agents; the reference images are mostly marketing frames |
| Plan against YouTube's Developer Policies text | Reviewed once by an AI reviewer, then revised. The revised plan and the Shorts sections were not re-reviewed |
| Shorts reel screens | Reviewed once by one AI critic and fixed. Not re-judged |

Not done: no test with children, no real phone, no lawyer, no native Urdu reader, no answer from YouTube.

## Next session

1. Test channel and playlist adding with a real YouTube Data API key.
2. Put the web app online (GitHub Pages or Netlify) once the owner says where.
3. Then the Android steps below.

## Android (after the web app)

Work in this order. Each step maps to the roadmap in `docs/PLAN.md` section 9.

1. **M0, repo and skeleton.** Create the Gradle project (Kotlin, Jetpack Compose, target API 36) with the modules in plan section 6.1, the dependency rule check, CI (unit tests, lint, permission check), and empty screens. This needs no owner decision.
2. **M1, spikes.** Build a throwaway screen with `android-youtube-player` and answer the open questions on a real phone:
   - Does `play()` work after a tile tap?
   - How long are end-of-video and pause suggestions visible, and does the early-pause guard hide them?
   - What does each link inside the player do, with and without screen pinning?
   - Do Shorts play in the embedded player and fill a 9:16 frame? How fast is swipe to first frame?
   - What share of a sample of learning and Urdu channels, and of Shorts, is marked made for kids?
   Write the results into `docs/research/` and update the plan.
3. Only then start M2 (library core).

M0 can use a placeholder package id and no API key. M1 needs a YouTube Data API key in `local.properties` (never committed).

## Decisions waiting on the owner

1. Made-for-Kids videos only in v1.0? (Plan recommends yes. The M1 spike measures what it excludes.)
2. Send YouTube the written question in plan section 5.6?
3. Package id (`com.taleemabad.teemushelf` proposed), and who owns the Google Cloud project and the Play account.
4. Keep the in-app name "Shorts", or use a neutral word such as "Clips"? ("Shorts" is YouTube's product name.)
5. Default limits: 60 minutes a day overall, 10 Shorts a session, 15 Shorts minutes a day. Change if wanted.
6. Who supplies animated Teemu art (the repo has four still poses).
7. Native review of the Urdu text, and legal review of `PRIVACY.md`.

## Useful commands

```bash
python3 docs/design/tools/gen.py      # regenerate the HTML mockups
python3 docs/design/check.py          # render and check all screens (takes several minutes)
python3 docs/design/tools/record.py   # re-record the motion previews
```
