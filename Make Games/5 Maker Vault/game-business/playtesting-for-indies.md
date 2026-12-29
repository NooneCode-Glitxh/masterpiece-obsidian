---
description: 'How a solo dev gets and uses playtesters: where to find them, Steam Playtest limits and setup, silent observation, survey design, writing findings as observations, and telling real signal from polite noise. Read before putting a build in front of anyone.'
tags: [game-business]
updated: 2026-12-03
---
# Playtesting for indies

Different from feel-tuning (see [[game-feel]]) and from the developer's own notes round: this is outside players, for the question "does a stranger get it and want more". Labels: **(rule)** = Steamworks doc, **(guide)** = published how-to, **(inference)** = mine.

## Recommendations
- Watch strangers play in silence before asking them anything.
- One goal per session, written down first ("do they find the first upgrade in 3 minutes?").
- Fix the smallest thing that removes the problem, then retest with new people.

## How-to / examples
**Where to find testers**
- Friends first for crashes and flow; strangers for "do they get it" (friends are polite). Discord community, itch.io page with a build link, a devlog post, game jam players and subreddit rules permitting ([[devlog-and-build-in-public]], [[discord-community]]).
- Steam Playtest (rule, /doc/features/playtest): a separate Playtest app ID with its own build; no standalone store page, signup button appears on the main game's page once enabled.
  - Limited signup (default): you pick batches, Steam chooses randomly from requesters, you can limit by country. Open signup: players added automatically.
  - Keys capped at 50,000 for a Playtest; Valve reviews larger requests case by case. Friend invites: each player can send 1-3, friends known 30+ days.
  - No built-in feedback or survey tool; use Discord, forum or form. Steam does not email players when it becomes playable, so announce via Steam Events and Announcements.
  - Not an NDA, must be free, does not affect the main game's wishlists, reviews, refunds or playtime.
- Web: a CrazyGames Basic Launch or Poki playtesting tool gives retention numbers and feedback, but only for web games ([[web-game-portals]]).
- Wishlists and community signup lists double as a tester pool; engaged testers also buy more at launch (IndieBI, vendor; see [[pricing-premium-games]]).

**Running a session (guide: Unity Learn "How to playtest"; Games User Research)**
1. Pick the question and the 2-3 moments you want to see (first minute, first death, first purchase).
2. Test a build that is stable enough; a crash teaches you nothing else.
3. Do not explain. If they are stuck, wait, then note where. Record screen + voice if they agree; players react to being watched, so do not read emotion too literally.
4. Ask after: "What was your goal when you...?", "Why did you...?" (open, intent-focused). Avoid yes/no and leading questions.
5. Five or so testers per round is the usual example (Unity's example is "one of five players"; the tutorial gives no required number).
6. Write 5-6 findings as neutral observations ("only one of five used the double jump"), brainstorm causes, pick the likeliest, change one thing, retest.

**Survey design (guide: gamesuserresearch.com)**
- Start from research objectives, not questions. A survey measures opinions and behavior; for the "why", watch or interview.
- Short. Ask overall first ("overall, how was the game"), then specifics. Use balanced scales ("how easy or difficult was this level"), not one-sided ones.
- Ask about past behavior, not future intent: "What was the last game like this you bought?" instead of "Would you buy this?" (future intent correlates poorly).
- Pilot the form on a friend, then clean junk responses (very fast, identical answers). Google Forms is enough.
- Wording tests: will they understand it, can they remember it, can they answer comfortably, does the scale hold their real view.

**Signal versus noise (inference from the above)**
- Behavior beats opinion: where they stalled, quit, restarted, or never found something.
- Same problem from 2-3 unrelated testers is a real problem; one person's taste is a note, not a task (Unity: still record a one-off finding, just do not chase every opinion).
- Praise without a second session is noise: the real tell is someone asking for another run or a link ([[knowing-what-people-want]]).
- Players ask for features; their problem is the signal, their solution usually is not ("too hard" -> add feedback and ramp, not nerf everything).
- Rejecting "would you buy it": instead track whether they wishlist, join the Discord or share a link.

## Gotchas
- Steam Playtest "reset" removes all participants and cannot be reversed; "Not Playable" does not revoke keys already granted (rule).
- Do not charge for access to a Steam Playtest.
- Polite friends over-rate; strangers under-explain; combine.
- A playtest build with debug UI on teaches the wrong first impression.
- Leaks: signups are not under an NDA (rule), so do not show unannounced mechanics you cannot lose.

## Related
- [[game-metrics-that-matter]] — the numbers side.
- [[game-onboarding-and-accessibility]] — what first-run failures to look for.
- [[iteration-and-feedback-loops]] — turning findings into the next build.
- [[community-to-customers]] — keeping testers as the first fans.
- [[game-feel]] — what to tune yourself before outside testers.
- [[math-statistics-for-small-data]] — what five testers can and cannot prove
- [[feedback-and-critique-for-makers]] — how to take and give critique
- [[knowing-what-people-want]] — Mom Test rules for tester questions

## Sources (checked 2026-12-03)
- https://partner.steamgames.com/doc/features/playtest
- https://learn.unity.com/tutorial/how-to-playtest
- https://gamesuserresearch.com/how-to-write-a-playtest-survey/
- https://unity.com/blog/how-to-price-your-game (vendor, demo/playtest as demand signal)
