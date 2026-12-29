---
description: 'Roblox events and updates tooling (limits, fields, notifications, off-platform featuring), experience notifications (limits, opt-in, API), cadence advice from named developers, and horror-game live-ops ideas. Read before planning an update, event or seasonal drop.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Live ops and updates

Labels: **[doc]** Creator Hub page read 2026-12-03; **[post]**; **[community]** (named developer or forum, unverified); **[inference]**.

## How-to / examples
**Events [doc].**
- Creator Hub "Events & Updates". Needs the Manage experience events permission (or sole ownership). Up to **10** ongoing or upcoming events at once.
- Fields: thumbnail (default is the main one), category, title, subtitle, optional description, start/end, place (joiners spawn in the event place if it is not the start place), public or private. Private events can be switched to public later.
- Appears on the event page, the experience page, and the group page if made by a group admin. Players hit Notify Me and get an inbox notification at start; they can also opt into push.
- Trending Events needs all of: started within 7 days, 1,000+ RSVPs, public.
- Join attribution: the event ID is in `player:GetJoinData()`, so you can count event joiners separately ([[rbx-analytics-and-metrics]]).
- Ended events keep their page but cannot be joined.

**Update announcements [doc].** 60 characters max, one per 3 days, shows views, visit rate and unfollow rate. Be specific; "bug fixes" tells players nothing; do not spam.

**Off-Platform Featuring [doc].** Submit at least 7 days before start, public time-limited event or significant update, complete metadata. Selected events typically run 7-30 days; picked on DAU growth, playtime, retention, monetization, trends and season fit. Rejections come with no feedback. Avoid editing after submitting.

**Experience notifications [doc].**
- Eligible after 100 visits. Opted-in users 13+ get a message in their notification stream with a join button. Set the string (99 characters) in Creator Dashboard, send server-side with `createUserNotification` (Open Cloud package from the Creator Store) or Open Cloud API; launch data up to 200 bytes is read with `GetJoinData()`.
- **1 notification per user per day per experience**, plus an aggregate daily cap across experiences. Reach is adjusted by a spam system: higher engagement, more reach. Older "1 per 3 days" statements are outdated.
- Opt-in: `ExperienceNotificationService:PromptOptIn()`; text cannot be changed; not shown to under-13s, already-opted-in users, or anyone who saw it in the last 30 days. Call `CanPromptOptInAsync()` in a `pcall` first. Prompt after a good moment (round won, first win), not on join **[inference]**.
- Never require notifications to play; no fake time pressure or disguised ads (Roblox best practice, Community Standards).
- A/B a message by creating a new string; edits make a new row. Stats appear after 100 impressions.

**Cadence advice from developers [community].**
- Trihex Studios (Redcliff City, two founders) ran weekly sprints and shipped updates immediately; they tracked retention, session length and custom design events **[GameAnalytics, Mar 2025]**.
- Wonder Works: stagger big updates (60% on day one, rest weekly), start seasonal content early so the climax lands on the event, use a battle pass to retain between updates **[DevForum roundtable]**.
- Fantasy Forest solo dev: content additions (new animals, a decoration mode) moved session time from about 9 to 13 minutes; the algorithm followed ([[rbx-analytics-and-metrics]]).

**Applied to a horror/infection game [inference].**
- Weekly small drop (one map, one infected variant, one cosmetic) beats a monthly dump because Home now looks at play days across 28 days ([[rbx-discovery-algorithm]]).
- Time-limited events fit the genre: a holiday infection mode, a boss round, a limited skin. Put the event in Events & Updates with its own thumbnail and a shareable page.
- A globally synced moment (timed countdown, server-wide event) gives creators something to film ([[rbx-community-and-groups]]).
- Always mark what is new via the update announcement and promotional text ([[rbx-icons-thumbnails-and-titles]]) instead of title tags.

**Under a volume strategy ([[rbx-game-factory-playbook]]) [inference].** Update budget is the limiter. Give each keeper its weekly drop and each unproven game nothing; Home rewards play days across 28 days, so updating five mediocre games splits the effort that one retained game needs. One notification and one event per game per cycle, never one shared blast: notifications are capped at one per user per day per experience plus a cross-experience daily cap (see above), and the spam system lowers reach for low engagement. Reuse event art templates, but each event page needs accurate text.

## Gotchas
- Impressions can dip after an event ends because players moved to Continue; compare D1 of the event cohort first ([[rbx-discovery-algorithm]]).
- Announcements are the older format and may merge into events **[doc]**.
- Rewarding login days is allowed, but paid random rewards need odds and PolicyService checks ([[monetization-and-retention]], [[reward-schedules-and-gambling-ethics]]).
- Test each update in a private/unpublished copy first; a broken update on a Saturday peak wastes the best traffic day **[inference]**.

## Related
- [[rbx-discovery-algorithm]] — why return days matter more than one big drop
- [[rbx-analytics-and-metrics]] — measure each drop
- [[rbx-community-and-groups]] — where to tell people before an update
- [[monetization-and-retention]] — rewards and shops tied to events
- [[gl-activities-design]] — designing the timed events and dailies the tools ship

## Sources (checked 2026-12-03)
- https://create.roblox.com/docs/production/promotion/events-platform
- https://create.roblox.com/docs/production/promotion/experience-notifications
- https://www.gameanalytics.com/blog/advice-from-the-devs-built-community-on-roblox (17 Mar 2025)
- https://devforum.roblox.com/t/level-up-designing-for-youtube-engagement-roundtable-ft-kreekcraft-and-wonder-works-studio/1781335
- https://devforum.roblox.com/t/from-0-to-2000-players-in-4-weeks-fantasy-forest-launch-post-mortem/2044257
