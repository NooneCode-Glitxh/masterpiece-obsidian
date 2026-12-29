---
type: idea
words: 290
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1393008531"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-23
made: build.py
aliases:
  - "Fluid parcel"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/Definicion_de_fluido_Esfuerzo_en_un_fluido.png/500px-Definicion_de_fluido_Esfuerzo_en_un_fluido.png"
---

# Fluid parcel

![Fluid parcel|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1f/Definicion_de_fluido_Esfuerzo_en_un_fluido.png/500px-Definicion_de_fluido_Esfuerzo_en_un_fluido.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Definicion_de_fluido_Esfuerzo_en_un_fluido.png)*

In [[Fluid dynamics|fluid dynamics]], a **fluid parcel**, also known as a **fluid element** or **material element**, is an infinitesimal volume of fluid, identifiable throughout its dynamic history while moving with the fluid flow. As it moves, the mass of a fluid parcel remains constant, while—in a compressible flow—its volume may change, and its shape changes due to distortion by the flow. In an incompressible flow, the volume of the fluid parcel is also a constant (isochoric flow).

**Material surfaces** and **material lines** are the corresponding notions for surfaces and lines, respectively.

The mathematical concept of a fluid parcel is closely related to the description of fluid motion—its kinematics and dynamics—in a Lagrangian frame of reference. In this reference frame, fluid parcels are labelled and followed through space and time. But also in the Eulerian frame of reference the notion of fluid parcels can be advantageous, for instance in defining the [[Material derivative|material derivative]], streamlines, streaklines, and pathlines; or for determining the [[Stokes drift]].

The fluid parcels, as used in continuum mechanics, are to be distinguished from microscopic particles (molecules and atoms) in physics. Fluid parcels describe the average velocity and other properties of fluid particles, averaged over a length scale which is large compared to the mean free path, but small compared to the typical length scales of the specific flow under consideration. This requires the Knudsen number to be small, as is also a pre-requisite for the continuum hypothesis to be a valid one. Further note, that unlike the mathematical concept of a fluid parcel which can be uniquely identified—as well as exclusively distinguished from its direct neighbouring parcels—in a real fluid such a parcel would not always consist of the same particles. Molecular diffusion will slowly evolve the parcel properties.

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
Text from Wikipedia, "Fluid parcel", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1393008531), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
