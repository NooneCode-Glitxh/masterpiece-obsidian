---
type: idea
words: 188
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1377409987"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-29
made: build.py
aliases:
  - "Harsanyi's utilitarian theorem"
---

# Harsanyi's utilitarian theorem

In decision theory, the **Harsanyi's utilitarian theorem** proves mathematically that a rational social welfare function that satisfies the expected utility axioms and respects the Pareto indifference principle must be a weighted sum of individuals' utility functions.

## Theorem

### Assumptions

1. The society (or group) is [[Rational agent|rational]] and maximizes expected social welfare.
1. Each individual in the group is rational and maximizes his individual's expected utility.
1. If every individual in the group is indifferent between two probability distributions, then the group as a whole is indifferent as well.

### Statement

John Harsanyi, through this theorem, proves that a social welfare function that satisfies these three assumptions, would be the weighted sum of expected individual utility functions.

Mathematically, the social welfare function can be represented as a linear combination of individual utilities:

where:

- is the von Neumann–Morgenstern (vNM) utility function of individual .
- is the weight assigned to individual , reflecting the individual's contribution to social welfare.
- is a normalization constant, that does not affect the ordering of social preferences.

## See also

- Utilitarian rule
- [[Von Neumann–Morgenstern utility theorem]]
- Utility maximization problem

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

- Harsanyis simple "proof" of utilitarianism, Effective Altruism Forum: <https://forum.effectivealtruism.org/posts/v89xwH3ouymNmc8hi/harsanyi-s-simple-proof-of-utilitarianism>

---
Text from Wikipedia, "Harsanyi's utilitarian theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1377409987), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
