---
type: idea
words: 306
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1392502442"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-20
made: build.py
aliases:
  - "Keulegan–Carpenter number"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a5/Oseberg_A_-_Waves_I.jpg/500px-Oseberg_A_-_Waves_I.jpg"
---

# Keulegan–Carpenter number

![Keulegan–Carpenter number|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a5/Oseberg_A_-_Waves_I.jpg/500px-Oseberg_A_-_Waves_I.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Oseberg_A_-_Waves_I.jpg)*

In [[Fluid dynamics|fluid dynamics]], the **Keulegan–Carpenter number**, also called the **period number**, is a dimensionless quantity describing the relative importance of the drag forces over inertia forces for bluff objects in an oscillatory fluid flow. Or similarly, for objects that oscillate in a fluid at rest. For small Keulegan–Carpenter number inertia dominates, while for large numbers the ([[Ideas/T/Turbulence|turbulence]]) drag forces are important.

The Keulegan–Carpenter number *KC* is defined as:

where:
- *V* is the amplitude of the [[Flow velocity|flow velocity]] oscillation (or the amplitude of the object's velocity, in case of an oscillating object),
- *T* is the period of the oscillation, and
- *L* is a characteristic length scale of the object, for instance the diameter for a cylinder under wave loading.

The Keulegan–Carpenter number is named after Garbis H. Keulegan (1890–1989) and Lloyd H. Carpenter.

A closely related parameter, also often used for sediment transport under water waves, is the **displacement parameter** *δ*:

with *A* the excursion amplitude of fluid particles in oscillatory flow and *L* a characteristic diameter of the sediment material. For sinusoidal motion of the fluid, *A* is related to *V* and *T* as *A = VT/(2π)*, and:

The Keulegan–Carpenter number can be directly related to the Navier–Stokes equations, by looking at characteristic scales for the acceleration terms:
- convective acceleration:
- local acceleration:

Dividing these two acceleration scales gives the Keulegan–Carpenter number.

A somewhat similar parameter is the Strouhal number, in form equal to the reciprocal of the Keulegan–Carpenter number. The Strouhal number gives the vortex shedding frequency resulting from placing an object in a steady flow, so it describes the flow unsteadiness as a result of an instability of the flow downstream of the object. Conversely, the Keulegan–Carpenter number is related to the oscillation frequency of an unsteady flow into which the object is placed.

## See also

- Morison equation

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
Text from Wikipedia, "Keulegan–Carpenter number", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392502442), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
