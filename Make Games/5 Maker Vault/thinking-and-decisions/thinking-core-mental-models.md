---
description: 'Core mental models with when-to-use and a worked example from maker work: first principles, inversion, second-order effects, opportunity cost, Chesterton''s fence, Hanlon, Occam, map vs territory, circle of competence. Read when stuck on a "should I / why is this happening" question.'
tags: [thinking-and-decisions]
updated: 2026-12-03
---
# Core mental models

Nine lenses. Pick the one that matches the situation, apply it in a few minutes, then act. Not all nine every time.

## How-to / examples

### First principles
- What: break the problem to facts you know are true, rebuild from there instead of copying how it is usually done.
- Reach for it when: the usual answer is too expensive, too slow, or you cannot find a template.
- Example (app): "launcher must feel instant." Do not copy Electron defaults. Facts: a window needs one draw; the slow parts are runtime boot and loading data. Rebuild: show a shell first, load data after. See [[perf-first-desktop]].
- Example (pitch): "need a site for a business" -> fact: the customer wants calls and visits, not pages. Build the first screen for that.

### Inversion
- What: ask "how would I guarantee failure?" then avoid those things. Associated with Jacobi ("invert, always invert") and popularized by Charlie Munger.
- Reach for it when: a goal is vague ("make a good mod") but failure modes are easy to list.
- Example (mod): guarantee a bad release: crash on startup, break other mods, no config, no changelog. Each item becomes a pre-release check. See [[release-checklist]].
- Example (mix): guarantee a muddy vocal: stack lows, no high-pass, boost everything. Do the reverse.

### Second-order effects
- What: ask "and then what?" at least twice. First-order effect is the direct result; second-order is how the system reacts.
- Reach for it when: changing a price, reward, rule, default or incentive.
- Example (game): double coin drops -> first order: players happier. Second order: inflation, shop prices feel cheap, nothing to save for. See [[thinking-systems-and-feedback-loops]].
- Example (freelance): a big discount to win a client -> the next client expects it, and the low price anchors the whole relationship.

### Opportunity cost
- What: the real price of something is the best thing you give up for it.
- Reach for it when: you are about to add a feature, start a project or accept a job. For a solo maker, hours are the scarce resource.
- Example: three evenings on a fancy settings page = three evenings not spent on the loop that decides if anyone plays. Ask "what ships instead?"

### Chesterton's fence
- What: before removing a rule, line of code or fence, find out why it was put there. Comes from G.K. Chesterton's parable of a fence across a road.
- Reach for it when: deleting "weird" code, a workaround, a config flag or an old mixin you did not write.
- Example (mod): an odd null check before a render call looks pointless. `git blame` or search your project notes first; it may be a crash guard for a Sodium case. See [[render-compat-sodium-iris]].
- If you cannot find the reason: remove it in a branch, test the path it guarded, keep a way back.

### Hanlon's razor
- What: do not assume malice where carelessness, confusion or default settings explain it.
- Reach for it when: a client is silent, a bot behaves oddly, a tool "broke" something.
- Example (outreach): no reply to a pitch is most likely a busy owner or a spam folder, not rejection. Follow up once, politely.

### Occam's razor
- What: among explanations that fit the evidence, try the simplest first. It orders what you check, it does not prove anything.
- Example (debug): "audio crackles in the plugin." Check buffer size and a debug build before blaming a compiler bug. Same order as a standard debugging method: stale build, wrong config, then deeper.

### Map vs territory
- What: the model (spec, doc, screenshot, metric, your memory of the code) is not the thing. When they disagree, the territory wins.
- Reach for it when: notes, dashboards or "it worked on my machine" claim something the real system contradicts.
- Example: a project note says the release is deployed; the file on the server says otherwise. Trust the file, fix the note: when files and notes disagree, trust the files.

### Circle of competence
- What: know where your judgment is reliable, and where you are guessing. Decisions inside the circle can be fast; outside it, get evidence or help.
- Example: you can judge a UI by looking and a mix by ear (inside). Netcode correctness, legal terms for client work, tax: outside, so check a source before committing.

## Gotchas
- First principles is slow. Use it when the stakes or the savings justify it; copy a proven pattern for routine work.
- Inversion lists risks but does not rank them. Pair with [[thinking-decision-making-tools]] premortem.
- "And then what?" has no end. Stop at two or three steps, or when effects become too uncertain to act on.
- Opportunity cost can paralyze: every choice costs something. It is a comparison tool, not a reason to never start.
- Chesterton's fence is not "never change old things". It is "know why first". Sometimes the reason is gone and removal is right.
- Hanlon: real bad faith exists (spam, scams). Do not use it to ignore patterns.
- Occam fails when the true cause is complicated; stop applying it once the simple answer is tested and false.

## Related
- [[thinking-decision-making-tools]] — what to do once the lens shows the options
- [[thinking-cognitive-biases-for-builders]] — why you skip these lenses under pressure
- [[thinking-problem-solving-moves]] — procedural versions for solving, not judging

## Sources
- Chesterton's fence and general principle: https://fs.blog/chestertons-fence/ (secondary; checked 2026-12-03). Original book/year not confirmed here: the fence parable is commonly cited to The Thing (1929), unverified in this check.
- Inversion (Jacobi, Munger): general knowledge, attribution not re-verified.
- Hanlon, Occam, map vs territory (Korzybski), circle of competence (Buffett): general knowledge, not re-fetched.
