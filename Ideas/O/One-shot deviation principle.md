---
type: idea
words: 430
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1312481974"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-09-20
made: build.py
aliases:
  - "One-shot deviation principle"
---

# One-shot deviation principle

In [[Game theory|game theory]], the **one-shot deviation principle** (also known as the **single-deviation property**) is a principle used to determine whether a strategy in a sequential game constitutes a subgame perfect equilibrium. An SPE is a Nash equilibrium where no player has an incentive to deviate in any subgame. It is closely related to the principle of optimality in dynamic programming.

The one-shot deviation principle states that a strategy profile of a finite multi-stage extensive-form game with observed actions is an SPE if and only if there exist no profitable single deviation for each subgame and every player. In simpler terms, if no player can profit (increase their expected payoff) by deviating from their original strategy via a single action (in just one stage of the game), then the strategy profile is an SPE.

The one-shot deviation principle is very important for infinite horizon games, in which the [[Backward induction|backward induction]] method typically doesn't work to find SPE. In an infinite horizon game where the discount factor is less than 1, a strategy profile is a subgame perfect equilibrium if and only if it satisfies the one-shot deviation principle.

## Definitions

The following is the paraphrased definition from Watson (2013).

To check whether strategy *s* is a subgame perfect Nash equilibrium, we have to ask every player *i* and every subgame, if considering *s*, there is a strategy *s’* that yields a strictly higher payoff for player *i* than does *s* in the subgame. In a finite multi-stage game with observed actions, this analysis is equivalent to looking at single deviations from *s*, meaning *s’* differs from s at only one information set (in a single stage). Note that the choices associated with *s* and *s’* are the same at all nodes that are successors of nodes in the information set where s and *s’* prescribe different actions.

### Example

Consider a symmetric game with two players in which each player makes binary choice decisions, A or B, in each of three stages. In each stage, the players observe the choices made in the previous stages (if any). Note that each player has 21 information sets, one in the first stage, four in the second stage (because players observe the outcome of the first stage, one of four action combinations), and 16 in the third stage (4 times 4 histories of action combinations from the first two stages). The single-deviation condition requires checking each of these information sets, asking in each case whether the expected payoff of the player on the move would strictly increase by deviating at only this information set.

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
Text from Wikipedia, "One-shot deviation principle", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1312481974), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
