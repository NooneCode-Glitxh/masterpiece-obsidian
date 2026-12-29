---
type: idea
words: 266
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1294613544"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-06-08
made: build.py
aliases:
  - "Jump point search"
---

# Jump point search

In computer science, **jump point search** (JPS) is an optimization to the [[A search algorithm|A* search algorithm]] for uniform-cost grids. It reduces symmetries in the search procedure by means of graph pruning, eliminating certain nodes in the grid based on assumptions that can be made about the current node's neighbors, as long as certain conditions relating to the grid are satisfied. As a result, the algorithm can consider long "jumps" along straight (horizontal, vertical and diagonal) lines in the grid, rather than the small steps from one grid position to the next that ordinary A* considers.

Jump point search preserves A*'s optimality, while potentially reducing its running time by an order of magnitude.

## History

Harabor and Grastien's original publication provides algorithms for neighbor pruning and identifying successors. The original algorithm for neighbor pruning allowed corner-cutting to occur, which meant the algorithm could only be used for moving agents with zero width, limiting its application to either real-life agents (e.g., robotics) or simulations (e.g., many games).

The authors presented modified pruning rules for applications where corner-cutting is not allowed the following year. This paper also presents an algorithm for pre-processing a grid in order to minimize online search times.

A number of further optimizations were published by the authors in 2014. These optimizations include exploring columns or rows of nodes instead of individual nodes, pre-computing "jumps" on the grid, and stronger pruning rules.

## Future work

Although jump point search is limited to uniform cost grids and homogeneously sized agents, the authors are placing future research into applying JPS with existing grid-based speed-up techniques such as hierarchical grids.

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

- Online Graph Pruning for Pathfinding on Grid Maps, AAAI: <http://users.cecs.anu.edu.au/~dharabor/data/papers/harabor-grastien-aaai11.pdf>
- Jump Point Search Explained, zerowidth positive lookahead: <https://zerowidth.com/2013/05/05/jump-point-search-explained.html>
- The JPS Pathfinding System, AAAI: <http://www.aaai.org/ocs/index.php/SOCS/SOCS12/paper/viewFile/5396/5212>
- Improving Jump Point Search, Australian National University College of Engineer: <http://users.cecs.anu.edu.au/~dharabor/data/papers/harabor-grastien-icaps14.pdf>
- Near Optimal Hierarchical Path-Finding, University of Alberta: <https://webdocs.cs.ualberta.ca/~mmueller/ps/hpastar.pdf>

---
Text from Wikipedia, "Jump point search", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1294613544), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
