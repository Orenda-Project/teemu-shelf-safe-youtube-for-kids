# kids-safe-video

A Taleemabad product: a video app where **parents decide what their child watches**. The parent adds YouTube channel, playlist or video links. The child sees only those, with no feed, no recommendations, no autoplay, no Shorts and no endless scroll. It replaces opening the YouTube app.

## Status (read this first)

**Nothing is built yet.** No app code exists. What exists so far:

| Done | Where |
|---|---|
| Idea written down | this README |
| Competitor research: 11 apps, what each provides | [docs/competitor-research.md](docs/competitor-research.md) |
| Feature pool (14 ideas taken from those apps) | same file |
| Gaps no app covers (our opening) | same file, and below |

| Not decided yet | Notes |
|---|---|
| Product name and brand (Rumi or Taleemabad) | `kids-safe-video` is a working repo name only |
| Platform | Suggested: Android first |
| Age range | Toddlers or 6-12 |
| Tech stack | Not chosen |
| v1 scope | Suggestion below |

Competitor facts come from App Store / Play Store listings (developer marketing), not hands-on testing.

## The idea

1. Parent pastes a channel, playlist or video URL.
2. The link goes into a child profile's approved library.
3. The child opens the app and sees only the approved library.
4. The parent controls everything from a PIN-protected area (and later a web dashboard).

## Suggested v1

- Default-deny whitelist: nothing plays unless approved
- Paste-a-link to add channels, playlists or single videos
- Child profiles with separate libraries
- Parent PIN on settings
- No Shorts, recommendations, autoplay, comments or endless scroll
- Playback through YouTube's official player (not re-streaming)
- Urdu and English UI

## Where we can beat existing apps

- **Android first.** Most competitors are iOS only.
- **Urdu / Pakistan context.** No Urdu UI or vetted Urdu channel packs seen.
- **Taleemabad learning content** in the same app.
- **Reel-style swipe feed made only of approved links.** None found. Risk: it recreates the scroll habit, so it needs a deliberate end-of-feed.
- **Offline downloads** for low-connectivity homes (needs own or licensed content, not YouTube).

## Competitors studied

WhitelistVideo, Streamu, Kivvie, Visor, VidCove, WatchSafe, FamilyTube, Channel Lab, CapiBrowser, YouApprove, YouTube Kids ("Approved content only" mode). Details, prices and sources: [docs/competitor-research.md](docs/competitor-research.md).

## Open questions

- Name and brand
- Android only or both platforms
- Age range
- YouTube terms: use the official embedded player; do not download or re-stream
- Children's data: collect the minimum; watch history is sensitive

## Next step

Decide the open questions above, then write the MVP spec in `docs/`.
