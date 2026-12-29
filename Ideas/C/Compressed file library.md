---
type: idea
words: 85
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1388549164"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Compressed file library"
---

# Compressed file library

A **compressed file library** (**CFL**) is designed to work as a virtual file system for programs, especially for video games. By compressing various game resources into one file, it is able to lower the number of file accesses. The resources can also be encrypted in the CFL.

CFL is used by X-Forge, the multi-platform wireless 3D game engine developed by [[Fathammer]] Ltd. It is also used by [[IMVU]] for its 3D character models and accessories.

## See also

- Doom WAD, a similar file system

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
Text from Wikipedia, "Compressed file library", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388549164), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
