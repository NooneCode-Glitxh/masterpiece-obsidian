---
type: idea
words: 196
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1352526803"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-04
made: build.py
aliases:
  - "Hierarchy of beliefs"
---

# Hierarchy of beliefs

The **hierarchy of beliefs** is a mathematical construct in [[Game theory|game theory]] used to model incomplete information situations, where players are uncertain about other players' private information. Each player is modeled as having a privately known "type" that determines their preferences and beliefs, which in turn guide their strategic decisions. This approach builds upon John Harsanyi’s foundational work on games with incomplete information.

In this framework, a player's first-order beliefs are probability distributions over other players’ types. Second-order beliefs are beliefs about others’ first-order beliefs, and this recursive structure continues indefinitely, forming a hierarchy of beliefs.

Jean-François Mertens and Shmuel Zamir’s key contribution in 1985 was the construction of a **universal type space**—a mathematical structure encompassing all possible hierarchies of beliefs consistent with the model. This universal space enables a rigorous treatment of beliefs at all levels and provides a foundation for practical approximations using finite type spaces.

The concept has become central in Bayesian game theory, with applications in economics, computer science, AI, and philosophy. It is particularly useful in analyzing strategic interactions under asymmetric information and uncertainty, and in exploring notions like common knowledge, as formalized by Robert Aumann, and induction puzzles involving recursive reasoning.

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

- Formulation of Bayesian analysis for games with incomplete information: <https://link.springer.com/article/10.1007/BF01770224>
- The bounds of reason: game theory and the unification of the behavioral sciences, Princeton University Press: <https://books.google.com/books?id=an9MXLCYgw8C&pg=PA158>

---
Text from Wikipedia, "Hierarchy of beliefs", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1352526803), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
