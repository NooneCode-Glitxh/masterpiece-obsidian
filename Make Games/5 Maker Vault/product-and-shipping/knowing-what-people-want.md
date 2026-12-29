---
description: 'How to find out what people actually need: Jobs to Be Done, Mom Test interview rules, bad-data types (compliments, fluff, hypotheticals), commitment signals, scratching your own itch, watching vs asking. Read before deciding what to build for other people, writing a pitch, or interpreting "I would totally use that".'
tags: [product-and-shipping]
updated: 2026-12-03
---
# Knowing what people want

People lie politely and predict their own behavior badly. Past behavior and costly commitment are data; opinions and compliments are not.

## How-to
### 1. Start from your own itch when you can
Paul Graham ("How to Get Startup Ideas"): the best ideas come from problems you have yourself; "live in the future" and build what is missing; do not dismiss an idea only because it is tedious ("schlep blindness"). Personal tools (launchers, DAW helpers, mod tooling) fit this: you are user zero, so the first test is whether you use it unprompted. Caveat: one user is a sample of one; check one or two others before generalizing.

### 2. Jobs to Be Done (JTBD)
People "hire" a product to make progress in a situation. Christensen's milkshake study (HBS Working Knowledge): about 40 percent of shakes sold first thing in the morning to commuters who wanted something to make a long boring drive more interesting, keep one hand busy and stay full until mid-morning; the real competitor was a bagel or doughnut, not other shakes.
- Job statement: "When [situation], I want to [motivation], so I can [outcome]." Example: "When a producer opens a DAW to start a beat, they want a vocal chain loaded in one click, so they can record before the idea fades."
- Ask "what else could they hire for this job?" Competition includes doing nothing, a spreadsheet, a Discord pin, or a rival mod.
- Write the job before features; every feature must serve it or go.

### 3. The Mom Test (Rob Fitzpatrick)
Three rules (as in the book, via summaries):
1. Talk about their life, not your idea.
2. Ask about specifics in the past, not hypotheticals about the future.
3. Talk less, listen more.
Bad data to discount: **compliments** ("cool!"), **fluff** (generic claims, "I would definitely..."), **hypotheticals** (would you pay), and feature requests taken at face value (dig for the motivation).
Good questions: How do you handle this today? What have you tried? When did it last happen? How much does it cost you (time/money)? Who else should I talk to?
**Commitment and advancement**: a useful conversation ends with them giving something up: time (a follow-up, a trial), reputation (an intro, a public testimonial), or money (pre-order, deposit). No commitment = a polite no.

### 4. Watch, don't just ask
- Silent playtest: hand over the build, say nothing, watch where they hesitate, mis-click, die or quit. Derek Yu (via secondary source): non-dev feedback is usually the best check on whether the core idea works. Screen-record with consent.
- Look for workarounds (screenshots in Notes, manual config edits): they point to the unmet job.
- For mods and games, usage data beats opinions: retention of a world, session length, where players quit.

### 5. Kano check for features
Ask a pair per feature: "How would you feel if it had X?" and "...if it did not?" (Kano questionnaire). Answers sort features into must-be, one-dimensional, attractive, indifferent, reverse. See [[polish-and-quality-bar]].

## Examples
- Discord bot pitch for a server owner: ask "what did you do the last time a member asked X?" not "would a bot help?"
- Local business site sample: ask what customers asked on the phone this week; that sets the first-screen content ([[websites-by-type]]).
- Mod idea posted in a Discord: "that sounds awesome" = fluff. "Can I have the jar now / I will add it to my pack" = commitment.
- Launcher app: the job is "start the game I want with the right mods in 2 clicks", not "a launcher with 30 settings".

## Gotchas
- Leading with the pitch makes people judge it politely. Ask about their life first.
- Requests come from loud users; silent users decide success. Weigh by how many hit the same job, not how loudly.
- Friends and family (and other devs) say yes. Test with strangers when possible.
- A survey with "would you buy" overstates interest; hypothetical interest is documented as over-optimistic.
- JTBD is a lens, not a procedure; interview a few people (the sources do not give a fixed number; do not claim one).
- Statistics from the web about milkshake sales multipliers are unverified; do not quote them.

## Related
- [[scoping-and-mvp-triage]] — turn the learned job into the first slice
- [[iteration-and-feedback-loops]] — reading feedback after release
- [[polish-and-quality-bar]] — Kano basics vs delighters
- [[pricing-and-value-for-makers]] — willingness to pay evidence
- [[creator-outreach]] — talking to people without pitching
- [[playtesting-for-indies]] — watching players instead of asking

## Sources
- Rob Fitzpatrick, The Mom Test (book; site https://www.momtestbook.com); rules and bad-data terms via reader summaries https://mtlynch.io/book-reports/the-mom-test/ (checked 2026-12-03)
- HBS Working Knowledge, Clay Christensen's milkshake marketing: https://www.library.hbs.edu/working-knowledge/clay-christensens-milkshake-marketing (checked 2026-12-03); book: Competing Against Luck (2016, not read directly)
- Paul Graham, How to Get Startup Ideas: https://paulgraham.com/startupideas.html (checked 2026-12-03)
- Kano model: https://en.wikipedia.org/wiki/Kano_model (checked 2026-12-03)
