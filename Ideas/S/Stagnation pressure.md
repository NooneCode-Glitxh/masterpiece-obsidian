---
type: idea
words: 421
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1383306914"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-02
made: build.py
aliases:
  - "Stagnation pressure"
---

# Stagnation pressure

In [[Fluid dynamics|fluid dynamics]], **stagnation pressure**, also referred to as **total pressure**, is what the pressure would be if all the kinetic energy of the fluid were to be converted into pressure in a reversible manner. It is defined as the sum of the free-stream [[Static pressure|static pressure]] and the free-stream [[Dynamic pressure|dynamic pressure]].

The Bernoulli equation applicable to incompressible flow shows that the stagnation pressure is equal to the dynamic pressure and static pressure combined. In compressible flows, stagnation pressure is also equal to total pressure as well, provided that the fluid entering the stagnation point is brought to rest isentropically.

Stagnation pressure is sometimes referred to as pitot pressure because the two pressures are equal.

## Magnitude

The magnitude of stagnation pressure can be derived from Bernoulli equation for incompressible flow and no height changes. For any two points 1 and 2:

The two points of interest are 1) in the freestream flow at relative speed where the pressure is called the "static" pressure, (for example well away from an airplane moving at speed ); and 2) at a "stagnation" point where the fluid is at rest with respect to the measuring apparatus (for example at the end of a pitot tube in an airplane).

Then

or

where:

is the stagnation pressure

is the fluid density

is the speed of fluid

is the static pressure

So the stagnation pressure is increased over the static pressure, by the amount which is called the "dynamic" or "ram" pressure because it results from fluid motion. In our airplane example, the stagnation pressure would be atmospheric pressure plus the dynamic pressure.

In compressible flow however, the fluid density is higher at the stagnation point than at the static point. Therefore, can't be used for the dynamic pressure. For many purposes in compressible flow, the stagnation enthalpy or stagnation temperature plays a role similar to the stagnation pressure in incompressible flow.

## Compressible flow

Stagnation pressure is the static pressure a gas retains when brought to rest isentropically from Mach number *M*.

or, assuming an isentropic process, the stagnation pressure can be calculated from the ratio of stagnation temperature to static temperature:

where:

is the stagnation pressure

is the static pressure

is the stagnation temperature

is the static temperature

is the ratio of specific heats

The above derivation holds only for the case when the gas is assumed to be calorically perfect (specific heats and the ratio of the specific heats are assumed to be constant with temperature).

## See also

- Hydraulic ram
- Stagnation temperature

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
Text from Wikipedia, "Stagnation pressure", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1383306914), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
