---
type: engine
words: 65
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1384123624"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-06
made: build.py
aliases:
  - "Adventure Master"
---

# Adventure Master

**Adventure Master** was a system for writing text adventures with graphics. It was written by Christopher Chance and published by CBS Software in 1984. It ran on Apple II+/IIe/IIc, Atari, Commodore 64 and IBM Personal and PC/PCjr computers. It came with a few test adventures such as Clever Catacombs (by Christopher Chance), Becca in Outlaw Cave, and Wild Trails (by the author Jean Craighead George).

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
Text from Wikipedia, "Adventure Master", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1384123624), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
