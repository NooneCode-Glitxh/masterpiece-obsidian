---
type: idea
words: 136
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1326389653"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-12-08
made: build.py
aliases:
  - "Theta*"
---

# Theta*

**Theta*** is an any-angle path planning algorithm that is based on the [[A search algorithm|A* search algorithm]]. It can find near-optimal paths with run times comparable to those of A*.

## Description

For the simplest version of Theta*, the main loop is much the same as that of A*. The only difference is the function. Compared to A*, the parent of a node in Theta* does not have to be a neighbor of the node as long as there is a line-of-sight between the two nodes.

## Pseudocode

Adapted from.

## Variants

The following variants of the algorithm exist:

- Lazy Theta* – Node expansions are delayed, resulting in fewer line-of-sight checks
- Incremental Phi* – A modification of Theta* that allows for dynamic path planning similar to D*

## See also

- Any-angle path planning
- [[A search algorithm|A*]]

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

- An Empirical Comparison of Any-Angle Path-Planning Algorithms: <http://idm-lab.org/bib/abstracts/papers/socs15a.pdf>
- Theta*: Any-Angle Path Planning of Grids: <http://idm-lab.org/bib/abstracts/papers/aaai07a.pdf>
- Lazy Theta*: Any-Angle Path Planning and Path Length Analysis in 3D, idm-lab.org: <http://idm-lab.org/bib/abstracts/papers/aaai10b.pdf>

---
Text from Wikipedia, "Theta*", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1326389653), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
