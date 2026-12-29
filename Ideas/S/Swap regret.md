---
type: idea
words: 88
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1305880026"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-08-14
made: build.py
aliases:
  - "Swap regret"
---

# Swap regret

**Swap regret** is a concept from online learning and [[Game theory|game theory]]. It is a generalization of regret in a repeated, *n*-decision game.

## Definition

In each round , the learner chooses decision with probability and the utility for decision is . A learner's *swap-regret* is defined to be the following:

Intuitively, it is how much a player could improve by switching each occurrence of decision *i* to the best decision *j* possible in hindsight. The swap regret is always nonnegative. Swap regret is useful for computing correlated equilibria.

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
Text from Wikipedia, "Swap regret", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1305880026), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
