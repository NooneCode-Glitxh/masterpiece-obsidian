---
type: idea
words: 163
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1051096751"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2021-10-21
made: build.py
aliases:
  - "Avar (animation variable)"
---

# Avar (animation variable)

An **avar** or **animation variable** (or **hinge**) is a variable controlling the position of part of an animated object, such as a character. The character "Woody" in the Disney•Pixar film *Toy Story* (1995) uses 712 avars (212 on his face alone). Successive sets of avars control all movement of the character from frame to frame. In development, they are used to define the junctions of a stick model. Later, they are incorporated into a full wire frame model or a model built of polygons. Finally, surfaces are added, requiring a lengthy process of [[Rendering (computer graphics)|rendering]] to produce the final scene.

There are several ways of generating the avar values. [[Motion capture]] uses a real person acting out the part, tracked by a video camera. *Toy Story* uses no motion capture, manual control by a skilled animator can produce effects not easily carried out by a human actor.

## See also

- Animation
- Animation database
- Computer generated imagery
- [[Computer animation]]
- Pixar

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
Text from Wikipedia, "Avar (animation variable)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1051096751), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
