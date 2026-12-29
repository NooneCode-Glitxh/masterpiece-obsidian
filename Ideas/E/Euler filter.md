---
type: idea
words: 155
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1374107097"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-09
made: build.py
aliases:
  - "Euler filter"
---

# Euler filter

In computer graphics, an **Euler filter** is a filter intended to prevent gimbal lock and related discontinuities in animation data sets in which rotation is expressed in terms of Euler angles.

These discontinuities are caused by the existence of many-to-one mappings between the Euler angle parametrization of the set of 3D rotations. This allows the data set to flip between different Euler angle combinations which correspond to a single 3D rotation, which, although remaining continuous in the space of rotation, are discontinuous in the Euler angle parameter space.

The Euler filter chooses on a sample-by-sample basis between the possible Euler angle representations of each 3D rotation in the data set in such a way as to preserve the continuity of the Euler angle time series, without changing the actual 3D rotations.

Euler filtering is available in a number of 3D animation packages.

## See also

- Charts on SO(3)
- Rotation formalisms in three dimensions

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
Text from Wikipedia, "Euler filter", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1374107097), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
