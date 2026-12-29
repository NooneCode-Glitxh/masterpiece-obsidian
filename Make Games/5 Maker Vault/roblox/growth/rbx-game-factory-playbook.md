---
description: 'Shipping many Roblox games fast and keeping the winners: shared base place and kit, time-boxed cycle, publish-then-test tile, kill-or-keep metrics, reskinning, trend scouting, and what gets games demoted or moderated (copies, misleading metadata, stolen assets, botting). Read when planning more than one game at a time.'
tags: [roblox, growth]
updated: 2026-12-03
---
# Game factory playbook

Direction: Roblox tolerates some low-effort games, so mass-producing is workable, but keep each one a good game and avoid crazy volumes. Roblox publishes no "how to run a factory" guide and no kill thresholds, so most of this is **[inference]** built on Roblox's own metric definitions and rules. Labels: **[doc]/[post]** Roblox pages read 2026-12-03; **[studio]** a named studio's account; **[community]** forum, anecdotal; **[unverified]**.

## How-to / examples
**1. Reusable base place and kit [inference].** Build once, copy per game: lobby and round loop, data saving ([[data-and-saving]]), purchase handler ([[monetization-and-retention]]), remote validation ([[networking-and-security]]), settings/UI kit ([[ui-and-feel]]), onboarding funnel logging ([[rbx-analytics-and-metrics]]), notification opt-in and event hooks ([[rbx-live-ops-and-updates]]), and a config table for theme, names, prices and tile art. Keep the kit in one source of truth (Rojo or a template place) so a fix lands in every game. Wonder Works runs a creator-network model releasing one to two experiences per week and designs for short sessions: about 10-minute experiences with around 45 stages, easy for creators to record **[studio: HackerNoon interview]**.

**2. Time-boxed cycle [inference].** Example box: day 1-2 reskin + one new twist; day 3 tile and 3-5 thumbnails; day 4 private test with friends; day 5 publish before a weekend (Home traffic peaks Saturdays, [[rbx-discovery-algorithm]]); days 6-12 observe; day 13 keep/kill call. The only evidence for "release small and early" is a solo dev who credits an RDC talk on rapid iteration and shipped a 2-week prototype that grew over four weeks **[community: Fantasy Forest postmortem]**; the box lengths are mine.

**3. Publish, then test the tile.** Activate 2-5 thumbnails on day one; personalization picks winners per user group and fills its table in hours ([[rbx-icons-thumbnails-and-titles]]). Roblox says reusing your own thumbnails across your games is fine **[post, 9 Dec 2024]**, so a shared tile template is allowed. The icon cannot be tested by Roblox; change it only with a logged date.

**4. Kill-or-keep metrics.** Roblox gives order, not numbers: fix D1 retention and session time first, then D7/D30, then payer conversion and ARPPU, then acquisition. Benchmark scorecards (comparison to similar games) need 100+ DAU **[doc: analytics]**. Home ranks on per-user averages: play-through, first-play bounce (under 60 s and 61-180 s), play days D1/D2-7/D8-28, playtime capped at 60 min/day ([[rbx-discovery-algorithm]]). Use them like this **[inference]**:
- Decide the bar from your own best game, not from a quoted number. Cited reference points only: one solo dev wanted 15%+ D1 and an 8-9 minute average session at launch and kept going when D1 was top-200 but session was weak **[community: Fantasy Forest]**; Roblox's engagement-objective ads post says give a campaign 3-5 days before judging **[post]**.
- Kill (stop updating, leave published) if after about 2 weeks and at least a few hundred new users: bounce high and D1 well under your best game's, with no benchmark movement. Keep and feed if D1 and session time beat your median game, or a play-days D2-7 curve is flat rather than falling. Promote to "flagship" when it earns enough that an update would pay for itself.
- Never judge on the first Saturday alone; seasonality and the explore/expand phase swing early numbers ([[rbx-discovery-algorithm]]).
- I found no Roblox fee for keeping a game published; the all-ages path costs a refundable 1,000 Robux per game unless you hold Plus/Premium, so budget that per game before you mass-publish **[post: publishing requirements]**.

**5. Reskinning a working game [inference + community].** A forum thread describes studios saving the core of a hit "Steal a ..." game as a template and reskinning it, with replies calling the pure copy-paste approach excessive **[community: devforum 3781082]**. Safe version: reuse your own code and systems; change the theme, map, art, naming, hook and at least one mechanic so metadata and place file are not near-identical to anything. Roblox says sequels and derivatives by the same creator, or inside the same network of groups and accounts, are not penalized, and generic names are fine if the metadata is accurate **[post, 9 Dec 2024]**. A clone of someone else's hit is the case that gets reduced exposure (section 7).

**6. Trend scouting [community + inference].** Roblox Charts: the Trending chart is games players have spent more time in over the past two weeks (Roblox chart page); other chart sorts exist but I found no official definitions **[unverified]**. Community tools such as Rotrends list trending keywords and genres **[community, devforum 3471292; not checked]**. TikTok: one DevForum poster reports about 12 million views on a hashtag from community clips without ad spend **[community, unverified]**; clip shapes in [[short-form-video]]. Rule: scout the loop (what players repeat), not the skin, then add your own spin, which Roblox's own metadata advice also recommends ([[rbx-discovery-algorithm]]).

**7. What gets games demoted, moderated or banned.**
- *Reduced exposure* (Dec 2024 post, still the text on the Discovery page [doc]): metadata or place files closely resembling existing games; metadata implying money or free Robux; metadata not matching content. Effect: not prioritized on Home and Charts, lower in search, ineligible for Home recommendations. Roblox publishes no thresholds, uses models and human review, and reclassifies on update. Roblox said a feedback route for disagreeing creators was future work in that post; the current appeal path is Support > Discovery Content Quality > Quality Reduced Exposure ([[rbx-discovery-algorithm]]).
- *Misleading thumbnails/titles*: Roblox Rules of Conduct list deceptive or sensational metadata used to drive discoverability as spam **[via search summary; the page returned 403 to my fetch]**. Video rules also ban graphics beyond what players see ([[rbx-icons-thumbnails-and-titles]]).
- *Copied assets or code*: same Rules of Conduct summary treats using another developer's code or another artist's media without permission as spam; I did not verify the exact wording. Check every Toolbox/marketplace asset license in the kit **[unverified]**.
- *Botting / fake traffic*: I found no Roblox page that names visit botting; Roblox says its systems use machine learning and throttles against automated bot attacks **[unverified, search summary]**. Ads Manager analyzes campaigns for invalid traffic and refunds fraud 14-16 days after end **[doc]**. Treat any purchased or scripted visits as bannable and also useless: ranking uses per-user retention, which bots do not produce **[inference]**.
- *IP*: using a brand's characters or logos without license risks takedowns; Roblox's help-center rule text was not read **[unverified]**.
- *Rating mismatch*: unrated or under-rated horror is restricted or moderated ([[rbx-launch-playbook]]).

**8. Quality floor ("still a good game") [inference tied to the signals].** Each game must pass before publish: first 5 minutes reach the fun; one clear loop with a reason to return tomorrow (daily goal, unlock, event); no crash on a low-end phone; fair monetization with odds shown where needed ([[monetization-and-retention]]); honest tile; one original hook; onboarding funnel logged. Roblox's June 2026 change exists because tiles that win clicks without lasting value were displacing better games, and distribution now weighs 28-day return ([[rbx-discovery-algorithm]]), so a weak-loop game wastes its own launch.

**Volume limits that keep it sane [inference].** Cap active games (suggest 3-4 live-updated at once), share one Discord and group across them ([[rbx-community-and-groups]]), and cross-promote winners through in-game links, events and notifications only where allowed (no links in experiences; notification text must not be deceptive, [[rbx-live-ops-and-updates]]).

## Gotchas
- The Dec 2024 quality post defined no numbers; anyone quoting "X% similarity" is guessing.
- Copy-adjacent games can be classified per update, so a clone that is safe today can lose exposure after a patch **[post]**.
- One account owning many games shares moderation risk; a ban lands on the account, not one game **[inference]**.
- Ad spend per game multiplies fast; Plays campaigns judged on cohort D1, not plays ([[rbx-ads-and-sponsorships]]; spending money should be a deliberate decision).
- Ten funnels per experience, not per account; keep step names identical across games to compare them ([[rbx-analytics-and-metrics]]).

## Related
- [[rbx-launch-playbook]] — per-game launch steps, adjusted for volume
- [[rbx-live-ops-and-updates]] — update budget when several games are live
- [[rbx-discovery-algorithm]] — the signals a kill/keep rule should mirror
- [[scoping-and-mvp-triage]] — cutting each game to its loop
- [[finishing-solo-projects]] — shipping habit
- [[gl-game-project-note-layout]] — one folder layout per game's design notes
- [[rbx-reusable-game-kit]] — the shared base place every game starts from
- [[rbx-genre-picking-for-volume]] — which genres to ship in volume
- [[game-metrics-that-matter]] — what retention and session numbers mean for keep or kill

## Sources (checked 2026-12-03)
- https://devforum.roblox.com/t/improving-user-experience-by-reducing-exposure-of-low-quality-content/3299107 (9 Dec 2024)
- https://create.roblox.com/docs/discovery
- https://create.roblox.com/docs/production/analytics
- https://hackernoon.com/finding-success-on-roblox-launching-games-with-zach-letter-of-wonder-works
- https://devforum.roblox.com/t/from-0-to-2000-players-in-4-weeks-fantasy-forest-launch-post-mortem/2044257
- https://devforum.roblox.com/t/question-about-developing-games/3781082 (community, via search)
- https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Rules-of-Conduct (403 on fetch; via search summary only)
- https://www.roblox.com/charts/top-trending (via search summary)
- https://devforum.roblox.com/t/rotrends-%E2%80%93-analyze-trends-keywords-and-game-stats/3471292 (not read)
- https://devforum.roblox.com/t/level-up-designing-for-youtube-engagement-roundtable-ft-kreekcraft-and-wonder-works-studio/1781335
