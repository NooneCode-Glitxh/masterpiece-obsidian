---
type: idea
words: 349
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1388727122"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-29
made: build.py
aliases:
  - "Pressure-gradient force"
---

# Pressure-gradient force

In fluid mechanics, the **pressure-gradient force** is the force that results when there is a difference in pressure across a surface. In general, a pressure is a force per unit area across a surface. A difference in pressure across a surface then implies a difference in force, which can result in an acceleration according to Newton's second law of motion, if there is no additional force to balance it. The resulting force is always directed from the region of higher-pressure to the region of lower-pressure. When a [[Fluid|fluid]] is in an equilibrium state (i.e. there are no net forces, and no acceleration), the system is referred to as being in hydrostatic equilibrium. In the case of atmospheres, the pressure-gradient force is balanced by the gravitational force, maintaining hydrostatic equilibrium. In Earth's atmosphere, for example, air pressure decreases at altitudes above Earth's surface, thus providing a pressure-gradient force which counteracts the force of gravity on the atmosphere.

## Magnus effect

The Magnus effect is an observable phenomenon that is commonly associated with a spinning object moving through a [[Fluid|fluid]]. The path of the spinning object is deflected in a manner that is not present when the object is not spinning. The deflection can be explained by the difference in pressure of the fluid on opposite sides of the spinning object. The Magnus effect is dependent on the speed of rotation.

## Formalism

Consider a cubic [[Fluid parcel|parcel of fluid]] with a density , a height , and a surface area . The mass of the parcel can be expressed as, . Using Newton's second law, , we can then examine a pressure difference (assumed to be only in the -direction) to find the resulting force, .

The acceleration resulting from the pressure gradient is then,

The effects of the pressure gradient are usually expressed in this way, in terms of an acceleration, instead of in terms of a force. We can express the acceleration more precisely, for a general pressure as,

The direction of the resulting force (acceleration) is thus in the opposite direction of the most rapid increase of pressure.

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
Text from Wikipedia, "Pressure-gradient force", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388727122), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
