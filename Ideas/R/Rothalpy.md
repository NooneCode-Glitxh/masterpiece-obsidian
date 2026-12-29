---
type: idea
words: 325
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1377249103"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-28
made: build.py
aliases:
  - "Rothalpy"
---

# Rothalpy

**Rothalpy** (or rothalpy) , a short name of rotational stagnation enthalpy, is a fluid mechanical property of importance in the study of flow within rotating systems.

## Concept

Consider we have an inertial frame of reference and a rotating frame of reference which both are sharing common origin . Assume that frame is rotating around a fixed axis with angular velocity . Now assuming fluid velocity to be and fluid velocity relative to rotating frame of reference to be :

Rothalpy of a fluid point can be defined as

where and and is the stagnation enthalpy of fluid point relative to the rotating frame of reference , which is given by

and is known as relative stagnation enthalpy.

Rothalpy can also be defined in terms of absolute stagnation enthalpy:

where is tangential component of fluid velocity .

## Applications

Rothalpy has applications in turbomachinery and study of relative flows in rotating systems.

One such application is that for steady, adiabatic and irreversible flow in a turbomachine, the value of rothalpy across a blade remains constant along a flow streamline:

so Euler equation of turbomachinery can be written in terms of rothalpy.

This form of the Euler work equation shows that, for rotating blade rows, the relative stagnation enthalpy is constant through the blades provided the blade speed is constant. In other words, , if the radius of a streamline passing through the blades stays the same. This result is important for analyzing turbomachinery flows in the relative frame of reference.

## Naming

The function was first introduced by Wu (1952) and has acquired the widely used name rothalpy.

The word rothalpy is a portmanteau of rotational enthalpy. Since "rotation" and "enthalpy" derived from Latin and Greek respectively, it is sometimes referred to as **trothalpy** to satisfy the semantics of adopting new words into English, now derived from the Greek word *trochos* for wheel.

## See also

- Stagnation enthalpy
- Euler's pump and turbine equation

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

- Fluid Mechanics and Thermodynamics of Turbomachinery: <http://dx.doi.org/10.1016/c2011-0-05059-7>
- Turbomachinery: <http://dx.doi.org/10.1201/b22106>

---
Text from Wikipedia, "Rothalpy", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1377249103), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
