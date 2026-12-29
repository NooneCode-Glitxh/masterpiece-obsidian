---
description: 'Cognitive biases that hit solo builders (planning fallacy, sunk cost, IKEA effect, curse of knowledge, survivorship bias, confirmation bias, anchoring, scope creep from novelty) with a countermeasure each, in game, mod, app, pitch and mix examples. Read when estimating, deciding to keep or cut work, or judging your own output.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Cognitive biases that bite builders

You cannot turn biases off. You can add a step that does not depend on feeling right. Each entry: what, how it shows up, the countermeasure.

## How-to / examples

### Planning fallacy
- What: estimates are too optimistic even when you know past projects ran over. Named by Kahneman and Tversky (1979). In a 1994 study (Buehler, Griffin, Ross) 37 students predicted their thesis would take 33.9 days on average; it took 55.5, and about 30% finished within their prediction. Even their "worst case" guess averaged 48.6 days.
- Shows up: "the port is a weekend", "the site is two hours".
- Countermeasure: reference class forecasting. Look up how long similar past jobs actually took (your project notes, git log) and use that, not the plan. Split the job into small tasks and estimate each. Add buffer; quote clients the longer number. See [[thinking-laws-of-work]] (Hofstadter).

### Sunk cost fallacy
- What: continuing because of what is already spent, instead of what remains to gain or cost.
- Shows up: keeping a half-built feature or a dead mod idea because "I already did 20 hours"; staying with a client who costs more than they pay.
- Countermeasure: ask "if I were starting today with nothing built, would I choose this?" Only future cost and benefit count. Salvage reusable parts, then stop. Write the stop decision in the journal ([[thinking-decision-making-tools]]).

### IKEA effect
- What: people overvalue things they built themselves (Norton, Mochon and Ariely, 2012 study; not re-read here).
- Shows up: you love your menu layout; players find it confusing. You think the pitch art is great because you tuned it for hours.
- Countermeasure: show it cold to someone who did not build it, or look at it after a night's sleep, on a phone, at a glance. Judge the screenshot, not the effort. The goal is to judge by seeing, hearing and running the thing.

### Curse of knowledge
- What: once you know something you cannot easily imagine not knowing it.
- Shows up: a tutorial that skips the step that "obviously" comes first; a mod page full of internal names; a client email using jargon; a README that assumes the build tools are installed.
- Countermeasure: have a fresh person (or a fresh Claude context with only the page) try the first-run path and note where it stalls. Write for someone who has never seen it. Plain words first. See [[game-onboarding-and-accessibility]].

### Survivorship bias
- What: you see only the winners and draw lessons from them, missing the many that failed with the same traits. Classic story: Abraham Wald's WWII advice to armor the places returning bombers had no hits, because planes hit there did not come back (account from general knowledge, not re-verified).
- Shows up: studying viral mods or indie hits and copying their traits; "every successful freelancer cold-emails".
- Countermeasure: ask "what do the failures with these same traits look like?" Look at your own full list (all emails sent, not just replies) for base rates.

### Confirmation bias
- What: you search for, notice and remember evidence that fits what you already believe.
- Shows up: debugging a theory ("it must be the shader") while ignoring a log that says otherwise; reading three nice comments and ignoring the fourth.
- Countermeasure: before testing, write what result would prove you wrong. Test that first. Debugging method: reproduce, real evidence, prove the cause before fixing.

### Anchoring
- What: the first number you see pulls everything after toward it.
- Shows up: first quote you give or see; a competitor's price; the first estimate in a team chat.
- Countermeasure: build your number from costs and value before looking at theirs; name your price first when you have a defensible one.

### Shiny-object / novelty bias (informal)
- What: new tools and ideas look better than the project you are in, because they have no problems yet. This is a common label rather than a formal study result; treat it as practice-based.
- Countermeasure: park the idea in a list with a date. If it still matters after the current milestone, schedule it. Opportunity cost check ([[thinking-core-mental-models]]).

### Overconfidence and hindsight bias (briefly)
- Hindsight: after it breaks, the cause "was obvious". Log what you actually knew at the time so postmortems blame the process, not the person.

## Gotchas
- Knowing the bias name does not protect you. Only a changed procedure does (a log, a cold test, a reference class).
- Over-correcting: treating all optimism as a bias kills starting anything. Optimism is useful; just do not use it for the schedule.
- Sunk cost vs commitment: finishing a thing for a promise you made is a different reason; say it honestly.
- Counter-examples exist for all of these; they describe tendencies, many effects in psychology replicate unevenly.

## Related
- [[thinking-laws-of-work]] — Hofstadter, Goodhart as system-level versions
- [[thinking-decision-making-tools]] — premortem and journal as countermeasures
- [[thinking-core-mental-models]] — inversion and map vs territory
- [[game-feel]] — judging by playing it, not by reading the plan
- [[finishing-solo-projects]] — where planning fallacy and sunk cost bite

## Sources
- Planning fallacy and Buehler et al. numbers: https://en.wikipedia.org/wiki/Planning_fallacy (checked 2026-12-03)
- Kahneman, Thinking, Fast and Slow (2011): background for bias vocabulary, not re-read.
- IKEA effect (Norton, Mochon, Ariely, J. Consumer Psychology 2012), sunk cost, curse of knowledge (Camerer, Loewenstein, Weber 1989), anchoring (Tversky and Kahneman 1974), Wald story: general knowledge, not re-fetched.
