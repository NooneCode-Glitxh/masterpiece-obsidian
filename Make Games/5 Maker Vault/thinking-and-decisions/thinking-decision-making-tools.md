---
description: 'Decision tools with when-to-use and examples: one-way vs two-way doors, premortem, expected value, regret minimization, satisficing vs maximizing, decision journal. Read before committing to a stack, price, release or direction.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Decision-making tools

First sort the decision, then pick a tool. Most decisions are cheap and reversible and should take minutes.

## How-to / examples

### One-way vs two-way doors
- What: Bezos's 2015 shareholder letter splits decisions into Type 1 (consequential, nearly irreversible; decide slowly and carefully) and Type 2 (reversible; decide fast, reopen the door if wrong). His warning: large orgs apply the heavy Type 1 process to everything. A footnote says the reverse mistake is rarer because firms that make it tend to fail early.
- First question every time: "can I undo this cheaply?"
- Two-way (decide in minutes): UI color, folder layout, which library for a prototype, a first price for a trial client, a game's starting coin count.
- One-way (slow down): publishing a save-file format others will rely on, a public API or mod ID, deleting data, a live deploy over the user's save, a contract with a client, firing off an email to someone you cannot take back, a mod loader/version you will support for years.
- Make a one-way door two-way when possible: version the save format, back up before deploy, ship a trial first. See [[safe-persistence]], [[desktop-auto-updates]].

### Premortem
- What: Gary Klein's method (HBR, 2007). The team imagines the project has failed, then writes the reasons why. It makes doubts safe to say during planning, before work is sunk.
- The commonly quoted "30% more reasons" comes from a 1989 study (Mitchell, Russo, Pennington) and measured how many reasons people generated, not their quality; the premortem literature itself is thin. Treat it as a cheap habit, not a proven fix.
- Solo version (5 minutes): "It is launch day plus one week and it flopped. List 5 reasons." Rank them, fix the top two now.
- Example (mod): reasons it flopped: crashes with Sodium, no screenshot on the page, a bad first minute, config reset on update. Two are checks you can run today.
- Example (small-business site): reasons a prospect said no: the first screen did not show the phone number, art looked generic, price felt random.

### Expected value (EV)
- What: probability times payoff, summed. Use it to compare uncertain bets; it forces you to write a number for "how likely".
- Example (outreach): 40 emails, you guess a 5% reply rate and 1 in 5 replies convert at $150 = 40 x 0.05 x 0.2 x 150 = $60. Those inputs are guesses; use real counts from your own sends as soon as you have them.
- Use it when: choosing between a safe small job and a risky larger one.
- Check the downside first: if the loss is not survivable (lost save, burned client), EV is irrelevant. Avoid ruin before optimizing average.

### Regret minimization
- What: Bezos's framing for rare big choices: project to age 80 and ask which choice you would regret not making. This is his own story about leaving his job to start Amazon (he has told it in interviews; not fetched here).
- Use it when: a big life-direction choice (a career change, a launch you are scared of) has no clean numbers.
- Do not use it for small repeatable choices.

### Satisficing vs maximizing
- What: Herbert Simon's term. Satisficing = take the first option that clears a bar set in advance. Maximizing = search for the best. Maximizing costs time and often leaves you less happy; use it only where the gap between good and best is large.
- Example: choosing a font pairing, a hosting plan or a default compressor: set the bar ("readable, free license, loads fast"), take the first that passes. Maximize on things that compound: the core game loop, the first screen of a pitch, the vocal.
- Write the bar before searching.

### Decision journal
- What: write the decision, the options, why, what you expected, and a date to check. Review later to separate bad decisions from bad luck.
- Cost: 3 lines. Where: a project notes file such as MEMORY.md or DECISIONS.md. Entry shape: `date | decision | alternatives | expected result | check on <date>`.
- Example: `2026-12-03 | Fabric only, no NeoForge | multiloader costs ~2x testing | ship faster, lose some users | check after 100 downloads`.

## Gotchas
- Calling everything one-way: slowness and over-deliberation. Calling one-way things two-way: lost data, burned reputation.
- Premortem done after you are emotionally invested will be ignored. Do it before the build.
- EV with invented probabilities looks precise and is not. Show the inputs; change one at a time to see what matters (sensitivity).
- Regret minimization favors action; it will not tell you if the action is safe.
- Satisficing is not laziness: the bar must be real. A bar of "anything" is not a bar.
- A journal only works if you re-open it on the check date.

## Related
- [[thinking-core-mental-models]] — opportunity cost and second-order effects feed the options
- [[thinking-cognitive-biases-for-builders]] — sunk cost and planning fallacy distort these tools
- [[thinking-systems-and-feedback-loops]] — when options interact over time
- [[safe-persistence]] — making irreversible state reversible
- [[desktop-stack-picker]] — a real two-way vs one-way door choice
- [[math-probability-and-expected-value]] — the math behind the EV tool

## Sources
- Bezos 2015 letter to shareholders (Type 1 / Type 2): https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm (checked 2026-12-03)
- Klein, "Performing a Project Premortem", HBR Sept 2007: https://hbr.org/2007/09/performing-a-project-premortem (page showed only summary; 30% figure and caveat via search results, checked 2026-12-03)
- Mitchell, Russo, Pennington (1989), "Back to the future", J. Behavioral Decision Making 2:25-38 (cited via search, not read)
- Simon satisficing, regret minimization framing: general knowledge, not re-fetched.
