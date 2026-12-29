---
type: idea
words: 265
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1324527501"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-28
made: build.py
aliases:
  - "Timewarp (computer graphics)"
---

# Timewarp (computer graphics)

A **timewarp** is a tool for manipulating the temporal dimension in a hierarchically described 3D [[Computer animation|computer animation]] system. The term was coined by Jeff Smith and Karen Drewery in 1991. Continuous curves that are normally applied to parametric modeling and rendering attributes are instead applied to the local clock value, which effectively remaps the flow of global time within the context of the subsection of the model to which the curves are applied. The tool was first developed to assist animators in making minor adjustments to subsections of animated scenes that might employ dozens of related interpolation curves. Rather than adjust the timing of every curve within the subsection, a timewarp curve can be applied to the model section in question, adjusting the flow of time itself for that element, with respect to the timing of the other, unaffected elements.

Originally, the tool was used to achieve minor adjustments, moving a motion forward or back in time, or to alter the speed of a movement. Subsequent experiments with the technique moved beyond these simpler timing adjustment and began to employ the timing curves to create more complex effects, such as continuous animation cycles and simulating more natural movements of large collections of models, such as flocks or crowds, by creating numerous identical copies of a single animated model and then applying small random perturbation timewarps to each of the copies, giving the impression of a less robotic precision to the group's movements.

The tool has since become common in both 3D animation and video editing software systems.

## See also

- Animation
- [[Computer animation]]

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
Text from Wikipedia, "Timewarp (computer graphics)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1324527501), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
