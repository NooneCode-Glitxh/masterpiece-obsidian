---
type: idea
words: 278
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1352458041"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-04
made: build.py
aliases:
  - "Helly metric"
---

# Helly metric

In [[Game theory|game theory]], the **Helly metric** is used to assess the distance between two strategies. It is named for Eduard Helly.

## Definition

Consider a game , between player I and II. Here, and are the sets of pure strategies for players I and II respectively. The payoff function is denoted by . In other words, if player I plays and player II plays , then player I pays to player II.

The **Helly metric** is defined as

The metric so defined is symmetric, reflexive, and satisfies the triangle inequality.

## Properties

The Helly metric measures distances between strategies, not in terms of the differences between the strategies themselves, but in terms of the consequences of the strategies. Two strategies are distant if their payoffs are different. Note that does not imply but it does imply that the *consequences* of and are identical; and indeed this induces an equivalence relation.

If one stipulates that implies , then the topology so induced is called the natural topology.

The metric on the space of player II's strategies is analogous:

Note that thus defines *two* Helly metrics: one for each player's strategy space.

## Conditional compactness

Recall the definition of -net: A set is an -net in the space with metric if for any there exists with .

A metric space is conditionally compact (or precompact), if for any there exists a *finite* -net in . Any game that is conditionally compact in the Helly metric has an -optimal strategy for any . Moreover, if the space of strategies for one player is conditionally compact, then the space of strategies for the other player is conditionally compact (in their Helly metric).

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
Text from Wikipedia, "Helly metric", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1352458041), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
