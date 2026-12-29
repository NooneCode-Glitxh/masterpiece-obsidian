---
type: idea
words: 581
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1379571260"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-10
made: build.py
aliases:
  - "Minimax theorem"
---

# Minimax theorem

In the mathematical area of [[Game theory|game theory]] and of convex optimization, a **minimax theorem** is a theorem that claims that

under certain conditions on the sets and and on the function . It is always true that the left-hand side is at most the right-hand side (max–min inequality) but equality only holds under certain conditions identified by minimax theorems. The first theorem in this sense is von Neumann's minimax theorem about two-player zero-sum games published in 1928, which is considered the starting point of [[Game theory|game theory]]. Von Neumann is quoted as saying "*As far as I can see, there could be no theory of games ... without that theorem ... I thought there was nothing worth publishing until the Minimax Theorem was proved*". Since then, several generalizations and alternative versions of von Neumann's original theorem have appeared in the literature.

## Bilinear functions and zero-sum games

Von Neumann's original theorem was motivated by game theory and applies to the case where

- and are standard simplexes: and , and
- is a linear function in both of its arguments (that is, is bilinear) and therefore can be written for a finite matrix , or equivalently as .

Under these assumptions, von Neumann proved that

In the context of two-player zero-sum games, the sets and correspond to the strategy sets of the first and second player, respectively, which consist of lotteries over their actions (so-called mixed strategies), and their payoffs are defined by the payoff matrix . The function encodes the expected value of the payoff to the first player when the first player plays the strategy and the second player plays the strategy .

## Concave-convex functions

Von Neumann's minimax theorem can be generalized to domains that are compact and convex, and to functions that are concave in their first argument and convex in their second argument (known as concave-convex functions). Formally, let and be compact convex sets. If is a continuous function that is concave-convex, i.e.

is concave for every fixed , and

is convex for every fixed .

Then we have that

## Sion's minimax theorem

Sion's minimax theorem, proved by Maurice Sion at 1958, is a further generalization, relaxing convexity to quasiconvexity. It states:

Let be a convex subset of a linear topological space and let be a compact convex subset of a linear topological space. If is a real-valued function on with
- upper semicontinuous and quasi-concave on , for every fixed , and
- lower semicontinuous and quasi-convex on , for every fixed .

Then we have that

An elementary proof of this theorem is given by Komiya.

## Counterexample

The following example shows that, without the concave-convex condition, the max-min and the min-max need not be equal. Let *f*(*x*, *y*) = (*x* − *y*)2 on the domain *X* = [0, 1] and *Y* = [0, 1]. Note that *f* is convex-convex but not convex-concave. Then:
- For any fixed *x*, min*y*(f(*x*, *y*)) = 0, attained by *y* = *x*. Hence, max*x*(min*y*(*f*(*x*, *y*))) = 0.
- For any fixed *y*, max*x*(*f*(*x*, *y*)) = max(*y*2, (1 - *y*)2), attained by *x* = 0 (when *y* ≥ 1/2) or *x* = 1 (when *y* ≤ 1/2). Hence, min*y*(max*x*(*f*(*x*, *y*))) = 1/4, attained by *y* = 1/2.

## See also

- [[Parthasarathy's theorem]] – a generalization of Von Neumann's minimax theorem
- Dual linear program can be used to prove the minimax theorem for zero-sum games.
- Yao's principle – an application of the minimax theorem to computational complexity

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

- Five golden rules: great theories of 20th-century mathematics – and why they matter, Wiley-Interscience: <https://archive.org/details/fivegoldenrulesg00cast/page/19>
- Elementary proof for Sions minimax theorem: <http://projecteuclid.org/euclid.kmj/1138038812>

---
Text from Wikipedia, "Minimax theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1379571260), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
