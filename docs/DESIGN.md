# Teemu Shelf: design

**Status: a proposal. Nothing is built and nothing has been tested with children.** The mockups are HTML and CSS, rendered with Chrome at five sizes. They are for the owner to approve the look and for contributors to build from. Sizes in this document are `dp` for Android; the mockups treat 1 CSS pixel as 1 dp.

Read with: [`research/kids-ui-research.md`](research/kids-ui-research.md) (called KUR below), [`PLAN.md`](PLAN.md) (the product plan; where the two disagree, PLAN wins, see section 11) and the Taleemabad brand skill.

## Contents

1. Design goals and evidence
2. Child flow and parent flow
3. Screen by screen
4. Design tokens
5. Component inventory
6. Accessibility
7. Calm design rules
8. Checks that were run
9. How to contribute a design change
10. Open questions
11. How this design relates to PLAN.md and to KUR

---

## 1. Design goals and evidence

The direction is **Teemu’s Shelf**, chosen in KUR section 6: finite pages of big picture tiles on a blue floor, Teemu the green parrot as guide, a real stop after every video. This document does not redo that choice. It turns it into screens and tokens.

| Goal | Why | Where it shows |
|---|---|---|
| Big, few, finite | NN/g: 2 cm targets for young children; tap and swipe work for all ages, scroll and drag do not (KUR 2.1). | 4 to 9 tiles a page, page dots, no vertical scroll on any child screen. |
| Pictures before words | Pre-readers; Khan Academy Kids library pattern (KUR 1). | Picture first, name second; every tile picture is a 4:3 crop. |
| A real ending | Hiniker 2018: autoplay tempts preschoolers; Radesky 2022: manipulative features are common (KUR 2.5). | "All done" card, no autoplay, Rest screen. |
| Nothing over the player | YouTube Required Minimum Functionality forbids overlays (PLAN 3 and 5). | Controls in bands beside or below the player; the player is removed before the All done or Paused screen. |
| No lures, no guilt | Radesky 2022. | No streaks, no pulsing, Teemu only reacts. See section 7. |
| The parent area is a different room | Adults want to finish a task. | White floor, Poppins, 48 px targets, behind hold and PIN. |
| Works on cheap phones, in Urdu | Low-end Android, right to left. | Static pictures, flat colour, no shadows, mirrored layout. |
| Readable | WCAG 1.4.3 and 1.4.11 (KUR 2.4). | Every pair in section 4.1 is measured. |

Where this design goes beyond KUR, because the checks found problems:

- KUR 7.3 has controls that appear over a full-screen player, and KUR 8 has a card sliding over the last frame. Both put views in front of the player. They are replaced (PLAN C4 and section 5).
- KUR gives 112 dp targets to Little children and 56 dp to Big. The mockups use 64 dp as the floor for every child control (lock, arrows, seek knob) and 72 to 112 dp for primary controls.

## 2. Flows

### 2.1 Child flow

1. **Kid mode starts.** When a parent taps "Back to child mode", or the app reopens in kid mode after a restart, the app asks Android to pin itself (the prompt is drawn on the parent side: "Pin Teemu Shelf to help your child stay here"). If the parent declines, kid mode still opens. Then: with more than one profile (up to 4) the **profile picker**, tap a face; with one profile, straight to the shelf.
2. **Shelf home**: finite pages of channel and playlist tiles. Swipe or tap the arrow for the next page. Dots show how many pages exist.
3. Tap a tile: the **channel page**, a shelf of videos. The last page ends with a "That’s all" tile and a Home button.
4. Tap a video: the **player** loads. Back to shelf, Pause and (Big band only) a seek bar sit outside the player.
5. Tap Pause (or tap the player): the player is removed and the **Paused screen** appears. Resume builds a new player.
6. The video nears its end: the app pauses one second before the end, removes the player and shows **All done**.
7. Choose Again, Pick another or Rest (and Next episode if the parent turned on Play in order). Nothing starts by itself.
8. When time is up, or after 60 seconds idle on All done: the **Rest screen**. Only the parent gate leaves it.
9. At any time: hold the lock for 3 seconds to start the parent gate.

```mermaid
flowchart TD
  A[Kid mode starts: pin prompt] --> B{More than one profile?}
  B -- yes --> C[Profile picker]
  B -- no --> D
  C --> D[Shelf home]
  D -->|tap tile| E[Channel page]
  E -->|last page| E2[That's all tile and Home]
  E2 --> D
  E -->|tap video| F[Player]
  F -->|Pause or tap player| G[Paused screen]
  G -->|Resume| F
  G -->|Back to shelf| E
  F -->|one second before end| H[Player removed, All done]
  H -->|Again| F
  H -->|Pick another| D
  H -->|Rest| R[Rest screen]
  H -->|Next episode, only if Play in order| F
  H -->|60 s idle| R
  F -->|time limit| R
  D -->|hold lock 3 s| P[Parent gate]
  R -->|hold lock 3 s| P
```

### 2.2 Parent flow

1. **First run.** Privacy screen with the app language, English or Urdu (not drawn), then step 1 make a PIN (a recovery code follows), step 2 add a child (name, Little or Big), step 3 add first videos (paste a link, or skip). Starter packs are not part of the v1.0 first run.
2. **Every later visit.** On the child side hold the lock for 3 seconds, then enter the PIN (or use fingerprint if enabled).
3. **Library.** Pick the child, see the list, remove items, read why something cannot play.
4. **Add a link.** Paste a link (or share from the YouTube app, which opens the gate first), read the preview, choose All videos or Pick videos, choose children, Approve.
5. **Child profile.** Name, picture, age band, daily limit, captions, Play in order. Language is app-wide and bedtime is v1.1.
6. **Starter packs (v1.1 proposal).** Preview, then Add pack.
7. **Leave.** One tap on "Back to child mode" in the app bar, then the **pin prompt**, then kid mode.

```mermaid
flowchart TD
  S[First run] --> S1[1 Make a PIN]
  S1 --> S2[2 Add a child]
  S2 --> S3[3 Add first videos]
  S3 --> L[Library]
  K[Child shelf] -->|hold lock 3 s| G[PIN pad or fingerprint]
  G -->|right| L
  G -->|forgot| RS[Reset PIN]
  RS --> G
  L --> AD[Add a link]
  AD -->|Approve| L
  L --> PR[Child profile and time limit]
  L -.-> PK[Starter packs, v1.1 proposal]
  PK -->|Add pack| L
  L -->|Back to child mode| PP[Pin prompt]
  PP --> K
```

## 3. Screen by screen

All images are rendered from the HTML in `design/mockups/`. Every screen is checked at 412x915, 360x640, 600x960, 800x1280 and 1280x800 (landscape tablet).

**About the pictures.** Tile, thumbnail and channel pictures in the mockups are placeholder illustrations drawn as inline SVG: round characters, layered backgrounds, varied palettes. In the real app the pictures are each video’s own thumbnail and each channel’s own art, so the picture is content and the chrome around it is brand. The characters are invented for the mockups; none is a real or copyrighted character, and the channel names are made up. There is no brown in the chrome. Every tile picture on every shelf and channel page uses one crop, 4:3 from the centre, with the subject in the middle three quarters of the width, so a real 16:9 thumbnail with its subject in the middle survives it.

**Release labels.** v1.0 screens: everything except the three marked here. **v1.1 proposals:** the starter packs screen, the night theme, and (not drawn now) the bedtime window, QR export and launcher mode. The first run, the library and the profile settings in these mockups are v1.0 only.

Child shelf layout by screen size:

| Screen size | Little (ages 3 to 5) | Big (ages 6 to 12) |
|---|---|---|
| 360x640 | 2 x 2 = 4 | 2 x 2 = 4 |
| 412x915 | 2 x 2 = 4 | 2 x 3 = 6 |
| 600x960 | 2 x 2 = 4 | 3 x 3 = 9 |
| 800x1280 | 2 x 2 = 4 | 3 x 3 = 9 |
| 1280x800 | 2 x 2 = 4, tiles sideways (picture left, name right) | 4 x 2 = 8 |

Under 700 px wide the previous and next arrows sit in a row with the dots, 72 px round. From 700 px wide they sit at mid-height in side gutters. Both arrows are always drawn; the one that cannot be used is dimmed with a dashed outline, so the pair reads as paging and never as a second Back button. The dots are 16 px and the current one is a 48 px pill. Nothing tappable is in the bottom 48 dp.

### Child: profile picker

<table><tr><td valign="top"><img src="design/screens/child-profile-picker-412x915.png" width="230" alt="child-profile-picker at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-profile-picker-1280x800.png" width="460" alt="child-profile-picker at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-profile-picker-360x640.png) · [600x960](design/screens/child-profile-picker-600x960.png) · [800x1280](design/screens/child-profile-picker-800x1280.png). Source: [`design/mockups/child-profile-picker.html`](design/mockups/child-profile-picker.html)

- **What it is for.** Lets each child pick their own shelf. Shown at launch when there is more than one profile, and after the parent gate when profile switching needs a grown-up (PLAN S5).
- **Components.** Profile card (avatar 1:1, name), lock button with 3 second hold, title.
- **States.** Loading: not needed (local data). Empty: one profile only skips this screen. Error: none. Offline: works, nothing is fetched.
- **Copy, English.** Who is watching?
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">کون دیکھ رہا ہے؟</span>

### Child: shelf home, ages 3 to 5 (Little)

<table><tr><td valign="top"><img src="design/screens/child-shelf-little-412x915.png" width="230" alt="child-shelf-little at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-shelf-little-1280x800.png" width="460" alt="child-shelf-little at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-shelf-little-360x640.png) · [600x960](design/screens/child-shelf-little-600x960.png) · [800x1280](design/screens/child-shelf-little-800x1280.png). Source: [`design/mockups/child-shelf-little.html`](design/mockups/child-shelf-little.html)

- **What it is for.** The home of the app for pre-readers: four big pictures a page (2 x 2 on every screen), picture first, one short name. In landscape each tile lays out sideways, picture left and name right, so the pictures stay square and nothing is cropped hard.
- **Components.** Tile (4:3 picture, name area reserved for two lines), shelf page (4 tiles), pager (previous and next arrows plus big dots), Teemu avatar (hidden under 420 px wide), Grown-ups lock.
- **States.** Loading: tiles show a flat Pale Turquoise block, no spinner, no shimmer. Empty: the empty screen below. Teemu is the small avatar in the header only; there is no Teemu figure on this screen, because a figure squeezed under the tiles overlapped or floated in empty space in the first renders. Error: a tile whose picture failed shows built-in placeholder art. Offline: the shelf still shows, and tiles open until a video is needed; then "We need the internet to watch".
- **Copy, English.** Zara’s shelf. We need the internet to watch
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">زارا کی شیلف۔ دیکھنے کے لیے انٹرنیٹ چاہیے</span>

### Child: shelf home, ages 6 to 12 (Big)

<table><tr><td valign="top"><img src="design/screens/child-shelf-big-412x915.png" width="230" alt="child-shelf-big at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-shelf-big-1280x800.png" width="460" alt="child-shelf-big at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-shelf-big-360x640.png) · [600x960](design/screens/child-shelf-big-600x960.png) · [800x1280](design/screens/child-shelf-big-800x1280.png). Source: [`design/mockups/child-shelf-big.html`](design/mockups/child-shelf-big.html)

- **What it is for.** Same idea, denser: more and smaller pictures, names up to two lines. Familiar from YouTube Kids and PBS KIDS, without the feed.
- **Components.** Tile (4:3 picture, 22 sp name in a reserved two-line area), shelf page (4, 6, 9 or 8 tiles by screen), pager, avatar, Grown-ups lock.
- **States.** As Little. No badges: nothing marks new items in the mockups.
- **Copy, English.** Ali’s shelf
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">علی کی شیلف</span>

### Child: shelf home, night theme

<table><tr><td valign="top"><img src="design/screens/child-shelf-night-412x915.png" width="230" alt="child-shelf-night at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-shelf-night-1280x800.png" width="460" alt="child-shelf-night at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-shelf-night-360x640.png) · [600x960](design/screens/child-shelf-night-600x960.png) · [800x1280](design/screens/child-shelf-night-800x1280.png). Source: [`design/mockups/child-shelf-night.html`](design/mockups/child-shelf-night.html)

- **What it is for.** **v1.1 proposal.** Bedtime and dark-mode look. PLAN lists the night look as v1.1; it is drawn here so the tokens are tested early.
- **Components.** Same as Big. Floor Blue dark, tiles Blue with a Blue light rim, pictures dimmed to 85%.
- **States.** Same as Big.
- **Copy, English.** Ali’s shelf
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">علی کی شیلف</span>

### Child: shelf home in Urdu (right to left)

<table><tr><td valign="top"><img src="design/screens/child-shelf-urdu-412x915.png" width="230" alt="child-shelf-urdu at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-shelf-urdu-1280x800.png" width="460" alt="child-shelf-urdu at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-shelf-urdu-360x640.png) · [600x960](design/screens/child-shelf-urdu-600x960.png) · [800x1280](design/screens/child-shelf-urdu-800x1280.png). Source: [`design/mockups/child-shelf-urdu.html`](design/mockups/child-shelf-urdu.html)

- **What it is for.** Shows the mirrored layout: grid fills from the right, avatar on the right, lock on the left, forward arrow on the left and pointing left.
- **Components.** Same as Big, `dir="rtl"`, Baloo Bhaijaan 2 labels at 24 sp. The lock label reads "for adults".
- **States.** Same as Big. Names never truncate; they wrap to two lines.
- **Copy, English.** (Urdu only screen)
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">زارا کی شیلف · نمبر دوست · کہانی گھونسلہ · ننھے سائنسدان · رنگین بادل · الف ب ٹرین · سمندری دوست</span>

### Child: channel or playlist page (last page)

<table><tr><td valign="top"><img src="design/screens/child-channel-412x915.png" width="230" alt="child-channel at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-channel-1280x800.png" width="460" alt="child-channel at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-channel-360x640.png) · [600x960](design/screens/child-channel-600x960.png) · [800x1280](design/screens/child-channel-800x1280.png). Source: [`design/mockups/child-channel.html`](design/mockups/child-channel.html)

- **What it is for.** Shows the videos of one source. This is the last page, so it ends with the "That’s all" tile and a Home button (PLAN C3).
- **Components.** One Back button (top start), source title, video tile (4:3 picture with nothing on it, two-line title area, and a length line with a clock icon under the title on screens 1000 px tall or more only; phones and landscape tablets show no length, and it is never on the picture), no star or other badge, "That’s all" end tile with the same anatomy as every tile and made as one Home link (picture area with Teemu, then the name area with a house icon, so the whole tile is the 64 px+ Home target), pager. On the last page the Next arrow is drawn dashed and dimmed, not removed, so the pair always reads as paging and not as a second Back button.
- **States.** Loading: Pale Turquoise blocks. Empty: Teemu with "Nothing here yet" and Home. Error: a video that stopped being playable is hidden from the child and flagged to the parent. Offline: the list comes from the local copy.
- **Copy, English.** Number Pals. That’s all. Home
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">نمبر دوست۔ بس اتنا ہی۔ ہوم</span>

### Child: player

<table><tr><td valign="top"><img src="design/screens/child-player-412x915.png" width="230" alt="child-player at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-player-1280x800.png" width="460" alt="child-player at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-player-360x640.png) · [600x960](design/screens/child-player-600x960.png) · [800x1280](design/screens/child-player-800x1280.png). Source: [`design/mockups/child-player.html`](design/mockups/child-player.html)

- **What it is for.** Plays one video in YouTube’s official embedded player. Our controls sit in bands outside the player rectangle: Back and title above, then a control panel below (channel name and length, seek bar, Pause) in portrait; Back at the left and Pause at the right in landscape. Nothing is drawn on the player. This mock shows the Big band with a seek bar; the Little band has no seek bar and keeps Pause and Back only (PLAN C4).

  *Annotation, not part of the UI:* the 16:9 rectangle holds an illustrated still. In the app it is YouTube’s embedded iframe, and everything we draw stays outside it. The panel under the player is our own view. We decided the lower half of a portrait phone shows the channel name and length (what the child already chose), the seek bar and Pause, and nothing else. It does not show "up next": that is a recommendation and an autoplay cue. The only next-video control is the Next episode button on the All done card, and only for sources a parent marked Play in order.
- **Components.** Player frame (square corners), Back button, title, control panel (Blue dark, Blue light rim) with channel picture, name, length, seek bar with a plain 64 px knob (a dot, no arrow, so the playing state reads one way), Pause button.
- **States.** Loading: our spinner sits in the Pause band, not on the player. Buffering: same, timer stopped. Error (embedding off, removed, no referer): a Teemu "This one won’t play" screen with Pick another and Home. Offline: the same card with "We need the internet to watch". Controls never hide on a timer.
- **Copy, English.** The number seven song. Pause. Back to shelf
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">نمبر سات کا گیت۔ روکیں۔ شیلف پر واپس</span>

### Child: paused screen

<table><tr><td valign="top"><img src="design/screens/child-paused-412x915.png" width="230" alt="child-paused at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-paused-1280x800.png" width="460" alt="child-paused at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-paused-360x640.png) · [600x960](design/screens/child-paused-600x960.png) · [800x1280](design/screens/child-paused-800x1280.png). Source: [`design/mockups/child-paused.html`](design/mockups/child-paused.html)

- **What it is for.** When the video pauses, the player is removed and this screen takes its place in the same position, so nothing jumps and nothing covers the player (PLAN C6 and 5.3). Resume builds a new player.
- **Components.** Our own thumbnail (not the player), Back button, control panel with channel row and the word "Paused" in it (not on the picture), Resume button.
- **States.** Loading after Resume: spinner in the band. The thumbnail is the video’s standard thumbnail from metadata (see section 11).
- **Copy, English.** Paused. Resume. Back to shelf
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">رکا ہوا۔ دوبارہ چلائیں۔ شیلف پر واپس</span>

### Child: "All done" card

<table><tr><td valign="top"><img src="design/screens/child-all-done-412x915.png" width="230" alt="child-all-done at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-all-done-1280x800.png" width="460" alt="child-all-done at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-all-done-360x640.png) · [600x960](design/screens/child-all-done-600x960.png) · [800x1280](design/screens/child-all-done-800x1280.png). Source: [`design/mockups/child-all-done.html`](design/mockups/child-all-done.html)

- **What it is for.** The real end of a video. The player is removed first, then this card appears in its place, with our own thumbnail and title. Three equal choices. No timer on the card; after 60 seconds without a touch the app moves to the Rest screen. Nothing plays by itself.
- **Components.** Card (Pale Turquoise, radius 28) that fills the screen, big Teemu waving, title, video chip, three round choices with 3 px Blue dark rims and a short label under each: Again (circular arrow, green), Pick another (pictures icon, yellow), Rest (moon with a z, blue). The old grid icon read as a menu and was replaced.
- **States.** Series source: see the next screen. Again limit reached (v1.1): Again shows greyed with a moon and a voice line. Time limit reached while the video ends: the Rest screen wins.
- **Copy, English.** All done. Again. Pick another. Rest
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">ختم ہو گیا۔ دوبارہ۔ اور چنیں۔ آرام</span>

### Child: "All done" with Next episode

<table><tr><td valign="top"><img src="design/screens/child-all-done-next-412x915.png" width="230" alt="child-all-done-next at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-all-done-next-1280x800.png" width="460" alt="child-all-done-next at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-all-done-next-360x640.png) · [600x960](design/screens/child-all-done-next-600x960.png) · [800x1280](design/screens/child-all-done-next-800x1280.png). Source: [`design/mockups/child-all-done-next.html`](design/mockups/child-all-done-next.html)

- **What it is for.** Only for sources the parent marked "Play in order". "Next episode" is a button the child presses; it never starts by itself (PLAN C8). It is a wide Nuqta button above the three round ones, because four round buttons do not fit at 360 px wide.
- **Components.** As All done, plus the wide Nuqta button between the title and the three choices.
- **States.** Last episode: no Next button. Next episode unplayable: skip to the next playable one.
- **Copy, English.** Next episode
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">اگلی قسط</span>

### Child: "Time for a rest"

<table><tr><td valign="top"><img src="design/screens/child-rest-412x915.png" width="230" alt="child-rest at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-rest-1280x800.png" width="460" alt="child-rest at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-rest-360x640.png) · [600x960](design/screens/child-rest-600x960.png) · [800x1280](design/screens/child-rest-800x1280.png). Source: [`design/mockups/child-rest.html`](design/mockups/child-rest.html)

- **What it is for.** Shown when the daily limit is reached, or after idle time (a bedtime window is v1.1). The child cannot close it. One soft chime, no countdown, no "one more" button. Only the parent gate leaves it.
- **Components.** Night floor, still moon and two gold stars, Teemu waving goodbye (no sleeping pose exists in the brand art), title, Grown-ups lock.
- **States.** Day rollover or minutes added by the parent: the screen leaves by itself. Offline: same.
- **Copy, English.** Time for a rest. The screen is resting now. Grown-ups: hold the lock
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">آرام کا وقت۔ اسکرین اب آرام کر رہی ہے۔ بڑے: لاک کو دبائے رکھیں</span>

### Child: empty shelf

<table><tr><td valign="top"><img src="design/screens/child-empty-412x915.png" width="230" alt="child-empty at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-empty-1280x800.png" width="460" alt="child-empty at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-empty-360x640.png) · [600x960](design/screens/child-empty-600x960.png) · [800x1280](design/screens/child-empty-800x1280.png). Source: [`design/mockups/child-empty.html`](design/mockups/child-empty.html)

- **What it is for.** Shown when the profile has no approved items. A pre-reader gets a picture (a grown-up with a plus) and Teemu pointing, not only words (PLAN C9).
- **Components.** Speech bubble with icon, Teemu pointing, lock button.
- **States.** Only state. Nothing for the child to tap except the lock.
- **Copy, English.** Ask a grown-up to add videos
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">کسی بڑے سے ویڈیوز شامل کرنے کو کہیں</span>

### Child: parent gate, step 1 (hold the lock)

<table><tr><td valign="top"><img src="design/screens/child-gate-hold-412x915.png" width="230" alt="child-gate-hold at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/child-gate-hold-1280x800.png" width="460" alt="child-gate-hold at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/child-gate-hold-360x640.png) · [600x960](design/screens/child-gate-hold-600x960.png) · [800x1280](design/screens/child-gate-hold-800x1280.png). Source: [`design/mockups/child-gate-hold.html`](design/mockups/child-gate-hold.html)

- **What it is for.** The Grown-ups lock (a 64 px tall pill with the word "Grown-ups", so an adult knows it is theirs and a child learns nothing from it) must be held for 3 seconds. A ring fills around the lock icon. A tap does nothing. Then the PIN pad (or fingerprint, if the parent turned it on) opens. Shown here at about 60 percent.
- **Components.** Grown-ups lock with hold ring, a plain shelf behind it.
- **States.** Released early: the ring empties and nothing opens. TalkBack: an action called "Open parent area" replaces the hold and still needs the PIN.
- **Copy, English.** (no words for the child)
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">(بچے کے لیے کوئی لفظ نہیں)</span>

### Parent: PIN gate, step 2

<table><tr><td valign="top"><img src="design/screens/parent-pin-gate-412x915.png" width="230" alt="parent-pin-gate at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-pin-gate-1280x800.png" width="460" alt="parent-pin-gate at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-pin-gate-360x640.png) · [600x960](design/screens/parent-pin-gate-600x960.png) · [800x1280](design/screens/parent-pin-gate-800x1280.png). Source: [`design/mockups/parent-pin-gate.html`](design/mockups/parent-pin-gate.html)

- **What it is for.** Enter the PIN. Adults only; a pre-reader cannot pass it because they never see the digits and repeated wrong entries lock out (PLAN S3). The PIN has 4 to 6 digits; the mock shows 4. No maths quiz (PLAN P2).
- **Components.** Lock badge, PIN dots (filled and ring shapes, not colour alone), keypad with 64 px keys, Use fingerprint (only if enabled), Reset PIN, Back to child mode.
- **States.** Wrong PIN: dots shake once (no shake if reduce motion is on) and a message "Wrong PIN. Try again". Lockout: "Wait 30 seconds" with the time left. Biometric failed: falls back to the pad.
- **Copy, English.** Enter your PIN. This area is for grown-ups. Use fingerprint. Reset PIN
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">اپنا پن درج کریں۔ یہ حصہ بڑوں کے لیے ہے۔ فنگر پرنٹ استعمال کریں۔ پن بدلیں</span>

### Parent: reset PIN

<table><tr><td valign="top"><img src="design/screens/parent-pin-reset-412x915.png" width="230" alt="parent-pin-reset at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-pin-reset-1280x800.png" width="460" alt="parent-pin-reset at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-pin-reset-360x640.png) · [600x960](design/screens/parent-pin-reset-600x960.png) · [800x1280](design/screens/parent-pin-reset-800x1280.png). Source: [`design/mockups/parent-pin-reset.html`](design/mockups/parent-pin-reset.html)

- **What it is for.** Recovery by the code the parent saved at setup, or by the phone lock screen if the parent turned that on (PLAN S3). The last option, erasing app data, needs typing RESET and is described here, not drawn.
- **Components.** Field, Check code, Use phone lock screen, Back to PIN.
- **States.** Wrong code: "That code does not match. Check it and try again". Locked out after repeated errors, same as the PIN.
- **Copy, English.** Reset your PIN. Recovery code. Check code
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">اپنا پن ری سیٹ کریں۔ ریکوری کوڈ۔ کوڈ چیک کریں</span>

### Parent: first run, step 1 of 3 (make a PIN)

<table><tr><td valign="top"><img src="design/screens/parent-onboarding-1-412x915.png" width="230" alt="parent-onboarding-1 at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-onboarding-1-1280x800.png" width="460" alt="parent-onboarding-1 at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-onboarding-1-360x640.png) · [600x960](design/screens/parent-onboarding-1-600x960.png) · [800x1280](design/screens/parent-onboarding-1-800x1280.png). Source: [`design/mockups/parent-onboarding-1.html`](design/mockups/parent-onboarding-1.html)

- **What it is for.** First step after the privacy screen (PLAN P1, not drawn). Choose and repeat a PIN. A recovery code is shown next (not drawn).
- **Components.** Step bar with the text "Step 1 of 3", two PIN boxes, optional fingerprint switch (Off by default), Save PIN.
- **States.** Mismatch: "The two PINs are different". Too short: "Use at least 4 digits".
- **Copy, English.** Make a PIN. Save PIN
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">پن بنائیں۔ پن محفوظ کریں</span>

### Parent: first run, step 2 of 3 (add a child)

<table><tr><td valign="top"><img src="design/screens/parent-onboarding-2-412x915.png" width="230" alt="parent-onboarding-2 at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-onboarding-2-1280x800.png" width="460" alt="parent-onboarding-2 at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-onboarding-2-360x640.png) · [600x960](design/screens/parent-onboarding-2-600x960.png) · [800x1280](design/screens/parent-onboarding-2-800x1280.png). Source: [`design/mockups/parent-onboarding-2.html`](design/mockups/parent-onboarding-2.html)

- **What it is for.** Sets name and age band. The age band sets the shelf layout. v1.0 has two bands, Little and Big (PLAN). The app language (English or Urdu) is chosen on the first screen with the privacy text (PLAN P1, not drawn); there is no per-child language in v1.0.
- **Components.** Name field, two age cards (selected = thick border plus tick).
- **States.** Empty name: "Add a name".
- **Copy, English.** Add a child. Save child
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">بچہ شامل کریں۔ بچہ محفوظ کریں</span>

### Parent: first run, step 3 of 3 (add first videos)

<table><tr><td valign="top"><img src="design/screens/parent-onboarding-3-412x915.png" width="230" alt="parent-onboarding-3 at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-onboarding-3-1280x800.png" width="460" alt="parent-onboarding-3 at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-onboarding-3-360x640.png) · [600x960](design/screens/parent-onboarding-3-600x960.png) · [800x1280](design/screens/parent-onboarding-3-800x1280.png). Source: [`design/mockups/parent-onboarding-3.html`](design/mockups/parent-onboarding-3.html)

- **What it is for.** Starts the library by pasting one link. Can be skipped; the child then sees the empty shelf. Starter packs are not offered in the v1.0 first run (they are a v1.1 proposal).
- **Components.** Link field with Paste, help text, Skip for now, Finish setup.
- **States.** Link errors as on Add a link.
- **Copy, English.** Add first videos. Finish setup
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">پہلی ویڈیوز شامل کریں۔ سیٹ اپ مکمل کریں</span>

### Parent: library manager

<table><tr><td valign="top"><img src="design/screens/parent-library-412x915.png" width="230" alt="parent-library at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-library-1280x800.png" width="460" alt="parent-library at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-library-360x640.png) · [600x960](design/screens/parent-library-600x960.png) · [800x1280](design/screens/parent-library-800x1280.png). Source: [`design/mockups/parent-library.html`](design/mockups/parent-library.html)

- **What it is for.** Lists everything the selected child can watch. Remove, see how each source is approved, and see why something cannot play (PLAN P5, L3).
- **Components.** App bar, child chips, list rows (thumbnail, name, kind and count, approval tag, remove), warning row with icon and text, bottom navigation (a rail from 1000 px wide).
- **States.** Empty: "Nothing here yet. Add a link". Error row: caution icon in a red disc with ink text, never red text. Remove asks first in a dialog ("Remove Number Pals from Zara’s shelf?" with Remove and Keep; not drawn). Offline: the list works; the sync line says "Updated 2 days ago".
- **Copy, English.** Library. Add link. All videos. Picked videos. Cannot play. The owner turned off embedding.
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">لائبریری۔ لنک شامل کریں۔ تمام ویڈیوز۔ منتخب ویڈیوز۔ چل نہیں سکتی۔ مالک نے ایمبیڈنگ بند کر رکھی ہے۔</span>

### Parent: add a link

<table><tr><td valign="top"><img src="design/screens/parent-add-link-412x915.png" width="230" alt="parent-add-link at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-add-link-1280x800.png" width="460" alt="parent-add-link at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-add-link-360x640.png) · [600x960](design/screens/parent-add-link-600x960.png) · [800x1280](design/screens/parent-add-link-800x1280.png). Source: [`design/mockups/parent-add-link.html`](design/mockups/parent-add-link.html)

- **What it is for.** Paste a link, see what was found, choose all videos or pick videos, then approve. Never plays anything.
- **Components.** Link field with Paste, link preview card, two option cards, child chips, Approve channel.
- **States.** Loading: "Looking for videos" with a spinner in the preview card. Error: "This is not a YouTube link. Check it and paste again." with a caution icon. Offline: "No internet. Connect and try again". Found nothing: "No videos found". Quota stop: "Too many requests today. Try again tomorrow".
- **Copy, English.** Add a link. Channel found. All videos. Pick videos. Approve channel
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">لنک شامل کریں۔ چینل مل گیا۔ تمام ویڈیوز۔ ویڈیوز چنیں۔ چینل منظور کریں</span>

### Parent: child profile and time limit

<table><tr><td valign="top"><img src="design/screens/parent-profile-settings-412x915.png" width="230" alt="parent-profile-settings at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-profile-settings-1280x800.png" width="460" alt="parent-profile-settings at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-profile-settings-360x640.png) · [600x960](design/screens/parent-profile-settings-600x960.png) · [800x1280](design/screens/parent-profile-settings-800x1280.png). Source: [`design/mockups/parent-profile-settings.html`](design/mockups/parent-profile-settings.html)

- **What it is for.** Name, picture, age band, daily limit, captions and Play in order. The ring shows today’s play time (PLAN T1). Up to 4 profiles. The bedtime window is a v1.1 feature and is not on this v1.0 screen; language is app-wide, not per child.
- **Components.** Field, avatar picker, two age cards, timer ring card, stepper, switches with a visible On or Off word.
- **States.** Limit off: ring shows "No limit". Saved: a short banner "Saved". Validation: the limit steps in 5 minutes, 15 to 180.
- **Copy, English.** Daily time limit. Show captions. Play in order
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">روزانہ وقت کی حد۔ کیپشن دکھائیں۔ ترتیب سے چلائیں</span>

### Parent: starter packs

<table><tr><td valign="top"><img src="design/screens/parent-starter-packs-412x915.png" width="230" alt="parent-starter-packs at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-starter-packs-1280x800.png" width="460" alt="parent-starter-packs at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-starter-packs-360x640.png) · [600x960](design/screens/parent-starter-packs-600x960.png) · [800x1280](design/screens/parent-starter-packs-800x1280.png). Source: [`design/mockups/parent-starter-packs.html`](design/mockups/parent-starter-packs.html)

- **What it is for.** **v1.1 proposal.** Curated channel sets in one tap, including Urdu packs (PLAN: packs need a vetting process that does not exist yet). Names here are placeholders, not real channels. Not part of the v1.0 first-run flow; in v1.0 the bottom navigation has no Packs item.
- **Components.** Info banner, filter chips, pack card (four pictures, title, language tag, count and ages, Preview pack, Add pack).
- **States.** Loading: packs come bundled, so no loading. Offline: packs list; adding needs internet to fetch the videos.
- **Copy, English.** Starter packs. Urdu stories pack. Preview pack. Add pack
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">ابتدائی پیکس۔ اردو کہانیوں کا پیک۔ پیک دیکھیں۔ پیک شامل کریں</span>

### Parent: pin kid mode

<table><tr><td valign="top"><img src="design/screens/parent-pin-prompt-412x915.png" width="230" alt="parent-pin-prompt at 412x915"><br><sub>412x915</sub></td><td valign="top"><img src="design/screens/parent-pin-prompt-1280x800.png" width="460" alt="parent-pin-prompt at 1280x800"><br><sub>1280x800 landscape</sub></td></tr></table>

Other sizes: [360x640](design/screens/parent-pin-prompt-360x640.png) · [600x960](design/screens/parent-pin-prompt-600x960.png) · [800x1280](design/screens/parent-pin-prompt-800x1280.png). Source: [`design/mockups/parent-pin-prompt.html`](design/mockups/parent-pin-prompt.html)

- **What it is for.** Shown each time kid mode starts: after "Back to child mode", and when the app reopens in kid mode after a restart (PLAN S2). It asks Android to pin the app. If the parent declines, kid mode still opens and the parent area keeps a warning.
- **Components.** Teemu presenting, title, plain explanation, caution banner, Pin and start, Start without pinning.
- **States.** Pinning refused or cancelled by the system: kid mode opens, and the parent area shows a lasting warning. Phone with app pinning switched off in settings: a short guide (not drawn). Pinned: other apps do not open, but a child can undo pinning by holding Back and Overview; the prompt says so and promises only "help".
- **Copy, English.** Pin Teemu Shelf to help your child stay here. Android will ask you to confirm. While the app is pinned, other apps do not open. Pinning can be undone by holding Back and Overview, so it helps but does not guarantee. Pin and start. Start without pinning
- **Copy, Urdu (needs a native-speaker review).** <span dir="rtl" lang="ur">ٹیمو شیلف کو پن کریں تاکہ آپ کے بچے کو یہیں رہنے میں مدد ملے۔ پن کو پیچھے اور اوورویو بٹن دبائے رکھنے سے ہٹایا جا سکتا ہے۔ پن کر کے شروع کریں۔ پن کے بغیر شروع کریں</span>


## 4. Design tokens

Every colour is a Taleemabad core colour or an approved shade. No colour was invented. The two greys used for muted text and field borders are ink at 72% and 55% over white. There is no brown anywhere; Teemu’s own shoes are orange.

### 4.1 Colour roles and measured contrast

Ratios were computed with the WCAG formula from the hex values. Text needs 4.5:1 (3:1 at 24 px or bigger, or 18.66 px bold). Parts of controls need 3:1.

| Role | Child day | Child night | Parent day | Parent night (proposal, not drawn) |
|---|---|---|---|---|
| `floor` | Blue `#3860C1` | Blue dark `#1A4395` | White `#FFFFFF` | Blue dark `#1A4395` |
| `surface` | White | Blue `#3860C1` with a 3 px Blue light rim | White, 1 px Blue light outline | Blue |
| text on floor | White on Blue 5.81 | White on Blue dark 9.21 | Ink on White 17.97 | White on Blue dark 9.21 |
| text on surface | Ink on White 17.97 | White on Blue 5.81 | Ink 17.97 | White 5.81 |
| heading | Blue dark on White 9.21 | White | Blue dark 9.21 (titles), Blue on White 5.81 (app bar) | White |
| `go` (main child action) | Green `#17C65D`, ink label 7.94; rim white 3 px (5.81 on the floor) or Blue dark on light cards | Green, ink label; no rim needed (4.07 against the floor) | Blue fill, white label 5.81 | Blue light `#A7C2FB`, ink label 10.06 |
| `second` | Yellow `#EFAF22`, ink label 9.26, rim as `go` | Yellow, edge 4.75 | Pale Turquoise `#AEE7F4`, ink label 13.30 | same |
| soft panel | Pale Turquoise, ink 13.30 | same | same | same |
| focus ring | White 4 px (5.81) | Yellow 4 px (4.75) | Blue dark 3 px (9.21) | Yellow |
| muted text | n/a | n/a | Ink at 72% on White 7.13 | n/a |
| field border | n/a | n/a | Ink at 55% on White 4.01 (a control part, needs 3.0) | n/a |
| error | never shown to a child | | `#E94E5A` disc with ink icon 4.88, ink message | |
| decoration | Purple, Orange, Turquoise only inside pictures | | none | |

Pairs that fail and are never used for text or for an edge that carries meaning: white on Green 2.26, white on Yellow 1.94, Yellow on Blue 2.9976 (misses 3 by a hair), Green on Blue 2.57, Green on Pale Turquoise 1.68, Blue dark on Blue 1.58. So a Green or Yellow shape always has a rim (white on the blue floor, Blue dark on light surfaces), and Green and Yellow are never text colours. Blue `#3860C1` on Pale Turquoise is 4.30: fine for a button fill edge (3.0), not for text. The check script tests text contrast on plain backgrounds only; it does not test text drawn on pictures.

**Compose mapping (Material 3 `ColorScheme`).** Material has no "go" role, so `primary` is used for it.

```kotlin
object Brand {
  val Blue = Color(0xFF3860C1); val BlueDark = Color(0xFF1A4395); val BlueLight = Color(0xFFA7C2FB)
  val Green = Color(0xFF17C65D); val GreenLight = Color(0xFFB8F4C9)
  val Yellow = Color(0xFFEFAF22); val Turquoise = Color(0xFFAEE7F4)
  val Purple = Color(0xFFA84BD1); val Orange = Color(0xFFF67000)
  val Ink = Color(0xFF151719); val Red = Color(0xFFE94E5A)
}
val ChildDay = lightColorScheme(
  background = Brand.Blue, onBackground = Color.White,
  surface = Color.White, onSurface = Brand.Ink,
  primary = Brand.Green, onPrimary = Brand.Ink,            // "go"
  secondary = Brand.Yellow, onSecondary = Brand.Ink,
  tertiary = Brand.Blue, onTertiary = Color.White,         // "rest"
  primaryContainer = Brand.Turquoise, onPrimaryContainer = Brand.Ink,  // All done card
  outline = Color.White, outlineVariant = Brand.BlueLight)
val ChildNight = ChildDay.copy(background = Brand.BlueDark, surface = Brand.Blue,
  onSurface = Color.White, outline = Brand.BlueLight)
val ParentDay = lightColorScheme(
  background = Color.White, onBackground = Brand.Ink, surface = Color.White, onSurface = Brand.Ink,
  primary = Brand.Blue, onPrimary = Color.White,
  secondaryContainer = Brand.Turquoise, onSecondaryContainer = Brand.Ink,
  outline = Brand.Ink.copy(alpha = .55f), outlineVariant = Brand.BlueLight,
  error = Brand.Red, onError = Brand.Ink)
```

### 4.2 Type scale

Fonts: Fredoka (headings), Poppins (body). Urdu: Baloo Bhaijaan 2 (headings and short child labels), Noto Nastaliq Urdu (parent paragraphs, line height 2, word spacing 0.15 em, letter spacing 0). Ship only the weights used: Fredoka 600 and 700, Poppins 400, 500 and 600, Baloo Bhaijaan 2 600 and 800, Nastaliq 400. Sentence case everywhere; no forced capitals.

| Token | Size / line (sp) | Weight and family | Used for |
|---|---|---|---|
| `child.display` | 40 / 48 | Fredoka 700 (Urdu: Baloo 800, line 64) | "All done", "Who is watching?", "Time for a rest" |
| `child.title` | 32 / 40 (28 / 36 in the player bar) | Fredoka 700 | Shelf and channel titles |
| `child.labelLarge` | 28 / 36 | Fredoka 600 | Empty-shelf bubble; Little tile name is 26 / 32 (36 / 44 on landscape tablets) |
| `child.label` | 24 / 28 | Fredoka 600 | Round button labels, Nuqta button; Urdu tile names (24 / 36, Baloo) |
| `child.tileName` | 22 / 28 | Fredoka 600 | Big tile name, two lines at most |
| `child.body` | 20 / 28 | Poppins 500 | Times, short helper lines |
| `child.caption` | 18 / 24 (floor) | Poppins 500 | Length line, Paused label. Nothing child-facing is smaller. |
| `parent.h1` | 32 / 40 | Fredoka 700, Blue dark | Screen title |
| `parent.h2` | 24 / 32 | Fredoka 600 | Card title, app bar |
| `parent.label` | 16 / 24 | Poppins 600 | Field labels, buttons, list names |
| `parent.body` | 16 / 24 | Poppins 400 | Paragraphs |
| `parent.help` | 14 / 20 | Poppins 400 | Help text, tags, bottom navigation (floor 14) |

Compose: `TextStyle(fontFamily = FredokaFamily, fontWeight = FontWeight.SemiBold, fontSize = 24.sp, lineHeight = 28.sp, lineBreak = LineBreak.Heading)`. `LineBreak.Heading` is Compose’s balanced wrapping; the mockups use `text-wrap: balance` for the same reason (no single word alone on a last line).

### 4.3 Spacing, radii, elevation

- Spacing scale (dp): `4, 8, 12, 16, 24, 32, 48, 64`. One gap per kind of thing: tile gap 16 (Big) or 24 (Little); screen margin 16 under 600 wide and 32 from 600; bar gap 16; tile inner gap 8; page dots gap 12; parent section gap 24; parent field gap 8; list row gap 12. Bottom safe space on child screens: 48 (nothing tappable below it).
- Radii (nested: inner = outer minus the space between them): `tile` 28; `tile.picture` 12 (28 minus 16, which is 13 padding plus a 3 rim); `chip.onPicture` 8 (12 minus the 4 inset); All done card 28; `parent.card` 16; `parent.control` 12; `parent.tag` 8; circle 50%. Nuqta button: a soft pointed-end hexagon. The mockups approximate it with a clip-path; the app should use the vector from the brand kit (`assets/cta/`), at least 72 dp tall.
- Elevation: none. The child side is flat and uses rims (3 px white, Blue dark or Blue light), so it renders cheaply on low-end phones and passes the 3:1 edge rule. The parent side uses 1 px Blue light outlines and no shadows.

### 4.4 Touch targets

| Where | Floor | Primary control | Gap | Source |
|---|---|---|---|---|
| Child, ages 3 to 5 | 64 | Round choices 112 (96 under 420 px wide), Pause 96, tiles 150 and up | 24 | NN/g 2 cm rule (KUR 11.5); dp conversion is approximate |
| Child, ages 6 to 12 | 64 | Round choices 112 (96), arrows 64 or 72, Back 72 | 16 | judgement; KUR suggested 56 |
| Parent | 48 | Buttons 48, fields 56, keypad keys 64 (52 on short screens), list rows 72 | 8 | Material 48 dp |

The lock on child screens is a pill 64 dp tall (PLAN P2). Press and hold is used only for the lock; every other gesture is tap or swipe.

### 4.5 Motion

Move and fade only; no blur, no animated shadow. Press 100 ms (scale 1.0 to 0.95); screen change 200 ms; Teemu reacts once, for 1 to 2 seconds; ease-out everywhere. Never pulse, bounce while idle, shake (except one pass on a wrong PIN, off with reduce motion), sparkle at a decision point or flash. At most three things move at once. With "Remove animations" every change is instant. The hold ring fills over 3 seconds and is the only slow motion.

### 4.6 Light and night themes

The night theme is a **v1.1 proposal**. Day: Blue floor. Night: Blue dark floor, tiles Blue with a Blue light rim, pictures at 85% brightness, arrows keep Yellow with a white rim. Night follows the parent’s bedtime or the system dark mode. The parent side has a night look in the token table only (v1.1 proposal). Secondary colours stay under 40% of any screen.

## 5. Component inventory

| Component | Anatomy | Rules |
|---|---|---|
| **Tile** | White card, radius 28, 3 px white rim plus 13 padding (one padding on every shelf and channel page, the end tile included); picture (4:3 everywhere, radius 12); name area below, always reserved for two lines (56 px Big, 64 Little, 72 Urdu) so cards line up; optional length line under the name (tall screens only, never on the picture) | The whole tile is one target. The name wraps, balanced, never truncated in Urdu. Nothing covers the picture, and there are no badges. No menu, no three dots, no counts, no dates. Night: Blue card, Blue light rim. |
| **Shelf page** | Grid, 2 to 4 columns by width, 1 to 3 rows; cap by size (section 3) | Stable order, no shuffle, no vertical scroll. The last page may be partly filled. |
| **Page dots and arrows** | Dots 16 px, current one a 48 px pill; two arrows, 72 px round, Yellow, ink chevron, white rim | Both arrows always drawn. The unusable one is dimmed with a dashed outline and is not a target. Above 7 pages: numerals "3 / 40" (specified, not mocked). Arrows mirror in right to left. |
| **Teemu helper** | Avatar (64 round, decoration, hidden under 420 px wide), speech bubble, end-tile figure, large on All done and Rest | Real art only, never redrawn. Moves only after a tap or when a card appears. Never begs, sulks or nags. Not a button. |
| **Back button** | 72 round, white, Blue dark chevron | Top start. Mirrors. |
| **Grown-ups lock** | Pill 64 px tall: white outline, lock icon in a 44 px circle, the word "Grown-ups" (Urdu "بڑوں کے لیے") at 18 px, hidden on screens 380 px wide and under, and on back-button bars under 420 px, where the icon keeps the 64 px pill; the ring around the icon fills over 3 s | Hold only; a tap does nothing. The word marks it as an adults’ control. The arc length, not its colour, shows progress. |
| **Player frame** | 16:9 rectangle, square corners, nothing over it | At least 200 x 200 (policy). The real player is YouTube’s embed. Control bands sit beside or below it. |
| **Seek bar (Big)** | 16 px track with white fill, 64 px Yellow knob | Outside the player. Clamped to the end guard. Absent for Little. |
| **Control panel** | Blue dark panel, 3 px Blue light rim, radius 28: channel picture and name, length, seek bar (Big), Pause or Resume | Always outside the player. Shows only what the child already chose; no "up next". |
| **Pause and Resume button** | 96 round Green, ink icon, label under | Pause swaps to the Paused screen; Resume rebuilds the player. |
| **All-done card** | Pale Turquoise card, radius 28, fills the screen; large Teemu, title, video chip, three round choices | Appears only after the player is removed. 3 px Blue dark rims. Choices equal in size and weight, each with an icon a pre-reader knows and a short label. No timer, no countdown. |
| **Round choice** | 112 (96 under 420 px) round, 52 icon with 3 px stroke, label under | Again: circular arrow, Green. Pick another: pictures, Yellow. Rest: moon with a z, Blue with a white icon. |
| **Nuqta button** | Soft pointed-end hexagon, Green fill, 3 px rim, label 24 | For "Next episode" and any single wide child action. Never a plain pill. |
| **Profile card** | White card, 1:1 face on a tint, name 28 | Faces are simple round characters; no photos of children. |
| **Rest screen** | Night floor, yellow moon and two stars, Teemu, title, Grown-ups lock | The child cannot close it. |
| **App bar (parent)** | White, 1 px Blue light line, lock icon, "Parent area" (Fredoka 24, Blue), Teemu 48 avatar when wide, green "Back to child mode" | Different from the child side on purpose. The button reads "Child mode" under 420 px wide. |
| **Navigation (parent)** | Bottom bar, 4 items, icon plus 14 px label, tinted pill on the active item; a rail from 1000 px wide | Not used on the child side. |
| **PIN pad and dots** | 3 x 4 keys, 64 px (52 on short screens); dots filled or ring | Fill shape differs, not only colour. Delete key tinted. |
| **Parental gate** | Two steps: hold the lock 3 s, then the PIN pad (fingerprint optional) | No maths or reading quiz. Lockout after repeated errors. |
| **Link preview card** | Round picture, "Channel found" tag with tick, name, count, last upload | Shows what was found before anything is approved. |
| **Option card** | Border 2 px; selected 4 px with a filled tick | Selection is thickness plus tick plus filled circle, not colour alone. |
| **Switch** | 52 x 32 track, tick in the thumb when on, the word On or Off beside it | The whole row is 56 high. |
| **Stepper** | Minus, value in Fredoka, plus; 48 targets | Steps of 5 minutes, 15 to 180. |
| **Timer ring** | 128 ring, 14 px stroke, number inside, words "of 45 min" | Always has the number, never colour only. |
| **Pack card** (v1.1 proposal) | Four pictures, title, language tag, count and ages, two buttons | Placeholders until packs are reviewed. |
| **Banner** | Pale Turquoise, info icon, ink text | Information only. Errors use the red disc row. |

## 6. Accessibility

- **TalkBack.** Every tile has a `contentDescription` equal to its title. Icon buttons are named for their purpose: "Back to shelf", "Pause", "Resume", "Next page", "Parent area. Hold for 3 seconds". The Grown-ups lock has a custom accessibility action "Open parent area" that still needs the PIN. The page dots are one element: "Page 1 of 3". The player placeholder is described by the video title. Reading order: top bar, grid left to right (right to left in Urdu), pager.
- **Font scaling.** Parent screens must work at 200% with no clipping (wrap, grow, scroll). Child screens use fixed large sizes and must not clip at 130%; tile name areas have a minimum height for two lines and grow, and the grid rows share the height.
- **Colour blindness.** State is never colour alone: selected cards add thickness and a tick; PIN dots change fill; the hold ring shows length; Rest is a moon, Again a circular arrow, Pick another a grid; warnings have an icon. The brand’s grayscale test passes because labels on Green and Yellow are ink.
- **Right to left.** Use `start` and `end`, never left and right. Mirror: grid order, pager direction, back and forward chevrons, bar order, the position of the avatar and the lock. Do not mirror: play and pause icons, Teemu, numbers and times, the clock icon. Wrap numbers and Latin names with `BidiFormatter.unicodeWrap`. Urdu tile names are Baloo Bhaijaan 2 at 24 sp with a 72 dp name area; parent paragraphs use Nastaliq at 18 sp or more with line height 2.
- **Reduced motion.** With "Remove animations", the All done appearance, Teemu’s wave, the wrong-PIN shake and the page slide become instant changes or a 100 ms fade. The hold ring still fills (it is information), without easing.
- **Focus.** A visible 4 px focus ring (white on blue, Blue dark on white). Keyboard and Switch Access follow reading order.
- **Voice.** Recorded voice lines are a v1.1 feature (PLAN section 4.8); v1.0 uses text, pictures and one chime. When voice arrives: spoken "All done" and short phrases in English and Urdu. Audio is never the only cue, because audio can be muted.

## 7. Calm design rules: what we deliberately do not build

| We do not build | Why |
|---|---|
| Autoplay, or an automatic next video (not even as a setting) | Preschoolers are "overwhelmingly tempted" to keep watching (Hiniker 2018). "Next episode" is a button the child presses. |
| A feed, "for you", trending, or recommendations | The library is what the parent approved, in a stable order. |
| Endless lists, "load more", pull to refresh | Every page is finite and countable; the last page ends with "That’s all". |
| Vertical scrolling on any child screen | Hard for under-9s (NN/g); it is the habit we remove. |
| Streaks, badges, points or rewards for watching | Lures and guilt (Radesky 2022). There are no "new" badges in v1.0. |
| Pulsing, sparkling or bouncing things at decision points | Lures. |
| Fake urgency, countdowns on the All done card, "one more" | Time pressure. |
| Characters that plead, sulk or cheer for watching | Guilt. Teemu waves goodbye. |
| Anything drawn over the YouTube player, or controls that hide and need a tap on the player | Policy: no overlays. |
| A bottom tab bar, or controls in the bottom 48 dp of a child screen | Wrists rest there (Sesame). |
| An "up next" row or card on the player screen | It is a recommendation and an autoplay cue. The player screen shows only what the child chose. The one next-video control is the Next episode button on All done, for Play in order sources. |
| Search, comments, share, view counts, dates or likes for children | Not needed, and each is an open door. |
| Ads, promo cards, paywalls | Play Families policy and the product promise. |
| Photos of real children or real video thumbnails in the design files | Privacy and copyright. |

## 8. Checks that were run

`design/check.py` loads every mockup at 412x915, 360x640, 600x960, 800x1280 and 1280x800 in Chrome and reports: horizontal overflow (and vertical overflow on child screens, which never scroll); text under 14 px (child text under 18 px); tappable things under 48 px (child screens under 64 px); text contrast below 4.5:1 (3:1 for large text) on plain backgrounds; a heading or name whose last line is one word; text clipped inside its box. Run it with:

```
python3 docs/design/check.py            # check only
python3 docs/design/check.py --render   # also rewrite docs/design/screens/*.png
```

The first full run found 33 items: single words alone on a last line in 28 places and "Paste" buttons 44 px high in 5 places. They were fixed (balanced wrapping, shorter names, taller field). Later runs after layout changes found a few more items (an overflow on the Rest screen, orphans), also fixed. **Final output of the last run:**

```
checked 115 screen/size pairs (23 screens x 5 sizes); 0 finding(s)
```

What the script does not check, so a human must: contrast of text drawn on pictures (none of our text sits on pictures, so nothing needs it); spacing on the 4 px scale and nested radii (followed by construction in the CSS, not checked by the script); touch targets in dp on a real phone; Urdu line breaking by a native reader; that the Nuqta button matches the brand vector. The target rule uses CSS pixels as dp. The renders were also looked at by eye at 360x640, 412x915 and 1280x800 for the key screens.

## 9. How to contribute a design change

1. Open an issue that says what is wrong for a parent or a child, with a screenshot or a device name. Use the label `design`.
2. Change the mockup. The HTML in `docs/design/mockups/` is generated from `docs/design/tools/` (`python3 docs/design/tools/gen.py` rewrites all files; plain Python 3). The generated files are also complete and hand-editable, but a hand edit is overwritten by the next run, so edit `tools/` for anything lasting (CSS is in `tools/child.css`, `tools/parent.css`, `tools/common.css`; pictures are in `tools/art2.py`). One HTML file per screen. Keep fonts local (`design/assets/fonts`) and Teemu from `design/assets/teemu` (real art only; never redraw Teemu, never ask an image model to).
3. Use only the tokens in section 4. A new colour, size or radius needs a line in the issue saying why no existing token works.
4. Run `python3 docs/design/check.py --render` and commit the new PNGs with the HTML. The check must print 0 findings, or the pull request says which findings remain and why.
5. Look at every changed PNG at 360x640 and 1280x800 yourself. Check Urdu with real text.
6. Update the screen entry in this file (purpose, states, copy in English and Urdu). Copy rules: sentence case, British spelling, verb plus noun on buttons, no full stop on buttons and headings.
7. A change that touches the calm rules (section 7), the end-of-video behaviour or the player layout needs the owner’s approval, and a check against `docs/PLAN.md` section 5 and the YouTube policy notes.
8. A change that has not been tried with children must say so in the pull request.

## 10. Open questions

- Nobody has tried any of this with children. Target sizes, the Little and Big split, the arrows in the dots row on phones and the 3 second hold are all proposals.
- v1.0 has two age bands, Little and Big. Whether ages 6 to 8 want something between them is for testing.
- The word "Grown-ups" on the lock tells adults what it is for, and may also make children curious. Untested.
- The mockup pictures are drawn placeholders. Real thumbnails will vary; test crops with real thumbnails of different compositions.
- Teemu has no sleeping pose in the brand art, so the Rest screen uses the waving pose. Ask the brand owner for a sleepy pose.
- The brand says "no icons in buttons". Child buttons put the icon first because many children cannot read; parent buttons follow the brand. This needs a brand decision (KUR 3).
- The Urdu copy was written by the design author and has not been read by a native speaker.
- Not drawn, only specified: the parent night theme (v1.1), the numeral page indicator ("3 / 40"), the Remove dialog, the recovery code screen, the error screen ("This one won’t play"), the privacy and language screen, the bedtime window (v1.1).

## 11. How this design relates to PLAN.md and to KUR

**Settled with PLAN.md (no longer differences).** PLAN adopted these values from this document: 64 dp floor for child controls and the 64 dp lock; the tile grids by screen size (Big); round choices at 112 dp (96 under 420 dp wide); the wide Nuqta "Next episode" button above the three round ones; two age bands only (Little, Big); the paused screen with the standard thumbnail and a "Paused" label; the players-removed-before-cards rule; hold the lock 3 seconds, then PIN; the "That’s all" tile with Home; the night look, packs and bedtime as v1.1; the Little shelf as 2 x 2 on every screen with no Teemu figure on it; the lock as a pill labelled "Grown-ups" (label hidden on screens 380 px wide and under); both paging arrows always drawn, the unusable one dimmed; no sand timer on the shelf; the Rest screen with the waving Teemu.

**Still different from PLAN.md.** Nothing in behaviour or scope. PLAN.md and this design agree on every screen that is drawn.

**Described in text only (not drawn).** The recovery code screen, the lockout screen, the Remove dialog, the error screen ("This one won’t play"), the privacy and language screen, the numeral page indicator ("3 / 40"), the Preview as child label, export and import, and the activity summary. The PIN has 4 to 6 digits in PLAN; the mockup shows 4 dots.

**Differences from `kids-ui-research.md`, which this design overrules:** controls appear on tap and hide after 4 seconds (now: always visible, in bands); the All done card slides up over the frozen frame (now: the player is removed first); a 112 dp floor for every Little primary control (now: a 64 floor and 72 to 112 for primary controls); picture-only Little tiles (now: picture plus one short name); 3 x 2 and 4 x 2 grids for tablets (now: 3 x 3 on 600 and 800 portrait); arrows mid-height on phones (now: in the dots row, 48 dp above the bottom edge). The design also neither draws nor describes anything that removes, hides or disables links inside the YouTube player (PLAN principle 4); the pin prompt only states the risk when pinning is declined.
