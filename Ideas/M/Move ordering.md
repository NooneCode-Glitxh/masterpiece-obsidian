---
type: idea
words: 892
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1359903558"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-17
made: build.py
aliases:
  - "Move ordering"
---

# Move ordering

**Move ordering** refers to the practice of selecting the most promising moves first during game-tree search (especially in [[Computer chess|computer chess]]). In [[Minimax|minimax]] searches with [[Alpha–beta pruning|alpha–beta pruning]], good move ordering is important, examining stronger moves early causes cutoffs that eliminate subtrees, vastly reducing the number of nodes searched. In the ideal case of perfect move ordering the search complexity drops from to approximately , effectively halving the effective branching factor to and allowing roughly twice the search [[Ply (game theory)|depth]] for a given computational effort. Claude Shannon observed that although a typical chess position may have on the order of 30 legal moves, effective pruning and heuristics reduce the useful branching factor to only a few.

## History

The idea of ordering moves came before computers. In his 1950 seminal paper "Programming a Computer for Playing Chess", Claude Shannon noted the enormous size of the full game tree (estimated at nodes) and suggested that a simple evaluation coupled with search all variations to a fixed depth would be impractical. Shannon saw that any chess program would need to focus on selected moves and prune aggressively to be useful. The formal alpha–beta algorithm appeared in the late 1950s and 1960s as a way to prune branches without changing the minimax result. Early on, it was noted that alpha–beta's pruning power depends entirely on the order in which moves are examined. In 1963, Alexander Brudno independently described alpha–beta-like search and noted that best-case node counts occur when moves are tried in the right order; by the 1970s researchers such as Donald Knuth and Ronald Moore had mathematically analyzed alpha–beta and shown that under perfect ordering its time is .

In the 1970s and 1980s the major practical heuristics for move ordering were introduced. The use of iterative deepening was rediscovered in chess programs and found to significantly improve move ordering for deeper searches. The idea was to use the best move found at shallow depth as the first move in the next deeper search. [[Transposition table]]s ([[Mac Hack]] by Richard Greenblatt in 1966 first used a hash) allowed the program to store the best move for each position and reuse it as the first choice on subsequent visits. In 1968 Barbara Liskov and others independently suggested storing moves that caused beta cutoffs. This eventually became known as the [[Killer heuristic|killer heuristic]]. In 1983 Jonathan Schaeffer proposed the history heuristic. Schaeffer showed that the history scores outperformed simpler heuristics.

## Theoretical background

The efficiency of a chess engine's search is almost entirely dependent on its ability to ignore "bad" moves as quickly as possible. Theoretically, if an engine could always examine the best move first, the search space would effectively be reduced to its square root. This is achieved through a combination of [[Game theory|game theory]] and heuristic-based pruning.

A pure minimax game-tree search explores all moves to a fixed depth, which is exponentially expensive. Alpha–beta pruning improves this by carrying two bounds which are Alpha (α) and Beta (β). Alpha is the minimum score the maximizing player is assured of, and Beta is the maximum score the minimizing player can permit. Whenever a node's value cannot possibly influence the final decision because it is worse than a previously examined move, the branch is cut off. This has a probability to have the same result as full minimax but with fewer nodes.

Iterative deepening depth-first search is commonly used. The engine repeatedly searches with increasing depth limits, using the best move from depth as the first move to try at depth . This almost produces a strong initial bound (alpha or beta) on the first move, which narrows the window for the rest of the search. Iterative deepening converts a depth-first search into something akin to a best-first search by leveraging past results. When a transposition table contains an entry for the current position, its stored best move is tried first. After a transposition move is considered, typical ordering heuristics prioritize captures and checks, since forcing tactical moves often lead to large advantages or immediate cut offs.

Engines sort capture moves by the Most Valuable Victim–Least Valuable Aggressor (MVV-LVA) heuristic. To avoid obviously losing trades, a static exchange evaluation (SEE) is often applied to prune captures that reduce material balance. If the forcing moves do not produce a cutoff, the engine then tries its stored killer moves, which are tried at early depth. If a non-killer move causes a cutoff, it becomes a new killer. Finally, any remaining quiet moves are ordered by their history heuristic scores, which accumulate bonuses when a move causes a cutoff. Each time a move causes a cutoff anywhere in the search, its history score increases. Thus moves that have historically caused cutoffs rank higher in future ordering.

## Advanced topics

Researchers have developed several refinements beyond the basic schemes. Countermove heuristic assumes that many moves have a "natural" response, irrespective of the actual position. Other miscellaneous techniques such as "Butterfly boards" and "last-best-reply" heuristics are related ideas that exploit local search history. Some engines use machine learning, early work by Kocsis et al. and Greer applied neural networks to predict move values or ordering. Most strong engines still rely on the simple set of PV moves, hash moves, MVV-LVA capture sorting, killer and history tables.

## See also

- [[Minimax]]
- [[Alpha–beta pruning]]
- Iterative deepening depth-first search
- [[Quiescence search]]
- [[Killer heuristic]]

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

- New Advances in Alpha-Beta Searching, Association for Computing Machinery: <https://dl.acm.org/doi/10.1145/228329.228344>
- Programming a Computer for Playing Chess, Taylor & Francis: <https://vision.unipv.it/IA1/ProgrammingaComputerforPlayingChess.pdf>
- A Review of Game-Tree Pruning: <https://journals.sagepub.com/doi/abs/10.3233/ICG-1986-9102>
- An Analysis of Alpha-Beta Pruning, Elsevier: <https://www.sciencedirect.com/science/article/abs/pii/0004370275900193>
- Deep Blue.: <https://www.sciencedirect.com/science/article/pii/S0004370201001291>
- How Computers Play Chess, Computer Science Press: <https://archive.org/details/howcomputersplay0000levy>
- The Countermove Heuristic: <https://journals.sagepub.com/doi/abs/10.3233/ICG-1992-15103>
- The Butterfly Heuristic: <https://journals.sagepub.com/doi/abs/10.3233/ICG-1988-112-303>

---
Text from Wikipedia, "Move ordering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1359903558), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
