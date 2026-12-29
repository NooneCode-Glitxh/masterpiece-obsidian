---
description: 'What learning research actually supports for remembering things (practice testing, spacing, interleaving, desirable difficulties), what it says is weak (rereading, highlighting, learning styles), with numbers and a setup for learning APIs, shortcuts, theory and ear training. Read when you want to memorize or retain anything or choosing a study method.'
tags: [learning-and-mastery]
updated: 2026-12-03
---
# Memory and retention: what works

**When Claude uses this:** The user is learning something with lots of facts or skills to keep (a framework API, FL shortcuts, music theory, Godot nodes, a language, certification exams), or asks "what's the best way to study". Also when you are about to recommend a study method: pick from here, not from memory of pop-science.

## Ranked by evidence (Dunlosky et al. 2013, 10 techniques)
- **High utility:** practice testing (quiz yourself, recall without looking) and distributed practice (spread over time).
- **Moderate:** interleaved practice, elaborative interrogation (ask yourself "why is this true?"), self-explanation. Held back because evidence was limited, not because they failed.
- **Low:** rereading, highlighting/underlining, summarization, keyword mnemonic, imagery for text. Dunlosky's own advice: replace rereading with practice testing.
- Caveat: this is a review of mostly lab and classroom studies on verbal material; transfer to motor or creative skills is plausible but less tested.

## The mechanisms in plain terms (Bjork lab)
- **Desirable difficulties:** conditions that feel harder and slow performance now but improve long-term retention: spacing, testing, interleaving, generating the answer first. Performance during training is not a reliable sign of learning.
- **Storage vs retrieval strength:** something can be well learned but currently hard to pull up; relearning is fast and most useful then. Re-reading things you can already recall easily adds little.
- **Learners misjudge this:** they rate massed cramming and blocked practice as better even after being shown spacing won. Feeling fluent is not proof you learned. Claude should say this when someone says "it felt easy so I know it".

## Numbers worth knowing
- **Spacing:** Cepeda 2006 meta-analysis: the best gap grows with how long you need to remember. Cepeda 2008 put the optimum around 20% of the test delay as an approximation, not a fixed rule. Practical use: exam in a week, review about 1-2 days later; need it for months, review weeks apart. (The "317 experiments" count for the 2006 paper was not verified.)
- **Interleaving:** Rohrer lab classroom studies on math: 72% vs 38% (interleaved vs blocked, 7th graders, d about 1.05) and a larger trial 61% vs 38%. The figure "63% vs 20%" circulates for the 2007 study but was only seen in a secondary infographic; unverified. Blocked practice looked better during practice and lost on the delayed test.
- **Testing effect:** Karpicke and Roediger 2008 (Science): repeated retrieval beat repeated study on a one-week test with Swahili word pairs. Their exact percentages were not verified here. Later Soderstrom and Bjork work suggests restudying is not worthless once spacing is controlled; the effect is real but not the whole story.
- **Combining:** Bjork lab notes interleaving plus spacing is not simply additive. Do not promise a stack.

## How to use it for common crafts
- **Shortcuts / DAW / editor commands:** one flashcard per action ("duplicate pattern?"), recall before checking, a few minutes a day for two weeks; drop each card once instant. Do it in the app, not on paper, when possible.
- **APIs and engines (Fabric, Godot, Luau):** after reading docs, close them and write the call from memory; check; note misses. Keep a tiny "things I keep forgetting" list rather than copying docs. See [[godot4-patterns]], [[fabric-1-21-1-essentials]].
- **Music theory / ear training:** short daily interval or chord drills mixed together (interleaved) rather than a block of only thirds. Then use them: transcribe a bar of a track weekly.
- **Design vocabulary:** interleave: look at five unlabeled UIs and name their style from [[style-catalog]] before checking.
- **Cards tool:** Anki is the common choice (free on desktop). Write cards in your own words, one fact per card, include the why. Do not make 500 cards from a tutorial; make them from things you got wrong.
- **Spacing without cards:** schedule a 10-minute recall at day 1, day 3, day 7, day 21 in a note. Cheap and enough for most things.

## Gotchas
- **Learning styles (visual/auditory/kinesthetic) is not supported.** Pashler et al. 2008 found no adequate evidence base for matching teaching to style; the test needs an interaction (style A learns better with method A) and almost none showed it. They note not every version was tested, so say "no good evidence", not "disproven". Use the method that fits the content (look at diagrams for shapes, listen for sound).
- Retrieval needs some success; with brand-new material, study first, then test.
- Cramming works for tomorrow and fails for next month. Choose based on need.
- Desirable difficulty is not any difficulty: a task far beyond skill just causes failure (see [[deliberate-practice-and-expertise]]).
- Do not recommend highlighting or "just reread it".

## Related
- [[deliberate-practice-and-expertise]] — what to practice; this note is how to keep it
- [[learning-a-new-tool-fast]] — first-hour plan; apply retrieval right after
- [[free-learning-paths]] — material to pull recall questions from
- [[godot4-patterns]] — a body of API knowledge to drill by recall

## Sources
- Dunlosky, Rawson, Marsh, Nathan, Willingham 2013, Psychological Science in the Public Interest 14(1):4-58, ratings via https://www.psychologicalscience.org/news/releases/which-study-strategies-make-the-grade.html and https://www.kent.edu/kent/news/success/all-study-strategies-not-created-equal-according-kent-state-researchers (checked 2026-12-03)
- Bjork lab: https://bjorklab.psych.ucla.edu/research/ (checked 2026-12-03)
- Cepeda et al. 2006 https://pubmed.ncbi.nlm.nih.gov/16719566/ ; Cepeda 2008 (via search summaries) (checked 2026-12-03)
- Rohrer et al. interleaving, via https://link.springer.com/article/10.3758/s13423-014-0588-3 and https://ies.ed.gov/use-work/awards/efficacy-study-interleaved-mathematics-practice (checked 2026-12-03)
- Karpicke and Roediger 2008, Science 319:966, design via https://www.purdue.edu/uns/x/2008a/080214KarpickeTest.html
- Pashler, McDaniel, Rohrer, Bjork 2008, PSPI 9(3):105-119, https://pubmed.ncbi.nlm.nih.gov/26162104/ (checked 2026-12-03)
