---
type: idea
words: 81
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1311270211"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-09-14
made: build.py
aliases:
  - "Logistello"
---

# Logistello

**Logistello** is a computer program that plays the game Othello, also known as Reversi. Logistello was written by Michael Buro and is regarded as a strong player, having beaten the human world champion Takeshi Murakami six games to none in 1997 — the best Othello programs are now much stronger than any human player. Logistello's evaluation function is based on disc patterns and features over a million numerical parameters which were tuned using linear regression.

## See also

- Computer Othello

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
Text from Wikipedia, "Logistello", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1311270211), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
