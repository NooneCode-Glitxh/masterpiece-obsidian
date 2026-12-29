---
type: idea
words: 99
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1350256168"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-04-20
made: build.py
aliases:
  - "Asynchrony (game theory)"
---

# Asynchrony (game theory)

In [[Game theory|game theory]], **asynchrony** refers to a gameplay structure where interactions and decisions do not occur in uniformly timed rounds. Unlike synchronous systems, where agents act in coordination with a shared timing mechanism, asynchronous systems lack a global clock, allowing agents to operate at independent and arbitrary speeds relative to one another. This flexibility introduces unique strategic dynamics and complexities to the study of decision-making in such environments.

For example, in an asynchronous online auction, bidders may place bids at any time before the auction ends, rather than in fixed, simultaneous turns, leading to unpredictable timing strategies and outcomes.

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

---
Text from Wikipedia, "Asynchrony (game theory)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1350256168), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
