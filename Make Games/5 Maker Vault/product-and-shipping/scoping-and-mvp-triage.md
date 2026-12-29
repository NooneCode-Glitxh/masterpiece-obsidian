---
description: 'Deciding what to build first and what to cut: MVP vs lovable minimum, riskiest-assumption-first, Gall''s law, MoSCoW and RICE triage, saying no. Read when a new idea or a feature list arrives, before specing a project, or when scope is growing.'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Scoping and MVP triage

Goal: the smallest thing that tests the riskiest assumption and is still good enough to be judged fairly. "Good enough" should include a quality bar: fast, stable, no jank.

## How-to
1. **State the bet in one sentence.** "People will use X because Y." Write what would prove it wrong. Games: "the core loop is fun for 10 minutes." Plugins: "this sounds better/faster than what I use." Mod: "this fits in survival without breaking progression." Site: "a visitor finds the phone number in 5 seconds."
2. **Riskiest assumption first.** List what must be true for the project to be worth finishing; sort by (how unsure) x (how fatal). Build the experiment for the top one. Technical unknowns count (will JUCE host in FL do this? will the netcode hold with 4 players?). The repo skill `prototype-slice-plan` is built for this.
3. **MVP means minimum to learn, not minimum to be sloppy.** Term coined by Frank Robinson (2001), popularized by Steve Blank and Eric Ries: just enough features to get validated learning from early users. Critics note a too-rough MVP can lose to products launching at a higher standard. For tools you use yourself, the first user is you: build the thing that makes you say "I use this daily."
4. **Lovable beats viable when polish is the product.** "Minimum lovable" / "simple, lovable, complete" are common alternates (the Wikipedia MVP article lists SLC and MAP; MLP not in that source). Use when the competition is crowded and the experience is the differentiator (launchers, UI tools, game feel). See [[polish-and-quality-bar]].
5. **Gall's law applied.** "A complex system that works is invariably found to have evolved from a simple system that works" (John Gall, Systemantics). So: get the simple version working end to end, then grow. Do not design the 12-module architecture first (see priority stack: simplicity before maintainability before breadth).
6. **Triage the feature list.**
   - MoSCoW: Must / Should / Could / Won't (this time). Musts = the done list; if most of the list is Must, no triage happened. The "Won't" column is the point: write it down so it stops coming back.
   - RICE (Intercom, Sean McBride, 2018): score = (Reach x Impact x Confidence) / Effort. Impact scale 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal; confidence below 50% is basically a guess. For a solo project, Reach = how many of my real users/use-cases, Effort = person-days.
   - Quick version for a chat: "what does it unlock, what does it cost, how sure am I." Use RICE only when 6+ candidates compete.
7. **Saying no.** Derek Sivers' "hell yeah or no": if it is less than a clear yes, say no. Applies to feature requests, side quests and new projects. Park it in a Later list, never in the active backlog.
8. **Fake what you can.** Hardcode, mock, hand-place, Wizard-of-Oz. Real where the bet lives (feel, latency, sound), fake elsewhere.

## Examples
- New plugin idea: bet = "this one-knob vocal chain is faster than my current chain." Slice = one knob, runs in FL, A/B against the current chain. UI skin, presets and installer wait.
- Roblox game: bet = "the 60-second loop is replayable." Build one map, one reward, one leaderboard line. Shop, pets, gamepasses wait ([[monetization-and-retention]]).
- Mod feature list of 20: MoSCoW it; Musts become the first release; "Won't" stays in the page's roadmap line only if you mean it.
- Client or pitch site: scope = what the customer's visitors need first.

## Gotchas
- MVP is not "bad first version nobody should see"; testers who hit bugs judge the idea, not the build.
- Scores (RICE, etc.) give a false sense of precision. Confidence and effort numbers are guesses; use them to argue, not to decide.
- Riskiest assumption is often boring (installer, save format, audio dropouts), not the fun feature.
- Adding a "small" feature costs tests, docs, UI, support, and future refactors, so count the full cost.
- Scope cut by hiding unfinished stubs in the UI is worse than not having the feature.

## Related
- [[finishing-solo-projects]] — done list and time boxes that scoping feeds
- [[knowing-what-people-want]] — how to pick the bet
- [[iteration-and-feedback-loops]] — how to read what the slice teaches

## Sources
- MVP history and criticisms: https://en.wikipedia.org/wiki/Minimum_viable_product (checked 2026-12-03)
- Gall, Systemantics (1975/1978; statement as quoted on Wikipedia, which cites the 1978 Pocket Books edition): https://en.wikipedia.org/wiki/Systemantics (checked 2026-12-03)
- Intercom RICE (secondary summaries; original post truncated in my fetch, verify scale against it): https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/
- Derek Sivers, Hell Yeah or No: https://sive.rs/hy1 (description checked via search 2026-12-03)
- Shape Up, scope hammering/appetite: https://basecamp.com/shapeup
