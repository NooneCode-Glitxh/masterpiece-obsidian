---
type: idea
words: 220
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1297519748"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-06-26
made: build.py
aliases:
  - "Parthasarathy's theorem"
---

# Parthasarathy's theorem

In mathematics – and in particular the study of games on the unit square – **Parthasarathy's theorem** is a generalization of [[Minimax theorem|Von Neumann's minimax theorem]]. It states that a particular class of games has a mixed value, provided that at least one of the players has a strategy that is restricted to absolutely continuous distributions with respect to the Lebesgue measure (in other words, one of the players is forbidden to use a pure strategy).

The theorem is attributed to Thiruvenkatachari Parthasarathy.

## Theorem

Let and stand for the unit interval ; denote the set of probability distributions on (with defined similarly); and denote the set of absolutely continuous distributions on (with defined similarly).

Suppose that is bounded on the unit square and that is continuous except possibly on a number of curves of the form (with ) where the are continuous functions. For , define

Then

This is equivalent to the statement that the game induced by has a value. Note that one player (WLOG ) is forbidden from using a pure strategy.

Parthasarathy goes on to exhibit a game in which

which thus has no value. There is no contradiction because in this case neither player is restricted to absolutely continuous distributions (and the demonstration that the game has no value requires both players to use pure strategies).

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
Text from Wikipedia, "Parthasarathy's theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1297519748), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
