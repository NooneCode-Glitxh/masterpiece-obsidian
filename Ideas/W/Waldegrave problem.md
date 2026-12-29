---
type: idea
words: 203
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1356179937"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-26
made: build.py
aliases:
  - "Waldegrave problem"
---

# Waldegrave problem

In [[Game theory|game theory]], the **Waldegrave problem** is a problem first described in the second edition of Pierre Raymond de Montmort`s *Essay d'analyse sur les jeux de hazard*, which is the first discussion of a mixed strategy to derive a [[Solution concept|solution]] in game theory. Montmort originally called Waldegrave's Problem the *Problème de la Poulle* or the Problem of the Pool. He provides a [[Minimax|minimax]] mixed strategy solution to a two-person version of the card game le her.

The general description of the problem is as follows: Suppose there are n+1 players with each player putting one unit into the pot or pool. The first two players play each other and the winner plays the third player. The loser of each game puts one unit into the pot. Play continues in like fashion through all the players until one of the players has beaten all the others in succession. The original problem, stated in a letter dated 10 April 1711, from Montmort to Nicholas Bernoulli is for n = 2 and is attributed to *M. de Waldegrave*. The problem, according to Montmort, is to find the expectation of each player and the probability that the pool will be won within a specified number of games.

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
Text from Wikipedia, "Waldegrave problem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1356179937), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
