---
type: idea
words: 285
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1390445735"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-09
made: build.py
aliases:
  - "Light Path Notation"
---

# Light Path Notation

The **Light Path Notation** is a notation used for [[Ray tracing (graphics)|ray tracing]] techniques in [[Rendering (computer graphics)|rendering]]. It specifies the type of light path from the light source to the virtual observer (eye), including reflections that may appear along the way. Different light path types are distinguished by the order in which they intersect diffuse or specular surfaces.

## Notation

The light path notation was introduced in 1990 by Paul Heckbert. It is based on regular expressions and uses the following symbols:

Furthermore, the following usual symbols of regular expressions also apply:

The reason to differentiate between diffuse (D) and specular (S) surface hits is that they may require different techniques for correct handling. Depending on the rendering algorithm, only certain types of light paths can be simulated.

The easiest case of a diffuse surface is a surface that obeys Lambert's cosine law and the easiest case for a specular surface is a smooth dielectric, whose reflections or refraction coefficients can be calculated with the Fresnel equations. For general lighting models, which can include "glossy" reflections, the boundary between diffuse and specular is not clearly defined.

## Typical Light Paths

The light path notation can be used to express the capabilities of a rendering algorithm. Some examples are shown in the following table:

## Expansion

Eric Veach expanded the light path notation in his dissertation, especially for E and L, so that the start and end point, as well as the quantity of incident/outgoing directions, can be specular or diffuse. With these expanded regular expressions it is possible to define different kinds of light sources (e.g. directional spotlight, point light or luminous sphere), as well as different camera types (e.g. pinhole camera or cameras with depth of field).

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

- Robust Monte Carlo methods for light transport simulation, Stanford University: <https://graphics.stanford.edu/papers/veach_thesis/thesis-bw.pdf>

---
Text from Wikipedia, "Light Path Notation", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390445735), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
