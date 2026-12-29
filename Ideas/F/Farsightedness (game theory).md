---
type: idea
words: 228
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1319436207"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-10-29
made: build.py
aliases:
  - "Farsightedness (game theory)"
---

# Farsightedness (game theory)

In [[Game theory|game theory]], **farsightness** refers to players’ ability to consider the long-term consequences of their strategies, beyond immediate payoffs, often formalized as **farsighted stability** where players anticipate future moves and stable outcomes.

In static games, players optimize payoffs based on current information, as in the Nash equilibrium, but farsightedness involves anticipating dynamic or repeated interactions, such as in coalition games like hedonic games where preferences shape long-term alliances. For example, in a repeated Prisoner's Dilemma, a farsighted player might cooperate to encourage future cooperation, unlike the one-shot case where defection prevails. Similarly, a player might refuse a small immediate payoff to build a more valuable alliance later.

Farsightedness assumes significant foresight and computational ability, which may be unrealistic in complex scenarios. In evolutionary settings, myopic strategies might dominate if immediate survival outweighs long-term planning.

## Applications

In evolutionary game theory, farsightedness contrasts with myopic adaptation, where strategies adjust based on immediate fitness. A farsighted strategy might aim for an evolutionarily stable strategy (ESS) that withstands long-term mutant challenges. In coalition settings, farsighted players assess how current choices affect future stability, rejecting short-term gains for long-term benefits, as seen in hedonic games. Farsighted stability captures this by modeling chains of responses predicting stable configurations.

## See also

- Evolutionary game theory
- [[Cooperative game theory]]
- Hedonic games
- Subgame perfect equilibrium
- Repeated game
- Evolutionarily stable strategy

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
Text from Wikipedia, "Farsightedness (game theory)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1319436207), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
