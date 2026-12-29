---
description: 'Step-by-step launch order for a new Roblox game: publishing permissions and age gates (2026), content rating for horror, what to prove before inviting traffic, what real postmortems say about the first weeks, and a day-by-day checklist. Read before the first public publish.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Launch playbook

Labels: **[doc]/[post]** Roblox pages read 2026-12-03; **[postmortem]** one named developer, one game, unverified numbers; **[inference]** my plan from the sources. There is no official "soft launch" feature on the pages read; the steps below use private/unlisted publishing and the rules that exist.

## How-to / examples
**1. Know your gates before you build the schedule [post, effective 19 May 2026].**
- Personal use: anyone. 16+ and Trusted Friends: age check, account in good standing, 2 days old.
- All ages (the only way to reach under-16 players, including Kids and Select): all of the above plus ID verification, 2FA, Roblox Plus/Premium or a one-time refundable 1,000 Robux per-game fee, and passing an evaluation (first trialed with age-checked 16+ users; progress shows in Creator Hub). Check status on the publishing permissions page.
- Kids and Select catalog entry needs 500 Highly Engaged Players; keeping eligibility needs 25 over 60 days (lowered 16 July 2026). Expedited review: 100,000 Robux refundable, up to 48 h; meant for studios **[post]**.

**2. Pick the content rating on purpose.** Answer the maturity questionnaire honestly. Fear is graded by how often scary elements and horrifying elements (jumpscares, sustained tension) occur: not often / often / very often; frequent fear "tends to require higher ratings". Defaults [doc]: Minimal/Mild reach Kids and Select; Moderate reaches Select (9-15) and standard 16+; Content May Vary = age-checked 16+; Restricted = age-verified 18+. A game with no rating is restricted for everyone. Ratings change what Search, Home and Charts can show. For a horror/infection game aiming at the large young audience, expect Moderate unless the scares are mild: decide that before designing jumpscare frequency **[inference]**.

**3. Pre-launch proof (private build, friends) [inference].** Before any traffic, a stranger-free test should show: they finish the first round without help; they ask "again?"; first 5 minutes reach the fun (Roblox onboarding guidance, [[monetization-and-retention]]); no crash on a low-end phone. Log onboarding funnel steps from day one ([[rbx-analytics-and-metrics]]).

**4. Store page ready.** Custom icon, 2-5 thumbnails showing real gameplay, one gameplay video, description that matches the game, promotional text empty until needed ([[rbx-icons-thumbnails-and-titles]]). Default thumbnail = no Home impressions ([[rbx-discovery-algorithm]]).

**5. Launch week [inference + postmortem].**
- Publish public when a weekend is ahead: Home traffic peaks on Saturdays [doc].
- Tell friends, Discord, short clips; send demo to 5-10 small genre-matched creators ([[rbx-community-and-groups]], [[creator-outreach]]).
- Watch hourly: bounce (under 60 s) and D1 of the first 100-300 new users. If bounce is high, the tile promises something the first minute does not deliver; fix before spending anything.
- Optional: a small Plays campaign only after D1 looks healthy ([[rbx-ads-and-sponsorships]]).

**6. Weeks 2-5.** One update per week at the same time; each update gets an event or announcement ([[rbx-live-ops-and-updates]]). Change one thing at a time and read D1, session time, play days.

**What real postmortems report.**
- Fantasy Forest (solo dev, Nov 2022): first public release 7 Oct; spent about 40k Robux on ads in week one; stayed under 100 concurrent; stopped ads, added content, concurrency 500 on 22 Oct, 1,000 on 29 Oct, 2,000 on 5 Nov. Top-200 D1 but below-top-1,000 session time at first; session rose from about 9 to 13 minutes after content adds. His rule: release prototypes early, track D1 and session time, patience measured in weeks **[postmortem]**.
- Welcome to Bloxburg: no advertising at launch; players roughly doubled daily from about 20 on day one, then word of mouth and YouTube **[search result summary of a DevForum testimonial; unverified]**.
- Flee the Facility: slow for about a month until Xbox players arrived **[same, unverified]**.
- Overlook Bay (Wonder Works): launched paid at 25 cents, sold 1.2 million copies in two weeks, went free at week four; studio says it never pays for users **[HackerNoon interview]**. A studio with a creator network; not a solo template.
- Grow a Garden is an outlier (helped by big-studio live updates per one summary); do not plan from it **[unverified]**.

**First-1,000-visits checklist [inference].** (a) tile honest; (b) onboarding funnel logging; (c) 10-20 friends in a private test; (d) three small creators pitched with a demo; (e) Discord link on page; (f) update schedule written down for 4 weeks; (g) no ad spend until the organic funnel works.

**Under a volume strategy ([[rbx-game-factory-playbook]]) [inference].** Steps 1-2 happen once for the account, not per game: gates, ID, 2FA, Plus (which avoids the 1,000 Robux per-game fee). Step 3 shrinks to a private friends test per game with a shared kit and the same funnel step names. Step 4 reuses a thumbnail template. Step 5 drops creator pitches and ads for most games: publish quietly on a Thursday or Friday, let the tile test run, and only pitch creators for a game that has already passed keep/kill. Step 6 applies only to keepers; killed games get no updates. Each game still needs its own honest metadata and rating.

## Gotchas
- Policy numbers (fees, thresholds) changed several times in 2026; re-read the publishing page before publishing.
- Moderate-rated horror cannot be reached by Kids accounts; do not count on that audience for the first spike.
- Fear that is "very often" can push the rating to a tier that hides the game from Home for many users ([[rbx-discovery-algorithm]]).
- A forum complaint says policy fees and age gates hurt new developers **[community]**; Roblox gave a free 6-month Plus grant to about 100,000 existing creators with 100+ playtime hours in 30 days before 13 April 2026, which a new account does not get **[post]**.

## Related
- [[rbx-discovery-algorithm]] — what the algorithm scores after launch
- [[rbx-analytics-and-metrics]] — the numbers to watch in week one
- [[rbx-community-and-groups]] — testers and creator coverage
- [[scoping-and-mvp-triage]] — cutting the first version small
- [[finishing-solo-projects]] — getting to a publishable build
- [[game-metrics-that-matter]] — which numbers to judge the launch by
- [[platform-comparison]] — whether Roblox is the right platform for this game

## Sources (checked 2026-12-03)
- https://devforum.roblox.com/t/new-publishing-requirements-evaluation-process-for-games/4573166 (13 Apr 2026)
- https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717
- https://create.roblox.com/docs/production/promotion/content-maturity
- https://devforum.roblox.com/t/from-0-to-2000-players-in-4-weeks-fantasy-forest-launch-post-mortem/2044257
- https://hackernoon.com/finding-success-on-roblox-launching-games-with-zach-letter-of-wonder-works
- Bloxburg, Flee the Facility, Grow a Garden: search-result summaries only (devforum 282656, 468266; gamesbeat Jandel interview)
