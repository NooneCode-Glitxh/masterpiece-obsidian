---
type: idea
words: 294
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1321370792"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-10
made: build.py
aliases:
  - "Minimum effort game"
---

# Minimum effort game

In [[Game theory|game theory]], the **minimum effort game** or **weakest link game** is a game in which each person decides how much effort to put in and is rewarded based on the least amount of effort anyone puts in. It is assumed that the reward per unit of effort is greater than the cost per unit effort, otherwise there would be no reason to put in effort.

## Examples

- On an island, each person tries to build barriers to protect an island from flooding. Because even a single failed barriers causes the whole island to flood, the flood protection is determined by the weakest barrier.
- An airport ground crew must complete all their tasks before an airplane can take off. As a result, the time spent is based on the slowest member of the ground crew.

## Nash equilibria

Source:

If there are players, the set of effort levels is , it costs each player dollars to put in one unit of effort, and each player is rewarded dollars for each unit of effort the laziest person puts in, then there are pure-strategy Nash equilibria, one for each , with each player putting in the same amount of effort , because putting more effort costs more money without extra reward, and because putting less effort reduces the reward earned.

There are non pure Nash equilibria, given as follows: each player chooses two effort levels and puts in units of effort with probability and units of effort with probability .

## In practice

The amount of effort players put in depends on the amount of effort they think other players will put in. In addition, some players will put more effort than expected in an attempt to get others to put in more effort.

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

- Efficient Coordination in Weakest-Link Games: <https://excen.gsu.edu/docs/MinimumEffortGame_prelversion.pdf>
- The Optimal Strategy in the Minimum Effort Game, MDPI: <https://mdpi-res.com/d_attachment/games/games-09-00042/article_deploy/games-09-00042.pdf?version=1530270291>
- Leading to efficient coordination: Individual traits, beliefs and choices in the minimum effort game: <https://www.sciencedirect.com/science/article/pii/S0899825622001415>

---
Text from Wikipedia, "Minimum effort game", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1321370792), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
