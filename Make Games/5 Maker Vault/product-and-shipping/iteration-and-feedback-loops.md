---
description: 'Build-measure-learn loops for a solo maker: small batches, playtest/test cadence, how to read feedback (signal vs noise, count themes, find the problem under the fix), release notes, closing the loop with testers. Read when planning a test round, reacting to feedback, or deciding what to change next.'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Iteration and feedback loops

Loop speed beats plan quality. The goal is the shortest path from "I changed something" to "I know whether it was better".

## How-to
1. **Build-measure-learn** (Eric Ries, Lean Startup): each loop has a question ("do testers find the exit in 30 s?"), a build that answers it, a measure, and a decision (keep / change / drop). Write the question before building.
2. **Small batches.** Ship one change or a handful per round so you can tell which one helped. Shape Up works in small batches of 1-2 weeks inside six-week cycles with a two-week cool-down (Basecamp's numbers; not a law). A "round" can be one build to a few testers, then one evidence-backed fix list.
3. **Cadence (rule of thumb, adjust):** a playable/usable build to someone fresh every 1-2 weeks of active work; a quick self-test every session (launch, do the main path, quit, relaunch to check state restores).
4. **Test with the right people.** New eyes each round: someone who has not seen it finds the confusion you cannot see. Test the core in the first week, not at the end. See [[knowing-what-people-want]] for how to watch and ask.
5. **Instrument cheaply.** Log one line per key event (start, quit, error) to a local file; count how many testers finish the main path; time to first success. Keep telemetry off by default or clearly opt-in for anything with users' data ([[crash-reports-and-local-logs]]).
6. **Read feedback in layers:**
   - Record raw, word for word (do not paraphrase while recording).
   - Tag each note: bug / confusion / want / taste.
   - Count: the same thing from 3 of 5 testers is signal; one person's preference is a note.
   - Find the problem under the fix: "add a minimap" often means "I got lost"; fix the cause (landmarks, a clear path) not the stated solution.
   - Sort by (how many hit it) x (how badly it hurts the first minute).
7. **Release notes and changelogs.** Say what changed for the user in plain words, newest first, with date and version; credit testers by name or handle with their permission. Notes show momentum and let testers see their feedback landed. See [[mod-and-game-pages]], [[devlog-and-build-in-public]].
8. **Close the loop**: tell reporters what changed and ask them to re-check that one thing. People who are heard test again.
9. **Decide, then note.** After each round write 3 lines in MEMORY.md: question, what we learned, decision.

## Examples
- Godot prototype: round 1 = 3 friends, no instructions, watch for first-minute confusion; round 2 = same build with the top two fixes; compare time to first goal.
- Mod: release 0.1 on one modpack server; log crash reports; fix top crash; 0.1.1 with notes. See [[crash-reports-and-local-logs]].
- Plugin: A/B bounce with the old chain, ask "which is A?" blind, one person at a time. Count, do not average opinions.
- Site: send a preview link, ask the owner "what would a customer call about?", change only that.

## Gotchas
- Fixing every note makes a camel. Triage by theme, not by order received ([[scoping-and-mvp-triage]]).
- Testers who know you say it's great. Silence and long pauses are data; so is quitting early.
- Do not argue with a tester. Their confusion is a fact about the UI even if their reason is wrong.
- Metrics without a question measure whatever is easy. Pick the one number that answers the loop's question.
- More frequent loops than you can act on pile up unread feedback. Match cadence to your capacity ([[solo-multi-project-management]]).
- Shape Up-style "cycles" are a team method; adopt the fixed-time idea, not the ceremony.

## Related
- [[knowing-what-people-want]] — how to run the conversations and tests
- [[scoping-and-mvp-triage]] — deciding what a round contains
- [[game-feel]] — what to look for in game playtests
- [[game-onboarding-and-accessibility]] — first-minute checks
- [[release-checklist]] — what a shipping round needs

## Sources
- Basecamp, Shape Up (small/big batch, cool-down, six weeks): https://basecamp.com/shapeup (checked 2026-12-03)
- Eric Ries, The Lean Startup (2011), build-measure-learn; not fetched, widely documented (MVP article: https://en.wikipedia.org/wiki/Minimum_viable_product, checked 2026-12-03)
- Derek Yu on non-dev feedback (secondary): https://www.pcgamer.com/derek-yu-on-the-state-of-indie-and-his-new-book-about-spelunky (via search 2026-12-03)
- Cadence numbers other than Shape Up's are rules of thumb, not sourced.
