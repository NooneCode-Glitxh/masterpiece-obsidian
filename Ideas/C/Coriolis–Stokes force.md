---
type: idea
words: 252
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1388240131"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-27
made: build.py
aliases:
  - "Coriolis–Stokes force"
---

# Coriolis–Stokes force

In [[Fluid dynamics|fluid dynamics]], the **Coriolis–Stokes force** is a forcing of the mean flow in a rotating fluid due to interaction of the Coriolis effect and wave-induced [[Stokes drift]]. This force acts on water independently of the wind stress.

This force is named after Gaspard-Gustave Coriolis and George Gabriel Stokes, two nineteenth-century scientists. Important initial studies into the effects of the Earth's rotation on the wave motion – and the resulting forcing effects on the mean ocean circulation – were done by , and .

The Coriolis–Stokes forcing on the mean circulation in an Eulerian reference frame was first given by :

to be added to the common Coriolis forcing Here is the mean [[Flow velocity|flow velocity]] in an Eulerian reference frame and is the Stokes drift velocity – provided both are horizontal velocities (perpendicular to ). Further is the fluid density, is the cross product operator, where is the Coriolis parameter (with the Earth's rotation angular speed and the sine of the latitude) and is the unit vector in the vertical upward direction (opposing the Earth's gravity).

Since the Stokes drift velocity is in the wave propagation direction, and is in the vertical direction, the Coriolis–Stokes forcing is perpendicular to the wave propagation direction (i.e. in the direction parallel to the wave crests). In deep water the Stokes drift velocity is with the wave's phase velocity, the wavenumber, the wave amplitude and the vertical coordinate (positive in the upward direction opposing the gravitational acceleration).

## See also

- Ekman layer
- Ekman transport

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

- The role of wave-induced Coriolis–Stokes forcing on the wind-driven mixed layer: <http://www.met.rdg.ac.uk/bl_met/papers/Polton05.pdf>

---
Text from Wikipedia, "Coriolis–Stokes force", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388240131), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
