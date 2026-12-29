---
type: idea
words: 169
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1322039674"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-14
made: build.py
aliases:
  - "Shadeop"
---

# Shadeop

A **shadeop** ([[Shading|shading]] operation) in [[Rendering (computer graphics)|computer graphics rendering]] is an atomic, built-in function used in a [[Shader|shader]].

## Meaning in the RenderMan context

The term is specifically used in the context of shaders written in the RenderMan Shading Language (RSL) for use with RenderMan-compliant [[Rendering (computer graphics)|renderers]].

User-defined functions written in RSL are just referred to as "functions". Hence, use of the term mostly serves as a means to distinguish the latter type from built-in type functions.

RSL also allows for binary plugins written in C to be loaded and treated like built-in shadeops. These are commonly referred to as *DSO shadeops*. Two RenderMan implementations, 3Delight and PhotoRealistic RenderMan, have recently added a new type called *RSL plugin shadeop*. This type uses a newer C++ API but otherwise can't be distinguished from the older type by a user, when called from within a shader.

### Example

The following example shader makes use of the *ambient*, *diffuse*, *faceforward*, *normalize* and *transform* built-in shadeops as well as the *checkerboard* user-defined RSL plugin shadeop.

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

- Class 4: GI shaders; shadeops, www.smartcg.com: <https://www.smartcg.com/tech/cg/courses/RMan2/notes/Class04/Class04.html>

---
Text from Wikipedia, "Shadeop", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1322039674), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
