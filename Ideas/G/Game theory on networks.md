---
type: idea
words: 702
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1334221392"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-01-22
made: build.py
aliases:
  - "Game theory on networks"
---

# Game theory on networks

**Game theory on networks** is a field that studies strategy in competing interest interactions among rational or adaptive players that are affected by the topology of networks. Players' interactions are modeled by a network (a graph with nodes for each player, plus additional data). This contains concepts from [[Game theory|game theory]], nonlinear dynamics, and graph theory to analyze behavioral player-player phenomena like cooperation, and collective behavior as well as competition and percolation in networked systems.

This field has applications in areas such as economics, computer science, biology, and engineering, where players (nodes) interact through network connections (edges) instead of fully homogeneously mixed populations.

## Overview

Typical models in game theory assume that all players interact with every other player in a *well-mixed population* that is homogeneous. However, in *networked game theory,* nodes are limited to interact only through edges to other neighboring nodes. In these networks, each node denotes a unique player while each edge denotes a path through which interactions are possible. These can be represented by payoff matrices that quantify utilities of different competing strategies.

Furthermore, topological features (e.g. degree distribution, clustering, modularity, centrality) in networks can be studied in game theory settings, which may change the evolution, stability, and equilibria of strategies and therefore players.

## Mathematical formulation

Consider a graph (or *network*) with nodes and with an adjacency matrix .

Each node denotes a unique player with a strategy chosen from a set of strategies .

The payoff for node is:

where is some payoff function pairwise between node each of its neighbors, .

A Nash equilibrium of a network is a collection of strategies for each player such that

## Evolutionary dynamics

In evolutionary networked game theory, each node's strategy changes over time based on its payoff relative to its neighbors.

Let be the probability that node uses strategy .

The replicator dynamics in this network are:

These dynamics are the networked population version of the classical replicator equation for well-mixed populations.

One often-used structure updating mechanism is the Fermi rule:

where controls the level of randomness in the imitation process, which is reminiscent of the Boltzmann distribution. In this way, we can compare game theory dynamics to statistical mechanics models.

## Spectral and topological effects

The graph Laplacian, (where is the degree matrix), can be used to determine specific characteristics of the node dynamics.

Linearizing the networked replicator dynamics around an equilibrium yields:

where logs the payoff gradients for local neighbors.

The eigenvalues of (especially the algebraic connectivity ) can be used to calculate rates of convergence and the equilibrium stability.

Networks with a modular structure may exhibit slow strategy transition or extremely stable cooperative clusters, which is similar to phenomena observed in spin systems and synchronization.

## Network formation games

For network formation games, players can decide to form or delete links in order to strategically maximize utility.

If creating a link creates a cost and yields benefit , a player's payoff can be written as:

where is the node's degree.

A network is pairwise stable if:

Models like these can explain the natural formation of social, economic, and communication networks as being the equilibrium outcomes of decentralized optimization.

## Applications

Game theory in network science has applications in many fields.

- economics - modeling competition and cooperation in trade networks
- biology - modeling evolution of inter- or intra-species cooperation, and host–parasite interactions
- computer science - distributed algorithms, routing, and cybersecurity
- sociology - opinion dynamics, cultural evolution, and collective behavior
- engineering - resource allocation in energy networks

There are many current areas of research that include the following. Multi-layer and temporal networks are games played on multiplex topologies. Quantum game theory, which is the application of quantum information to strategic interactions on networks. Learning and reinforcement dynamics which covers machine learning in evolutionary games. Control and optimization, which means designing network structures to create desired equilibria

Theoretical challenges include extending equilibrium concepts to non-stationary networks and developing scalable analytical approximations. In nonlinear dynamics, it is also a large question of how to link microscopic dynamics to macroscopic observables.

## See also

- Evolutionary game theory
- Network science
- Complex systems
- Statistical mechanics
- Graph theory
- Nash equilibrium
- Synchronization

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
Text from Wikipedia, "Game theory on networks", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1334221392), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
