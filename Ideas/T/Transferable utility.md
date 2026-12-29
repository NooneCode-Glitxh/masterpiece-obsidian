---
type: idea
words: 120
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1005607487"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2021-02-08
made: build.py
aliases:
  - "Transferable utility"
---

# Transferable utility

**Transferable utility** is a concept in [[Cooperative game theory|cooperative game theory]] and in economics. Utility is *transferable* if one player can losslessly transfer part of its utility to another player. Such transfers are possible if the players have a common currency that is valued equally by all. Note that being able to transfer cash payoffs does not imply that utility is transferable: wealthy and poor players may derive a different utility from the same amount of money.

Transferable utility is assumed in many cooperative games, where the payoffs are not given for individual players, but only for coalitions. In this case the assumption implies that irrespective of the division of the coalitional payoff, members of the coalition enjoy the same total utility.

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
Text from Wikipedia, "Transferable utility", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1005607487), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
