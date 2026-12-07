# Naming and search research (2026-11-30)

Goal: a name that is distinctive AND easy to find on Google Play, GitHub and Google.

## Recommendation (short)

| Item | Value |
|---|---|
| Product name | **Teemu Shelf** |
| Play Store title (29 of 30 chars) | `Teemu Shelf: Safe Kids Videos` |
| Short description (75 of 80 chars) | `Parents pick the YouTube videos. Kids watch only those. No feed, no Shorts.` |
| GitHub repo | `Orenda-Project/teemu-shelf-safe-kids-videos` |
| GitHub description | `Teemu Shelf: open-source Android app. Parents approve YouTube channels, playlists and videos; kids see only that library. No feed, Shorts or recommendations.` |
| Runner-up 1 | Teemu Nest (`Teemu Nest: Safe Kids Videos`, repo `teemu-nest-safe-youtube-kids`) |
| Runner-up 2 | Teemu Perch (`Teemu Perch: Safe Kids Videos`, repo `teemu-perch-safe-youtube-kids`) |

Why: "Teemu" ties to the mascot and Taleemabad. "Shelf" explains the idea in one word: a shelf of approved videos. The pair "Teemu Shelf" has zero hits on GitHub and no product hits on the web. The keywords that parents type ("safe", "kids", "videos", "YouTube") sit in the title and repo name, so the brand does not have to carry search alone.

Main risk: "Teemu" is one letter away from **Temu** (the shopping app). Search engines and App Store search treat "teemu" as "Temu" (see section 3). The pair name and the keywords reduce this, but it will not go to zero. Details below.

---

## 1. What parents actually type

### Google autocomplete (real data, fetched 2026-11-30 from suggestqueries.google.com)

| Seed | Suggestions returned |
|---|---|
| safe youtube for kids | safe youtube channels for kids; safe youtube videos for kids; safe vision youtube for kids; safe youtube alternative for kids; safe youtube app for kids; safe youtube shows for kids |
| youtube kids alternative | youtube kids alternative app; ... for fire tablet; ... reddit; ... christian; safe youtube kids alternative; best youtube kids alternatives |
| whitelist youtube | whitelist youtube kids; whitelist youtube channels; whitelist youtube video; whitelist youtube channels for kids |
| safe videos for kids | safe videos for kids to watch; safe videos for kids on youtube; kidztube safe videos for kids |
| youtube without shorts for kids | no youtube shorts for kids; youtube shorts not made for kids |
| approved youtube channels for kids | christian approved youtube channels for kids; educational youtube channels for 10 year olds |
| youtube parental control app | parental control youtube app android; best parental control app for youtube; free parental control app for youtube; youtube kids parental controls app |
| kids video app parental | (no suggestions) |

### Highest-value keywords (ranked by how close they are to our app)

1. **safe youtube for kids** / safe youtube app for kids (the exact need)
2. **youtube kids alternative** (people who already know YouTube Kids is not enough)
3. **safe videos for kids** / safe kids videos (works without the word YouTube)
4. **whitelist youtube channels** / approved youtube channels for kids
5. **no youtube shorts for kids** / youtube without shorts
6. **parental control youtube app android**
7. Long tail: "youtube kids alternative app", "free parental control app for youtube", "safe youtube alternative for kids"

Note: "kids video app parental control" returned nothing in autocomplete, so do not build the title around it.

### Google Play autocomplete and ranking
Could not verify. Play's suggest endpoint returned 404 and the Play search page needs JavaScript. Check by hand in the Play Console (store listing experiments) or the Play app before final copy.

### Competitor titles seen (Google Play and App Store)

| App | Store | Title style |
|---|---|---|
| WatchSafe: YouTube Control | Play | brand + ": YouTube ..." (paid) |
| TinyTuber Kids: Safe Videos | Play | brand + ": Safe Videos"; listing says "not affiliated with YouTube or Google" |
| Kivvie | AlternativeTo | brand only; approved channels, no Shorts or comments |
| Kids Guardian: Safe YouTube | App Store | brand + ": Safe YouTube" |
| Streamu: Only videos you trust | App Store | brand + tagline |
| YT Kids by Channel Lab / Channel Lab: A safe YT Kids | App Store | uses "YT" |
| WhitelistVideo - Safe Youtube | App Store | keyword-style name |
| YouApprove: Safe YouTube Kids | App Store | brand + keywords |
| Safe Vision Kids for YouTube | App Store | "for YouTube" phrasing |
| KidShelf Safe Videos | App Store | brand "KidShelf" (see collision notes) |
| VidCove, Visor: Family Approved, Safe Stream App, Tubely | App Store | various |

Pattern: almost everyone uses `Brand: Safe ...`. The market is crowded with generic names ("Safe Stream", "WhitelistVideo"), so a distinctive brand is a real edge. Several competitors put "YouTube" or "YT" in the title; see section 2 for why we should not.

Sources:
- https://suggestqueries.google.com/complete/search (queries above, fetched directly)
- https://play.google.com/store/apps/details?id=com.watchsafe.app
- https://play.google.com/store/apps/details?id=com.tinytuber
- https://alternativeto.net/software/kivvie/about/
- https://apps.apple.com/app/id6758027372 (Kids Guardian)
- https://apps.apple.com/us/app/id6448315155 (Channel Lab)
- https://apps.apple.com/us/app/whitelistvideo-safe-youtube/id6757363448
- https://apps.apple.com/us/app/id6748365901 (YouApprove)
- https://apps.apple.com/app/id1273458074 (Safe Vision Kids for YouTube)
- https://support.google.com/youtubekids/answer/6172308 (YouTube Kids "approved content only" mode, our direct alternative)

---

## 2. Policies on naming

### YouTube Branding Guidelines
Source: https://developers.google.com/youtube/terms/branding-guidelines

- Quote: "You must never use the YouTube name or any abbreviation, acronym, or variant of the word YouTube, such as YT or You-Tube in conjunction with the overall name of your application." Examples of banned names: "YouTube for Kids", "YouTube Education".
- Quote: "you may reference the fact that your app is for YouTube or works with YouTube." Example given: "great app for YouTube".
- "Tube" alone: the page does not address it. Treat it as a risk, not a safe harbour (a name like "KidTube" invites a "variant of YouTube" complaint). We avoid it.
- Logos: any YouTube logo "must link back to YouTube content or to a YouTube component of that application"; do not make it the most prominent element; use only the logos provided, not recolored (the "developed with YouTube" logo may be one colour).

### YouTube API Services Developer Policies
Source: https://developers.google.com/youtube/terms/developer-policies

- No explicit rule on "YouTube" or "YT" in an app name (the naming rule is in the branding guidelines above).
- III.F.2.a: must "make clear to the viewer that YouTube is the source of the relevant content".
- III.F.2.b: must not be shown "in a way that suggests that the content is originating from YouTube".
- III.F.2.c: must not "interfere with or obscure any attribution provided by YouTube".
- III.G.2.d: own branding is allowed "as long as that branding complies with the YouTube Branding Guidelines".
- III.D.1 and III.D.2: do not "mask or misrepresent your identity or your API Client's identity".
- III.I.11: must not "confuse, deceive, defraud, mislead, misrepresent ..." anyone.

(Fetched through a summarising tool. Re-read the sections on the live page before the Play review.)

### Google Play metadata policy
Source: https://support.google.com/googleplay/android-developer/answer/9898842

- "Your app title must be 30 characters or less."
- "Avoid using repetitive or unrelated keywords or references." and "Don't use repetitive keywords or deceptive claims like 'best game ever.'"
- "Don't use emojis, emoticons, or repeated special characters in these metadata elements." Also: "Don't use special characters or all caps to manipulate search ranking."
- "Don't use text or image in the app title, icon, or developer name that indicate store performance or ranking" (for example "#1", "App of the year").
- "Don't use a celebrity's name or a brand's logo without permission."
- No short-description character limit stated on that page. Play Console enforces 80 characters, which we use.

### What this means for us
1. Do NOT put "YouTube", "YT" or "Tube" in the **app name or Play title**. Competitors that do (WatchSafe, Kids Guardian, Channel Lab) are exposed to a takedown.
2. DO say "YouTube" in the **short description and long description** ("for YouTube" / "works with YouTube" is allowed).
3. Add a plain line in the listing and README: "Not affiliated with or endorsed by YouTube or Google." (TinyTuber does the same.)
4. Do not use the YouTube logo as the main graphic. Teemu is the hero.
5. Title uses one keyword group once ("Safe Kids Videos"): no repeats, no emoji, no rank claims.
6. The **GitHub repo name** may carry "youtube" as a keyword (it is not the app name), but keep the product name "Teemu Shelf" everywhere users see it. If Google objects, drop `youtube` from the repo name (see fallback in section 4).

---

## 3. Eight candidate names and collision checks

Method: App Store via the iTunes Search API (fetched 2026-11-30); GitHub via `gh api search/repositories` and users API; web via WebSearch exact-phrase queries; Google Play via WebSearch of play.google.com (no direct Play search was possible). Trademark databases (USPTO, WIPO, Pakistan IPO) were NOT searched: **could not verify** for every name. Run a trademark search before launch.

Shared finding for every "Teemu" name: searching "teemu" in the App Store returns **Temu: Shop Like a Billionaire**, AliExpress and SHEIN, so the store treats it as Temu. On GitHub "teemu" has 360 repos in name/description (mostly Finnish developers named Teemu, for example `Teemu/pytest-sugar`) and the user `teemu` exists. "Teemu" is a common Finnish first name (web results are people). So the single word is weak; the **pair** is what is distinctive.

| # | Name | Play | App Store | GitHub | Web / trademark | Verdict |
|---|---|---|---|---|---|---|
| 1 | **Teemu Shelf** | No listing found (search surfaced only unrelated Family pages) | 0 matching apps; results drift to Temu-type shopping apps | 0 repos for the phrase; `teemu-shelf` and `teemushelf` users/orgs not taken; `Orenda-Project/teemu-shelf*` free | Exact phrase: no product; only people named Teemu and furniture shelves. Trademark: could not verify | Best. Clear metaphor, free everywhere checked |
| 2 | Teemu Nest | No listing found | 0 matching ("Nest Finder" and "The Nest FREE" kids games are different names) | 0 | No product found | Good runner-up. "Nest" suggests a safe home; Nest is a Google brand word (Google Nest), small risk of looking affiliated |
| 3 | Teemu Perch | No listing found | 0 matching ("PerchIQ" is unrelated) | 0 | No product found | Good runner-up. Parrot perch fits; "Perch" is a common word in other products |
| 4 | Teemu Watch | No listing found | 0 matching | 0 | Only Swatch/watch pages (word "watch") | Weak: "watch" reads as a smartwatch |
| 5 | Teemu Pick | No listing found | Results show Temu and game "Pick" apps | 0 | No product found | Weak: closest to "Temu" sound plus pick/shopping feel |
| 6 | Tota Watch | No kids video app named Tota found on Play | 0 matching | 32 repos but only unrelated "total watch time" scripts | "Tota" is Urdu for parrot (nice) but a common word; Play has many look-alike developer names (TOT ENT, Tottini...) | Fine culturally, poor search: "tota" is typed as "total" |
| 7 | Mitthu Shelf | No Play listing found | 0 matching | 0 | "Mitthu" is the Urdu pet name for a parrot, but one web result is about "Mian Mithu", which appears to be a public figure in Pakistan; avoid the association | Avoid |
| 8 | Perchtube | n/a | 0 matching ("PlayTube", "Rinox - PeerTube Client" nearby) | 0 | Contains "Tube": YouTube branding risk | Reject on policy |

Competitor-adjacent collision to know about: **KidShelf Safe Videos** (App Store) is a kids safe-video app whose brand is close to "Shelf". "Teemu Shelf" differs by its first word, but keep "Teemu" always attached to "Shelf" and do not use "Shelf" alone or "KidShelf"-style names. Could not verify who owns "KidShelf" or whether it is on Google Play (the exact-phrase search found nothing).

Sources:
- https://itunes.apple.com/search (queries by name, fetched directly)
- https://api.github.com/search/repositories and https://api.github.com/users/teemu (via `gh api`)
- Web searches for each name (no source page found means "no product found", not a proof)
- https://thefridaytimes.com/08-Jul-2016/in-praise-of-mian-mithu (the Mithu association)

---

## 4. Final recommendation with copy

### Name: Teemu Shelf
Say it: "TEE-moo shelf". In Urdu script: ٹیمو شیلف. Two short words, easy for children and parents to say.

### Play Store
- **Title** (29/30): `Teemu Shelf: Safe Kids Videos`
- **Short description** (75/80): `Parents pick the YouTube videos. Kids watch only those. No feed, no Shorts.`
- **First two lines of the long description** (use the keywords naturally, once each): "Teemu Shelf is a safe YouTube alternative for kids. Parents paste the links to YouTube channels, playlists and videos they approve, and the child sees only that library: no feed, no Shorts, no recommendations, no endless scroll." Then: "Not affiliated with or endorsed by YouTube or Google."
- Developer name: Taleemabad (or Orenda Project), not a ranking word.
- Category: Parenting or Education; follow Play Families policy for a child-facing app.

### GitHub
- **Repo name:** `teemu-shelf-safe-kids-videos` (lowercase-hyphen; brand first, then words people type: safe, kids, videos; "youtube" is left out of the repo name to stay clear of the branding rule and goes in the description and topics). Free in Orenda-Project at time of check. Rename from `kids-safe-video`: GitHub keeps redirects for the old URL.
- **Description:** `Teemu Shelf: open-source Android app. Parents approve YouTube channels, playlists and videos; kids see only that library. No feed, Shorts or recommendations.`
- **README H1:** `Teemu Shelf: safe YouTube for kids`; put "safe youtube alternative for kids, approved channels only, no Shorts" in the first paragraph (Google reads it).
- **10 topics:**
  1. `android` (187k repos)
  2. `kotlin` (85k)
  3. `parental-control` (457)
  4. `parental-controls` (314)
  5. `youtube-kids` (7)
  6. `child-safety` (205)
  7. `youtube-api` (5k)
  8. `open-source`
  9. `kids`
  10. `edtech`

  Counts are from `gh api search/repositories?q=topic:...` on 2026-11-30. Small topics (`youtube-kids`, `child-safety`) are where a new repo is easiest to find; big ones help reach. `kids` and `edtech` counts were not checked.
- Fallback if YouTube objects to "youtube" in the repo name: `teemu-shelf-safe-kids-videos`.
- Existing competing open-source repos to differentiate from: `degipe/YouTubeWhitelist`, `noamgk1/kidtube`, `juanmarques/KidsTube`, `quantanex-tech/TrusTube`. None use a distinctive brand, so a branded name stands out.

### Runner-ups
1. **Teemu Nest**: `Teemu Nest: Safe Kids Videos` (28), repo `teemu-nest-safe-youtube-kids`. Nest = safe home. Small risk of looking like a Google Nest product.
2. **Teemu Perch**: `Teemu Perch: Safe Kids Videos` (29), repo `teemu-perch-safe-youtube-kids`. Perch = where the parrot sits. "Perch" is a common word.

### Collision risks and open checks
- "Teemu" vs **Temu**: search engines and stores may autocorrect. Mitigation: always write "Teemu Shelf" as a pair, put the parrot icon in the listing, keep "Safe Kids Videos" in the title, and add "Teemu" plus "parrot" in the long description.
- "Shelf" vs **KidShelf Safe Videos** (App Store): different first word; could not verify Play presence or ownership.
- Trademarks (USPTO, WIPO, Pakistan IPO) for "Teemu Shelf": **could not verify**. Do this before launch.
- Google Play search and autocomplete: **could not verify** from this environment. Search "Teemu Shelf" in the Play app before submitting.
- Policy wording was read through a summarising fetch tool; re-read the quoted rules on the live pages at submission.

> **Update 2026-12-07:** the owner renamed the repo to `teemu-shelf-safe-youtube-for-kids` for search. If YouTube objects to "youtube" in the name, fall back to `teemu-shelf-safe-kids-videos`.
