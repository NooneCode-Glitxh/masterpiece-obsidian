---
description: 'How to get feedback that helps (and avoid feedback that hurts), how to give critique, and how to playtest and test-listen your own work: Kluger and DeNisi, Hattie and Timperley, per-craft checklists for music, art, code and games. Read when you want opinions on work, are reviewing something, or have no one to ask.'
tags: [learning-and-mastery]
updated: 2026-12-03
---
# Feedback and critique for makers

**When Claude uses this:** The user shares a mix, design, build or code and wants an opinion; is about to post work for feedback; or Claude is giving feedback itself. Also when setting up a playtest. This is the "immediate feedback" condition of [[deliberate-practice-and-expertise]].

## What the research says
- **Feedback can backfire.** Kluger and DeNisi (1996, Psychological Bulletin 119:254-284), meta-analysis of 607 effect sizes (23,663 observations): feedback improved performance on average (d = 0.41) but more than a third of interventions decreased it. Their theory: feedback that pulls attention to the self (grades, praise, judgment of you) hurts; feedback on the task helps.
- **Hattie and Timperley (2007, Review of Educational Research 77(1):81-112):** four levels: task, process, self-regulation, self. Task and process feedback help; praise at the self level ("you're so talented") is rated ineffective. Three questions good feedback answers: Where am I going? How am I going? Where to next? (The commonly quoted effect size of 0.79 was not verified here.)
- Implication: ask for and give feedback about the **work and the next step**, not the person.

## Getting feedback
1. **Ask a specific question.** "Is the vocal too loud on a phone?" "Where did you get lost in the first minute?" "Does the title read at a glance?" beats "thoughts?".
2. **Say what stage it is** (rough or final) and what you will not change.
3. **Pick the right reviewer:** a peer in the craft for technique, a target-audience person for experience, nobody for taste you are still building. Mixed community feedback is noisy; look for **repeated** notes, ignore single ones.
4. **Do not defend while hearing it.** Write notes, thank, decide later. Then sort: fix now / test / ignore, with a reason.
5. **Treat what people say as symptoms.** Players are good at saying where it feels bad, poor at prescribing the fix. Plain-language, blunt notes ("too muddy", "feels slow") are exactly this; see [[plain-words-to-fixes]].
6. **Small closed loop:** one round, one fix, one recheck. Do not rework everything after one comment.

## Without people: self-feedback
- **Fresh senses:** leave work overnight, then review; listen on phone, earbuds and car; view a UI at 50% size and in grayscale ([[mix-translation-and-stereo]]).
- **Reference diff:** put it next to a reference; list three differences ([[taste-and-closing-the-gap]]).
- **Record yourself using it:** screen-record your own first-run flow or a play session and watch it at 1.5x.
- **Rubber duck / explain it:** say what each part is for; the part you stumble on is the weak part.
- **AI as reviewer:** give it a rubric and ask for concrete defects with locations; do not ask "is this good". Treat output as leads, verify against the real thing (verify first).

## Per craft
- **Music:** ask for one thing at a time (low end, vocal clarity, arrangement energy); loudness-match any A/B; get a non-musician's "what's your favorite part" too. Check against reference tracks in the same genre.
- **Art / UI:** show it small and unlabeled; ask "what is the first thing you see / what would you tap". Check against the product's own identity, not generic taste ([[distinctive-design]]).
- **Code:** ask for review of one concern (correctness, API shape, readability); keep PRs small; a reviewer who did not write it finds different bugs.
- **Games / mods:** watch silently while someone plays; do not explain; note where they pause or die; ask what they thought they were supposed to do. Five players find most big problems in small tests (Nielsen's usability heuristic of about 5 users; that figure is contested for complex products, not verified here). See [[game-feel]] and [[game-onboarding-and-accessibility]].

## Giving critique (to others, or as Claude)
- Order: what works (specific), what to change (specific, with a location), why it matters to the goal, one next step. Not a sandwich of vague praise.
- Describe the effect ("the hi-hat covers the vocal consonants") not the person.
- Ask what the creator was going for before judging.
- Priority: biggest problem first, max 3 items per round.

## Gotchas
- Praise feels good and teaches little; it is fine for morale but not data.
- Echo chambers: friends and Discord regulars tend to be kind. Include at least one stranger reaction.
- Over-fitting to loud voices; one angry comment is not a trend.
- Asking for feedback too early on taste-heavy work can kill an idea that needed time.
- Meta-analysis averages hide context; treat the one-third backfire rate as a warning, not a precise rate for creative work.

## Related
- [[deliberate-practice-and-expertise]] — feedback as a required ingredient
- [[taste-and-closing-the-gap]] — self-critique and references
- [[deep-work-and-flow-for-solo-dev]] — scheduling feedback rounds
- [[devlog-and-build-in-public]] — public feedback loop
- [[playtesting-for-indies]] — running playtests and reading silence
- [[song-feedback-and-iteration]] — feedback loop for songs
- [[song-quality-rating-scale]] — scoring a song for feedback

## Sources
- Kluger and DeNisi 1996, https://scholars.huji.ac.il/node/1802 and https://cris.huji.ac.il/en/publications/the-effects-of-feedback-interventions-on-performance-a-historical/ (abstract figures; checked 2026-12-03)
- Hattie and Timperley 2007, https://www.uky.edu/~gmswan3/575/Hattie_Timperly_2007.pdf (levels via secondary summaries; checked 2026-12-03)
- Nielsen's 5-user heuristic: from memory, not rechecked
