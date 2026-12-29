---
type: idea
words: 540
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1323192083"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-20
made: build.py
aliases:
  - "Dynamic pressure"
---

# Dynamic pressure

In [[Fluid dynamics|fluid dynamics]], **dynamic pressure** (denoted by or and sometimes called **velocity pressure**) is the quantity defined by:

where (in SI units):
- is the dynamic pressure in pascals (i.e., N/m2),
- (Greek letter rho) is the fluid mass density (e.g. in kg/m3), and
- is the flow speed in m/s.

It can be thought of as the fluid's kinetic energy per unit volume.

For incompressible flow, the dynamic pressure of a fluid is the difference between its total pressure and [[Static pressure|static pressure]]. From Bernoulli's law, dynamic pressure is given by

where and are the total and static pressures, respectively.

## Physical meaning

Dynamic pressure is the kinetic energy per unit volume of a fluid. Dynamic pressure is one of the terms of Bernoulli's equation, which can be derived from the conservation of energy for a fluid in motion.

At a stagnation point the dynamic pressure is equal to the difference between the [[Stagnation pressure|stagnation pressure]] and the [[Static pressure|static pressure]], so the dynamic pressure in a flow field can be measured at a stagnation point.

Another important aspect of dynamic pressure is that, as dimensional analysis shows, the aerodynamic stress (i.e. stress within a structure subject to aerodynamic forces) experienced by an aircraft travelling at speed is proportional to the air density and square of , i.e. proportional to . Therefore, by looking at the variation of during flight, it is possible to determine how the stress will vary and in particular when it will reach its maximum value. The point of maximum aerodynamic load is often referred to as *max q* and it is a critical parameter in many applications, such as launch vehicles.

Dynamic pressure can also appear as a term in the incompressible Navier-Stokes equation which may be written:

By a vector calculus identity 

so that for incompressible, irrotational flow , the second term on the left in the Navier-Stokes equation is just the gradient of the dynamic pressure. In hydraulics, the term is known as the hydraulic velocity head (hv) so that the dynamic pressure is equal to .

## Uses

The dynamic pressure, along with the static pressure and the pressure due to elevation, is used in Bernoulli's principle as an energy balance on a closed system. The three terms are used to define the state of a closed system of an incompressible, constant-density fluid.

When the dynamic pressure is divided by the product of fluid density and acceleration due to gravity, g, the result is called velocity head, which is used in head equations like the one used for pressure head and hydraulic head. In a venturi flow meter, the *differential pressure head* can be used to calculate the *differential velocity head*, which are equivalent in the adjacent picture. An alternative to *velocity head* is *dynamic head*.

## Compressible flow

Many authors define *dynamic pressure* only for incompressible flows. (For compressible flows, these authors use the concept of impact pressure.) However, the definition of *dynamic pressure* can be extended to include compressible flows.

For compressible flow the isentropic relations can be used (also valid for incompressible flow):

Where:

## See also

- Pressure
- Pressure head
- Hydraulic head
- Total dynamic head
- Drag, lift and pitching moment coefficients
- Derivations of Bernoulli equation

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
Text from Wikipedia, "Dynamic pressure", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1323192083), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
