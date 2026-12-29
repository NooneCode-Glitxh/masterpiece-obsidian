---
description: 'Roblox icon, thumbnail, gameplay-video and title rules and specs, thumbnail personalization (the built-in testing), promotional text replacing update tags, and what to avoid. Read before making or changing any store-page art or name.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Icons, thumbnails, videos and titles

Labels: **[doc]** Creator Hub page read 2026-12-03; **[post]** DevForum post; **[community]**; **[inference]**. The tile is what play-through rate measures ([[rbx-discovery-algorithm]]), so this is the cheapest lever.

## How-to / examples
**Specs [doc].**
- Icon: square, at least 512x512, shown as small as 150x150 so check it at that size. One icon per locale; must pass moderation. An auto icon is generated on first publish.
- Thumbnails: 16:9, ideally 1920x1080; jpg/gif/png/tga/bmp; up to 10 images or videos per game page; non-16:9 gets stretched. Personalization uploads under 3 MB. Keep key content off the bottom edge (player-count text can cover it).
- Default/auto thumbnail = not eligible for Home impressions ([[rbx-discovery-algorithm]]).

**What the docs say works [doc].** Sharp, high resolution; show in-experience mechanics and gameplay; colour and theme signal genre (their example: bright and comical vs dark and stormy for horror; heavy contrast suits horror in the icon page); avoid ambiguous graphics.

**Testing: thumbnail personalization (not classic A/B) [doc + post].**
1. Creator Hub > Creations > Places > Thumbnails > Home Page tab.
2. Activate 2 to 5 thumbnails. With one active, everyone sees it and nothing is tested.
3. Roblox shows each to random users, measures QPTR per user group (qualified plays divided by Home impressions), then gives each group more of its winner. Table fills after a few hours: impressions, qualified plays, average playtime, QPTR, winning segment.
4. Roblox-reported results: average QPTR +8.5% in testing, some games +50%. Staff tips: test several new thumbnails with each major update then hold until the next; do not pull thumbnails early; make candidates meaningfully different; keep multiple winners live.
5. No official icon test exists; icon A/B is a repeated forum request **[community]**. Change the icon rarely and note the date so you can read Acquisition before and after **[inference]**.

**Gameplay video [doc + post].** Free, 3 uploads per month (rejected ones count). Allowed: real gameplay, varied angles, minor post-processing, in-game UI text, catalog music, logo overlay. Banned: content not in the game, enhanced graphics, real-life footage, voiceover, lyrics, ads or claims like "50% off". Home autoplay since 29 July 2026; Roblox reports up to +39% playtime from Recommended For You in tests ([[rbx-discovery-algorithm]]). Upload in Place settings > Videos.

**Titles and the update tag question.**
- Roblox has no published rule I could find for or against "[UPDATE]" or "[NEW]" in titles. What is documented: titles that lead with monetary giveaways limit exposure, and name/metadata must match the content rating [doc].
- Community practice is bracket tags and countdowns in the title **[community]** (one DevForum thread describes countdown titles). Roblox's answer is **Promotional Text**, a beta field in Creator Hub > Creations > Game > Game details (all creators 3 Nov 2026) for a mode, update, status or event, so the name stays short **[post]**. It shows mainly on Home and detail pages. Roblox warns that for some test audiences names with brackets, parentheses or emoji may display shortened **[post]**. Use promo text, keep the real name clean.
- Name edits go through the text filter; a rejected title can stay stuck, so test the change early, not on update day **[community]**.
- Pick a name and art that are original: copies of an existing game's metadata or place files can reduce exposure ([[rbx-discovery-algorithm]]).

**For a horror/infection game [inference].** Dark, high-contrast, one readable subject (monster face or silhouette) beats a crowded collage at 150x150. Show the infection mechanic actually happening in thumbnails 2 to 5 (survivor vs infected, UI visible) since the docs require imagery that matches gameplay. Wonder Works says a slightly unsettling antagonist on an icon drew curiosity **[source: HackerNoon interview]**.

## Gotchas
- The June 2026 change was aimed at click-bait tiles that get clicks but poor retention. A tile that over-promises raises bounce, which is now measured explicitly (under 60 s, 61-180 s).
- Do not add pricing or "free Robux"-style claims to titles, thumbnails or video; each is a stated limiter.
- Horror text on the tile must still fit the age rating of the game page; Roblox asks creators to change titles that mention sensitive issues the game does not focus on **[post]**.
- Personalization needs enough impressions; with tiny traffic the table can be noise. Roblox does not state a minimum **[unverified]**.
- Third-party commentary argues the dashboard encourages stopping tests early **[community]**.

## Related
- [[rbx-discovery-algorithm]] — why PTR and bounce make honest tiles win
- [[rbx-live-ops-and-updates]] — event thumbnails and when to refresh tile art
- [[youtube-titles-thumbnails]] — off-platform titles and thumbnails, different rules
- [[mod-and-game-pages]] — page copy habits that carry over to the description
- [[game-ui-by-genre]] — horror art direction for in-game UI

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/production/publishing/thumbnails
- https://create.roblox.com/docs/production/promotion/game-icons
- https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689
- https://devforum.roblox.com/t/beta-promotional-text/4973915 (3 Nov 2026)
- https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571
- https://hackernoon.com/finding-success-on-roblox-launching-games-with-zach-letter-of-wonder-works
