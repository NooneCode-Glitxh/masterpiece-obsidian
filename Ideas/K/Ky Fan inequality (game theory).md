---
type: idea
words: 156
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1351082568"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-04-25
made: build.py
aliases:
  - "Ky Fan inequality (game theory)"
---

# Ky Fan inequality (game theory)

In [[Game theory|game theory]], the **Ky Fan inequality** or **Ky Fan minimax inequality** is a result used to establish the existence of equilibria in various games, particularly in economics and mathematical analysis. It was introduced in Ky Fan's 1972 paper, "A minimax inequality and its applications", and is closely related to the Brouwer fixed-point theorem, though often more convenient for proving equilibrium results.

The inequality applies to functions defined on compact, convex subsets of vector spaces and provides a condition under which a minimax-type inequality holds. It is frequently used in the analysis of non-cooperative games, variational inequalities, and general equilibrium models.

## Statement

Let be a convex compact subset of a Hilbert space, and let be a function satisfying:

For every , the function is lower semicontinuous.

For every , the function is concave.

Then there exists such that:

This result generalizes the classic [[Minimax theorem|minimax theorem]] and is a key tool in fixed-point and equilibrium analysis.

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

- The study of Pareto equilibria for multiobjective games by fixed point and Ky Fan minimax inequality methods: <https://www.sciencedirect.com/science/article/pii/S0898122198000534>

---
Text from Wikipedia, "Ky Fan inequality (game theory)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1351082568), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
