# Teemu Shelf: safe kids videos, chosen by parents

**Teemu Shelf is a planned open-source Android app that works with YouTube. It is a parental control whitelist: parents paste approved channels, playlists, videos and Shorts, and the child sees only that library: a shelf of long videos and, if the parent turns it on, a Shorts reel. The reel is the swipe experience children like, with the parent choosing every Short and setting the limits. No recommendations, no endless scroll: the shelf has a last page and the reel has a last Short.** It is a kids video app made by [Taleemabad](https://taleemabad.com) [to confirm: Taleemabad web address]. Free, no ads, no accounts, no analytics of our own. Videos play in YouTube's own player.

> Not affiliated with or endorsed by YouTube or Google.

<table>
<tr>
<td valign="top"><img src="docs/design/screens/child-shelf-big-412x915.png" width="190" alt="Design mockup: the child's shelf of approved channels"><br><sub>The child's shelf</sub></td>
<td valign="top"><img src="docs/design/screens/child-player-412x915.png" width="190" alt="Design mockup: the video player with controls beside it"><br><sub>Playing a video</sub></td>
<td valign="top"><img src="docs/design/screens/child-all-done-412x915.png" width="190" alt="Design mockup: the All done screen after a video"><br><sub>All done</sub></td>
<td valign="top"><img src="docs/design/screens/parent-add-link-412x915.png" width="190" alt="Design mockup: a parent adds a link"><br><sub>A parent adds a link</sub></td>
</tr>
</table>

These are design mockups drawn in HTML, not screenshots of a working app. The app does not exist yet. All screens and sizes are in [docs/DESIGN.md](docs/DESIGN.md).

> **Picking this up?** Read [docs/HANDOFF.md](docs/HANDOFF.md) first: current state, what was checked, and the next steps.

## Status

**Pre-code: research, a plan and design mockups exist; the first step is a one-week test of the player (see the [roadmap](docs/PLAN.md#9-roadmap)). Help today: [CONTRIBUTING.md](CONTRIBUTING.md#good-first-contributions-today).**

There is no app code, no APK and nothing on Google Play.

What exists today:

| What | Where |
|---|---|
| Research: rules, tech options, competitors, naming, child-friendly UI | [docs/research/](docs/research/README.md) |
| Product plan, with the roadmap in section 9 | [docs/PLAN.md](docs/PLAN.md) |
| Design: screens, tokens, Teemu artwork | [docs/DESIGN.md](docs/DESIGN.md) and `docs/design/` |
| Draft store listing (English and Urdu) | [docs/STORE-LISTING.md](docs/STORE-LISTING.md) |
| Draft privacy policy (needs legal review) | [PRIVACY.md](PRIVACY.md) |
| Contributor files (licence, conduct, security, templates) | this repository |

What does not exist yet: any Kotlin or Compose code, any test, a YouTube API key, a Play Console listing, or Urdu text that a native speaker has reviewed.

The research notes are drawn from store listings and policy pages. We have not installed any competitor app.

## Why it exists

Many parents want their child to watch a few good YouTube channels, not whatever the feed serves next. YouTube Kids has an "approved content only" mode, but parents say adding channels to it is hard (the research found reviews that say so). The whitelist apps we found limit the free tier or charge, and none of them lists Urdu. We want a free, open, Android-first option that works in English and Urdu, and that keeps our own data on the phone.

## How it will work

1. A parent pastes a YouTube channel, playlist or video link (or shares it from the YouTube app).
2. The link goes into a child's approved library, behind a parent PIN.
3. The parent switches to child mode. The child sees big pictures of the approved channels and nothing else.
4. A tap plays the video in YouTube's official player. When it ends, the app shows its own "All done" screen. Nothing plays automatically. For a source the parent set to play in order, the child can press a "Next episode" button.

## Planned features

In brief (full detail and priorities in [docs/PLAN.md](docs/PLAN.md)):

Planned for v1.0:

- Approved library only. Nothing plays unless a parent added it. Only videos YouTube marks "made for kids" (owner decision pending, see the plan).
- Paste a link, or share from the YouTube app, for channels, playlists, single videos and Shorts.
- A Shorts reel per child (off until the parent turns it on): swipe to the next Short, only parent-approved Shorts, a per-session count (default 10) ending on a "That's all" card, a separate daily Shorts limit, a rest gap between sessions and an optional breathe break.
- Lots of friendly motion on the child side (Teemu, tiles, page turns, the reel), never over the video and never as a reward for watching more. It follows Android's "Remove animations" setting and a parent "Less motion" switch.
- Up to 4 child profiles, each with its own library, daily time limit and layout. There are two age bands: Little (ages 3 to 5) and Big (ages 6 to 12).
- An "All done" screen after every video. Nothing plays automatically. For a source set to "Play in order", the child can press a "Next episode" button.
- A parent area behind a hold-and-PIN gate, with a recovery code.
- Daily time limit per child, and the video resumes where the child left off.
- Screen pinning each time kid mode starts. It makes leaving the app harder, not impossible: a child can learn to unpin, and without pinning a link inside the YouTube player can open the YouTube app. We do not hide or disable YouTube's links, because YouTube's rules forbid it.
- Playback through YouTube's official embedded player only.
- English and Urdu, including right-to-left layout.
- Library backup and move to another phone by a file.
- Our own data stays on the device. YouTube's player receives data when a video plays, as on any app that embeds YouTube.

Not in v1.0 (planned for v1.1 or later): bedtime window, starter and Urdu channel packs, QR export, home-screen (launcher) mode, recorded voice and a night look. See section 4.8 of the plan.

## What it will never do

- No ads and no ad SDKs. No analytics. No accounts. Our code sends no child data anywhere. (YouTube's player receives data when it plays a video; the privacy policy says so.)
- No hiding, blocking or disabling of YouTube's ads or of the links inside YouTube's player.
- No recommendations, comments or endless scroll, and no Shorts the parent did not pick. Nothing starts by itself: "Next episode" appears only for a source the parent set to play in order, and the child presses it; in the reel the child swipes or presses Next. The reel ends after the session count (default 10) with a "That's all" card, and wraps again within that count only if the parent turned on replay.
- No downloading or extracting YouTube video (NewPipe or yt-dlp style), and no offline copies of YouTube video.
- No overlay in front of the player.
- No background or audio-only play.
- No claim that it is "100% safe" or that a child cannot leave the app. A parent chooses the channels. We do not review them, and a channel can have videos a parent would not like.

The reasons are in [CONTRIBUTING.md](CONTRIBUTING.md#policy-rules-and-why-they-exist).

## How it compares

Based on store listings and web pages read on 2026-11-30, **not on hands-on tests**. Listings are marketing and may be out of date. "?" means we did not find it. Full notes and sources: [docs/research/competitors-deep.md](docs/research/competitors-deep.md).

| App | Android | Free tier | Add by pasting a link | Urdu | Open source |
|---|---|---|---|---|---|
| Teemu Shelf (planned) | Yes | Free, no limits | Yes | Yes | Yes (MIT) |
| WhitelistVideo | Yes | 1 child, 2 channels | ? | No | No |
| Streamu | Yes | 14-day trial only | Yes (newer version) | No | No |
| Kivvie | Yes | 1 child, 5 channels | Yes (video link) | No | No |
| WatchSafe | Yes | None | ? | No | No |
| TinyTuber Kids | Yes | 1 child, 20 videos | Yes | ? | No |
| YouTube Kids, "approved content only" | Yes | Free | No (share from YouTube) | Yes | No |
| degipe/YouTubeWhitelist | Yes | Free | Yes | ? | Yes (GPL-3.0) |

The "Teemu Shelf" row is a goal, not a result.

## Tech stack

Planned, not yet in code:

- Kotlin and Jetpack Compose
- [android-youtube-player](https://github.com/PierfrancescoSoffritti/android-youtube-player) (MIT) around YouTube's official IFrame player
- Room for local storage, and Preferences DataStore for settings and the PIN hash
- Retrofit for the YouTube Data API v3 (channel, playlist and video lookups), Hilt for dependency injection, Coil for pictures
- WorkManager for the daily refresh of cached details
- Android screen pinning (`startLockTask`) for kid mode

Details and the reasons for each choice: [docs/PLAN.md](docs/PLAN.md) section 6 and [docs/research/policy-and-tech.md](docs/research/policy-and-tech.md).

## Project layout

Today:

```
README.md  CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md  PRIVACY.md  LICENSE
.github/                  issue forms and pull request template
docs/
  PLAN.md                 product plan
  DESIGN.md               design direction and screens
  STORE-LISTING.md        draft Google Play text
  design/                 mockups and Teemu artwork
  research/               what we read before planning (see its README)
```

Planned, once code starts (the dependency rules are in [docs/PLAN.md](docs/PLAN.md) §6):

```
app/                      entry points, navigation, dependency injection
feature/child/            child screens and the playback state machine
feature/parent/           parent screens: setup, gate, library, profiles, settings
core/domain/              pure Kotlin: models, link parser, time limits, PIN hashing
core/data/                Room, DataStore (including PIN storage), repositories, refresh job
core/network/             YouTube Data API client and API key
core/player/              the only wrapper around the official player
core/platform/            screen pinning, WebView check, diagnostics log
core/designsystem/        theme and components from docs/DESIGN.md
core/testing/             fakes for tests
```

## How to contribute

You can help today without writing code: check research claims, review the Urdu text, review the design, read the policies. See [CONTRIBUTING.md](CONTRIBUTING.md). Please read the [code of conduct](CODE_OF_CONDUCT.md). To report a way a child could escape the app or see unapproved content, follow [SECURITY.md](SECURITY.md).

## Roadmap

The roadmap is in [docs/PLAN.md](docs/PLAN.md#9-roadmap) (milestones M0 to v1.0, each with an exit test). [docs/ROADMAP.md](docs/ROADMAP.md) points there.

## Licence

[MIT](LICENSE). Copyright 2026 Taleemabad.

## Credits

Teemu Shelf is a [Taleemabad](https://taleemabad.com) project [to confirm: Taleemabad web address]. Teemu is Taleemabad's green parrot mascot.

The research reads from the public documentation of Google and YouTube, and from the store listings of the apps named above. We link to them as sources only.

Teemu Shelf is not affiliated with, endorsed by or sponsored by YouTube or Google. YouTube is a trademark of Google LLC.
