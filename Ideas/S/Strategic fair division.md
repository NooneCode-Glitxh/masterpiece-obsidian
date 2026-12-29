---
type: idea
words: 334
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1375915724"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-20
made: build.py
aliases:
  - "Strategic fair division"
---

# Strategic fair division

**Strategic fair division** studies problems of [[Fair division|fair division]], in which participants cooperate to subdivide goods or resources fairly, from a point of view in which the participants are assumed to hide their preferences and act strategically in order to maximize their own utility, rather than playing sincerely according to their true preferences.

To illustrate the difference between strategic fair division and classic fair division, consider the divide and choose procedure for dividing a cake among two agents. In classic fair division, it is assumed that the cutter cuts the cake into two pieces that are equal in his eyes, and thus he always gets a piece that he values at exactly 1/2 of the total cake value. However, if the cutter knows the chooser's preferences, he can get much more than 1/2 by acting strategically. For example, suppose the cutter values a piece by its size while the chooser values a piece by the amount of chocolate in it. So the cutter can cut the cake into two pieces with almost the same amount of chocolate, such that the smaller piece has slightly more chocolate. Then, the chooser will take the smaller piece and the cutter will win the larger piece, which may be worth much more than 1/2 (depending on how the chocolate is distributed).

The research in strategic fair division has two main branches.

One branch is related to [[Game theory|game theory]] and studies the equilibria in games created by fair division algorithms:

- The Nash equilibrium of the Dubins-Spanier moving-knife protocol;
- The Nash equilibrium and subgame-perfect equilibrium of generalized-cut-and-choose protocols;
- The equilibria of envy-free protocols for allocating an indivisible good with monetary compensations.
- The price of anarchy of Nash equilibria of two mechanisms for homogeneous-resource allocation: the Fisher market game and the Trading Post game.

The other branch is related to [[Mechanism design|mechanism design]] and aims to find truthful mechanisms for fair division, in particular:

- Truthful cake-cutting;
- Truthful resource allocation;
- Truthful fair division of rooms and rent.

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
Text from Wikipedia, "Strategic fair division", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1375915724), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
