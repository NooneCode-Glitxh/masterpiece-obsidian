---
type: idea
words: 67
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1358004948"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-06
made: build.py
aliases:
  - "Open-loop model"
---

# Open-loop model

In [[Game theory|game theory]], an **open-loop model** is the one where players cannot observe the play of their opponents, as opposed to a closed-loop model, where all past play is common knowledge. The solution to an open-loop model is called **open-loop equilibrium**.

Open loop models are more tractable, which is why they are sometimes preferred to closed-loop models even when the latter is a better description of reality.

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

## Where the facts come from

- Open-Loop and Closed-Loop Equilibria of Dynamic Games with Many Players: <https://scholar.harvard.edu/fudenberg/publications/open-loop-and-closed-loop-equilibria-dynamic-games-many-players>

---
Text from Wikipedia, "Open-loop model", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1358004948), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
