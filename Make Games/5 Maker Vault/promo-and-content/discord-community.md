---
description: 'Running a small Discord for a mod, game or music project: starter channel layout, roles, onboarding, AutoMod, moderation tiers, announcement habits, and how to avoid the dead-server look. Read before creating or restructuring a Discord server.'
tags: [promo-and-content]
updated: 2026-12-03
---
# Discord community

Mostly from Discord's own developer docs for game communities (read 2026-12-03) plus one older practitioner post. Labels: **(Discord)** official, **(practitioner)** one person's setup, **(inference)** mine. Bot-building for Discord is a separate topic; this is about the server.

## Recommendations
- Start small and add channels only when they are needed; empty channels make a server look dead (Discord).
- Announcements use plain wording; no hype, no pings for nothing.

## How-to / examples
**Starter layout** (Discord's game-community guide, trimmed for a one-person project)
- Read-only: `#rules-and-info`, `#announcements` (set as an Announcement channel so other servers can follow it).
- Talk: `#general` (or `#mod-discussion`), `#feedback` and `#bug-reports` as Forum channels with tags such as Under Review and Implemented.
- Staff-only: `#dev-chat`, `#admin-log` (every moderation action and the reason).
- Later, only if asked for: `#off-topic`, `#showcase` (players post builds or clips), `#lfg`.
- Give every channel a topic line saying what belongs there.
- Bug-report post rule: steps to reproduce, platform, game version, mod version, crash log (Discord's list is repro steps, platform and version; the rest is inference for mods).
- Practitioner layout (an older, undated Game Developer post about an indie publisher's server): uncategorized landing channels, main topics, one channel per big project, an Archive category for dead channels (read-only, still searchable), private categories for staff and VIPs.

**Roles** (Discord)
- Core: Developer/Staff so people can spot you, Moderator so you can delegate without giving Admin. Optional player roles (by mod, by interest, by milestone).
- Permissions: `#announcements` is read and react for everyone, post for Developer and Moderator. Forum channels: everyone posts; thread management for Moderators. Private channels: turn View Channel off for @everyone and grant it to staff.
- Use "View Server As Role" to test before opening the server.
- Ping by role, not @everyone, so people only get alerts they opted into (practitioner).

**Onboarding screen** (Discord; thresholds via a Discord help page seen in search)
- Keep it short: rules acknowledgement, one role or interest question, channel suggestions based on the answer. Preview it in Server Settings before launch.
- Community Onboarding needs at least 7 default channels and at least 5 of them public with chat allowed (reported from Discord support pages; check Server Settings > Onboarding for the current rule). Small servers often cannot meet it, so a pinned `#rules-and-info` with a role reaction is the fallback (inference).
- Turning on Community unlocks announcement channels, forum channels, onboarding, discovery and Insights; Insights need 500 members (Discord). Enabling Community does not make the server publicly discoverable; that has extra requirements.

**Moderation basics** (Discord)
- Verification: require a verified email or phone in Safety Setup; turn on Raid Protection and CAPTCHA.
- AutoMod (Server Settings > AutoMod, needs Community on; Manage Server or Administrator): one Commonly Flagged Words filter, up to 3 custom keyword filters of up to 1,000 keywords each, a spam-content filter, and a mention-spam filter with a limit up to 50 (limits as summarized from Discord pages; unverified directly). Send alerts to `#admin-log`.
- Action tiers: warning or timeout for most things; immediate ban only for spammers, disturbing content or clear disruptors. Developers can timeout and kick; permanent bans stay with Moderators. Require 2FA for mod actions and check @everyone has no risky permissions.
- Moderators are best chosen from consistent, friendly regulars who set tone rather than ban (Discord blog case study of an indie strategy game).

**Announcement habits**
- One post per release or milestone, in `#announcements`, with a thread open for reactions. Tag the role for people who opted in to updates.
- During quiet stretches, a one-line "working on X, more soon" keeps the server alive (Discord).
- Close the loop in public: when a bug or suggestion ships, say so and credit the player by name (Discord).
- Do not just repost from other platforms; add context or ask a question (Discord).
- Mod updates: copy the changelog from the mod page, plus one line on who should update (inference). A webhook from the release page into `#announcements` is possible; not verified here.

**Not looking dead**
- Aim for at least one genuine developer reply a day (Discord's own suggestion). If that is impossible, say the reply window in the topic of `#rules-and-info` ("I answer on [days]") (inference).
- Give newcomers a first action: "post a screenshot of your build", "tell me which block you want next". Ask specific feedback and show what you did with it.
- Run about one event a month; AMAs can be 30 minutes, playtest windows or patch-preview chats also count (Discord). Consistency beats volume.
- Let in-jokes become custom emoji and stickers; credit fan art when it becomes one (Discord).
- A concrete reason to join works: early access to builds, test branches, a role that matters (Descenders team gave beta access to joiners; Discord blog case study).
- Make Discord the place for conversation and the store or mod page the place for the public record (inference, from a secondary guide); put one permanent invite link in every page, video description and mod page.

**Bots worth it**
- Use Discord's own AutoMod first. A reaction-role bot (e.g. Zira, per that older post) or Discord's onboarding for roles; a welcome/auto-role bot (Dyno in that post). Those names come from the older post; verify the bots are still maintained before adding one (inference).
- A bot tied to the project (release announcements, role from an in-game or mod milestone, giveaways) is the high-value kind, per Discord's guide.

## Gotchas
- Too many channels at launch shows a wall of empty rooms.
- Member count is not engagement; do not judge by it (Discord).
- Mod pages that put "Join Discord" first read like a donation or ad pitch; keep the description about the mod ([[mod-and-game-pages]]).
- Permissions mistakes (writable `#announcements`, visible staff channels) are easy; test with View Server As Role.
- Several Discord help pages blocked automated fetching, so numbers marked "via search" should be checked in the settings screens.

## Related
- [[mod-and-game-pages]] — where the invite link lives
- [[devlog-and-build-in-public]] — what to post in announcements
- [[game-onboarding-and-accessibility]] — first-minute thinking applies to a server too

## Sources
Checked 2026-12-03.
1. https://docs.discord.com/developers/game-development/how-to-create-a-community-for-your-game - channels, roles, onboarding, moderation, events, dead-server advice
2. https://www.gamedeveloper.com/business/dissecting-discord-how-to-set-up-an-indie-game-discord - older practitioner layout, roles, bots
3. https://discord.com/blog/how-to-build-an-active-and-engaged-indie-game-community-with-discord - roles, events, case study
4. https://support.discord.com/hc/en-us/articles/11074987197975 - Community Onboarding FAQ (page returned 403; thresholds via search summary)
5. https://support.discord.com/hc/articles/4421269296535 - AutoMod FAQ (403; limits via search summary of Discord pages)
6. https://discord.com/blog/how-we-used-discord-to-build-a-dream-community-for-our-game-descenders - beta-access incentive (via search summary)
