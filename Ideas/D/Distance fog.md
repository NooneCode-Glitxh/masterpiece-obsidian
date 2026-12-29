---
type: idea
words: 232
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1261003088"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2024-12-03
made: build.py
aliases:
  - "Distance fog"
image: "https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG"
---

# Distance fog

![Distance fog|360](https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Activemarker2.PNG)*

**Distance fog** is a technique used in 3D computer graphics to enhance the perception of distance by [[Shading|shading]] distant objects differently.

Because many of the shapes in graphical environments are relatively simple, and complex shadows are difficult to [[Rendering (computer graphics)|render]], many [[Game engine|graphics engines]] employ a "fog" gradient so objects further from the camera are progressively more obscured by haze and by aerial perspective. This technique simulates the effect of light scattering, which causes more distant objects to appear lower in contrast, especially in outdoor environments.

Visibility in a natural haze declines exponentially, not linearly, with distance due to scattering. The colour of the light being scattered into the viewing path affects the colour of the haze; blue under blue skies, reddish near sunset, as with alpenglow. These more subtle details are represented in some graphics.

"Fogging" is another use of distance fog in mid-to-late 1990s games, when processing power was not enough to render far viewing distances, and clipping was employed. Clipping could be very distracting since bits and pieces of polygons would flicker in and out of view instantly, and by applying a medium-ranged distance fog, the clipped polygons would appear at a sufficiently far distance that they were obscured by the fog, fading in as the player approached.

## See also

- Aerial perspective
- Anisotropic filtering
- Computer graphics
- Draw distance
- [[Level of detail (computer graphics)|Level of detail (LOD)]]
- Scale space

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

- Encyclopedia of Distances, Springer-Verlag: <http://www.liga.ens.fr/~deza/495-528.pdf>

---
Text from Wikipedia, "Distance fog", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1261003088), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
