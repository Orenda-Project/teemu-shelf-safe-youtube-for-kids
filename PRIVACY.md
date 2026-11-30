# Teemu Shelf privacy policy (DRAFT)

> **Draft. Not legal advice. Needs legal review before launch.**
> This text describes how Teemu Shelf is *designed* to work. Nothing is built yet, so nothing here has been tested, captured on the network or audited. Every statement must be checked against the real app (including a network capture and the Google Play Data safety form) and by a lawyer before this policy is published. Items marked [to confirm: ...] are open.

Last updated: [to confirm: date of publication]
Who we are: Taleemabad [to confirm: legal entity name and address]
Contact: [to confirm: privacy contact address]

## The short version

- You do not make an account. We do not ask for your name, email or phone number.
- What a parent adds (links, child profiles, settings, PIN) stays on the phone.
- We do not run a server that receives your data. We use no ads and no analytics.
- Videos are played by YouTube's own player. YouTube's terms and Google's privacy policy apply to that part.

## Who this is for

Teemu Shelf is a tool for **parents and carers**. A parent sets it up and chooses what a child can watch. By setting up the app, the parent confirms they are the child's parent or legal guardian and accepts this policy on the child's behalf. The child does not enter any information in the app.

## What stays on your device

The app stores these on the phone only:

- the links a parent adds (as YouTube IDs) and short-lived details about them, such as title, thumbnail address and length;
- child profile names or nicknames and picture choices that the parent types in [to confirm: whether profiles have names];
- settings, such as language, time limits and whether screen pinning is on;
- the parent PIN, stored as a hash, not as plain text;
- optionally, a local watch history. This is planned to be **off by default**, and the parent can delete it at any time. [to confirm: history feature]

None of this is sent to Taleemabad. If you uninstall the app, it is deleted. Android's own backup may copy app data to your Google account if you have backup turned on; you can control that in your phone settings. [to confirm: whether the app opts out of Android backup]

## What we do not collect

- No account, name, email, phone number, address or location.
- No advertising ID. No ads.
- No analytics or crash reports sent off the device.
- No microphone, camera or contacts.
- No personal information from children.

## YouTube API Services

Teemu Shelf uses **YouTube API Services** to find out what is in the channels, playlists and videos a parent adds, and to play them using YouTube's official embedded player.

By using Teemu Shelf you agree to be bound by the **[YouTube Terms of Service](https://www.youtube.com/t/terms)**.

Google's privacy policy applies to the data that Google handles through YouTube API Services and the YouTube player: **[Google Privacy Policy](https://policies.google.com/privacy)**.

What this means in practice:

- To look up a link, the app sends the video, playlist or channel ID to YouTube, along with the app's API key. YouTube sees the request and your phone's network address, as any website would.
- When a video plays, the YouTube player loads from YouTube. YouTube may receive information that its player normally receives, such as your network address and device details. The app is designed to use YouTube's privacy-enhanced player address and to turn off tracking for videos that YouTube marks "made for kids". [to confirm: by testing with a network capture]
- The app is read-only. It does not sign in to YouTube and does not post, like, comment or change anything on YouTube.
- Data we keep from YouTube API Services (titles, thumbnails and the like) is refreshed or deleted within 30 days. [to confirm: by implementation]
- The player may show YouTube's own ads on some videos. We do not control or block them.

Teemu Shelf is not affiliated with or endorsed by YouTube or Google.

## Children

Teemu Shelf is designed so that a child's information never reaches us. It has no child accounts, no chat, no comments, no search and no links out of the approved library. The child cannot enter personal information. Parents decide which channels and videos are in the library. We do not review them, and we cannot promise that every video in an approved channel is suitable.

[to confirm: legal review of COPPA, GDPR and Pakistani law, the Google Play Families Policy, and the "Child-Directed API Client" rules]

## Your choices

- You can delete the library, a child profile or the history inside the app, or delete all data by uninstalling the app or clearing its storage in Android settings.
- You can manage what Google collects through your Google account at [https://policies.google.com/privacy](https://policies.google.com/privacy) and your phone's settings.
- Because we hold no data about you, we have nothing to look up or export. If you think we do, write to the contact address above.

## Security

Data stays on your phone, protected by your phone's own security. The parent PIN is stored as a hash. The code is open source, so anyone can read how the app works. If you find a security problem, please follow [SECURITY.md](SECURITY.md).

## Changes to this policy

If we change this policy, we will update the date at the top and describe the change in the release notes. If a change affects children's information, we will ask the parent to accept it again before the app continues. [to confirm]

## Contact

[to confirm: privacy contact address]
