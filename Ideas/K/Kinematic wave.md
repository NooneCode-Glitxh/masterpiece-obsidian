---
type: idea
words: 267
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1345808573"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-03-28
made: build.py
aliases:
  - "Kinematic wave"
---

# Kinematic wave

In gravity and pressure driven fluid dynamical and geophysical mass flows such as ocean waves, avalanches, debris flows, mud flows, flash floods, etc., **kinematic waves** are important mathematical tools to understand the basic features of the associated wave phenomena.

These waves are also applied to model the motion of highway traffic flows.

In these flows, mass and momentum equations can be combined to yield a kinematic wave equation. Depending on the flow configurations, the kinematic wave can be linear or non-linear, which depends on whether the wave phase speed is a constant or a variable. A kinematic wave can be described by a simple partial differential equation with a single unknown field variable (e.g., the flow or wave height, ) in terms of the two independent variables, namely the time and the space with some parameters (coefficients) containing information about the physics and geometry of the flow. In general, the wave can be advecting and diffusing. However, in simple situations, the kinematic wave is mainly advecting.

## Kinematic wave for debris flow

Non-linear kinematic wave for debris flow can be written as follows with complex non-linear coefficients:

where is the debris flow height, is the time, is the downstream channel position, is the pressure gradient and the depth dependent nonlinear variable wave speed, and is a flow height and pressure gradient dependent variable diffusion term.

This equation can also be written in the conservative form:

where is the generalized flux that depends on several physical and geometrical parameters of the flow, flow height and the hydraulic pressure gradient. For , this equation reduces to the Burgers' equation.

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
Text from Wikipedia, "Kinematic wave", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1345808573), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
