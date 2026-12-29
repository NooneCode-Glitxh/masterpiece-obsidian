---
type: idea
words: 92
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1371735689"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-28
made: build.py
aliases:
  - "EXtreme Gammon"
---

# EXtreme Gammon

**eXtreme Gammon** is backgammon software written by Xavier Dufaure de Citres and released in 2009. It is available for Microsoft Windows and mobile platforms.

According to the *Financial Times*, the program is the optimal backgammon player, and a study tool for competitive backgammon players.

## Performance rating

eXtreme Gammon provides a widely accepted benchmark number for players' skills called the *Performance Rating* or *PR*, with a lower number indicating a better rating. PR is the average equity lost per decision multiplied by 500. Only decisions not considered to be "obvious" are counted.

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

- Backgammons AI super-brain is for sale, Financial Times: <https://www.ft.com/content/4c01969d-4d79-4feb-8e4f-bfa9833ddfea>
- extremegammon2: <https://www.extremegammon.com/extremegammon2.pdf>

---
Text from Wikipedia, "EXtreme Gammon", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1371735689), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
