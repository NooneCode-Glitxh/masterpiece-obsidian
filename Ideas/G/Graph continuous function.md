---
type: idea
words: 311
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1291269389"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-05-20
made: build.py
aliases:
  - "Graph continuous function"
---

# Graph continuous function

In mathematics, particularly in [[Game theory|game theory]] and mathematical economics, a function is **graph continuous** if its graph—the set of all input-output pairs—is a closed set in the product topology of the domain and codomain. In simpler terms, if a sequence of points on the graph converges, its limit point must also belong to the graph. This concept, related to the closed graph property in functional analysis, allows for a broader class of discontinuous payoff functions while enabling equilibrium analysis in economic models.

Graph continuity gained prominence through the work of Partha Dasgupta and Eric Maskin in their 1986 paper on the existence of equilibria in discontinuous economic games. Unlike standard continuity, which requires small changes in inputs to produce small changes in outputs, graph continuity permits certain well-behaved discontinuities. This property is crucial for establishing equilibria in settings such as auction theory, oligopoly models, and location competition, where payoff discontinuities naturally arise.

## Notation and preliminaries

Consider a game with agents with agent having strategy ; write for an N-tuple of actions (i.e. ) and as the vector of all agents' actions apart from agent .

Let be the payoff function for agent .

A **game** is defined as .

## Definition

Function is **graph continuous** if for all there exists a function such that is continuous at .

Dasgupta and Maskin named this property "graph continuity" because, if one plots a graph of a player's payoff as a function of his own strategy (keeping the other players' strategies fixed), then a graph-continuous payoff function will result in this graph changing continuously as one varies the strategies of the other players.

The property is interesting in view of the following theorem.

If, for , is non-empty, convex, and compact; and if is quasi-concave in , upper semi-continuous in , and graph continuous, then the game possesses a pure strategy Nash equilibrium.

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
Text from Wikipedia, "Graph continuous function", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1291269389), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
