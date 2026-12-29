---
type: idea
words: 110
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1350256736"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-04-20
made: build.py
aliases:
  - "Glicksberg's theorem"
---

# Glicksberg's theorem

In the study of zero sum [[Game theory|games]], **Glicksberg's theorem** (also **Glicksberg's existence theorem**) is a result that shows certain games have a [[Minimax|minimax]] value.

If *A* and *B* are Hausdorff compact spaces, and *K* is an upper semicontinuous or lower semicontinuous function on , then

where *f* and *g* run over Borel probability measures on *A* and *B*.

The theorem is useful if *f* and *g* are interpreted as mixed strategies of two players in the context of a continuous game. If the payoff function *K* is upper semicontinuous, then the game has a value.

The continuity condition may not be dropped: see example of a game with no value.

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
Text from Wikipedia, "Glicksberg's theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1350256736), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
