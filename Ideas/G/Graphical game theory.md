---
type: idea
words: 431
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1383110746"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-01
made: build.py
aliases:
  - "Graphical game theory"
---

# Graphical game theory

In [[Game theory|game theory]], the **graphical form** or **graphical game** is an alternate compact representation of strategic interactions that efficiently models situations where players' outcomes depend only on a subset of other players. First formalized by Michael Kearns, Michael Littman, and Satinder Singh in 2001, this approach complements traditional representations such as the normal form and extensive form by leveraging concepts from graph theory to achieve more concise game descriptions.

In a graphical game representation, players are depicted as nodes in a graph, with edges connecting players whose decisions directly affect each other. Each player's utility function depends only on their own strategy and the strategies of their immediate neighbors in the graph, rather than on all players' actions. This framework is particularly valuable for modeling social network interactions, economic networks, and localized competitive scenarios where players primarily respond to those in their immediate vicinity.

The graphical approach offers significant advantages when representing large games with limited interaction patterns, as it can exponentially reduce the amount of information needed to fully describe the game. This compact representation facilitates more efficient computational analysis for complex multi-agent systems across fields such as artificial intelligence, economics, and network science.

## Formal definition

A graphical game is represented by a graph , in which each player is represented by a node, and there is an edge between two nodes and iff their utility functions are dependent on the strategy which the other player will choose. Each node in has a function , where is the degree of vertex . specifies the utility of player as a function of his strategy as well as those of his neighbors.

## The size of the game's representation

For a general players game, in which each player has possible strategies, the size of a normal form representation would be . The size of the graphical representation for this game is where is the maximal node degree in the graph. If , then the graphical game representation is much smaller.

## An example

In case where each player's utility function depends only on one other player:

The maximal degree of the graph is 1, and the game can be described as functions (tables) of size . So, the total size of the input will be .

## Nash equilibrium

Finding Nash equilibrium in a game takes exponential time in the size of the representation. If the graphical representation of the game is a tree, we can find the equilibrium in polynomial time. In the general case, where the maximal degree of a node is 3 or more, the problem is NP-complete.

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

- Graphical Models for Game Theory: <https://dl.acm.org/doi/10.5555/2074022.2074054>

---
Text from Wikipedia, "Graphical game theory", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1383110746), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
