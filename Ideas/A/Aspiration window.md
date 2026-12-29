---
type: idea
words: 144
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1245764163"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2024-09-14
made: build.py
aliases:
  - "Aspiration window"
---

# Aspiration window

An **aspiration window** is a heuristic used in pair with alpha-beta pruning in order to reduce search time for combinatorial games by supplying a window (or range) around an estimated score guess. Use of an aspiration window allows alpha-beta search to compete in the terms of efficiency against other pruning algorithms.

Alpha-beta pruning achieves its performance by using cutoffs from its original range. Aspiration windows take advantage of this by supplying a smaller initial window, which increases the amount of cutoffs and therefore efficiency.

However, due to search instability, the score may not always be in the window range. This may lead to a costly re-search that can penalize performance. Despite this, popular engines such as Stockfish still use aspiration windows.

The guess that aspiration windows use is usually supplied by the last iteration of iterative deepening.

## See also

- [[Principal variation search]]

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
Text from Wikipedia, "Aspiration window", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1245764163), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
