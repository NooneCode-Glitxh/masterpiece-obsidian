---
type: idea
words: 243
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1392198503"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-18
made: build.py
aliases:
  - "Craik–Leibovich vortex force"
---

# Craik–Leibovich vortex force

In [[Fluid dynamics|fluid dynamics]], the **Craik–Leibovich (CL) vortex force** describes a forcing of the mean flow through [[Wave–current interaction|wave–current interaction]], specifically between the [[Stokes drift]] velocity and the mean-flow [[Vorticity|vorticity]]. The CL vortex force is used to explain the generation of Langmuir circulations by an instability mechanism. The CL vortex-force mechanism was derived and studied by Sidney Leibovich and Alex D. D. Craik in the 1970s and 80s, in their studies of Langmuir circulations (discovered by Irving Langmuir in the 1930s).

## Description

The CL vortex force is

with the ([[Lagrangian and Eulerian specification of the flow field|Lagrangian]]) Stokes drift [[Flow velocity|velocity]] and vorticity (i.e. the curl of the [[Lagrangian and Eulerian specification of the flow field|Eulerian]] mean-flow velocity ). Further is the fluid density and is the curl operator.

The CL vortex force finds its origins in the appearance of the Stokes drift in the convective acceleration terms in the mean momentum equation of the Euler equations or Navier–Stokes equations. For constant density, the momentum equation (divided by the density ) is:

with
- (a): temporal acceleration
- (b): convective acceleration
- (c): Coriolis force due to the angular velocity of the Earth's rotation
- (d): [[Coriolis–Stokes force]]
- (e): gradient of the augmented pressure
- (f): Craik–Leibovich vortex force
- (g): viscous force due to the kinematic viscosity

The CL vortex force can be obtained by several means. Originally, Craik and Leibovich used perturbation theory. An easy way to derive it is through the generalized Lagrangian mean theory. It can also be derived through a Hamiltonian mechanics description.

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
Text from Wikipedia, "Craik–Leibovich vortex force", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392198503), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
