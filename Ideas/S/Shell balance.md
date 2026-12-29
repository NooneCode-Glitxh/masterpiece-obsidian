---
type: idea
words: 535
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1390351098"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-09
made: build.py
aliases:
  - "Shell balance"
---

# Shell balance

In fluid mechanics, a **shell balance** can be used to determine the velocity profile of a moving fluid, i.e., how fluid velocity changes with position across a flow cross section.

A "shell" is a differential element of the flow. By looking at the momentum and forces on one small portion, it is possible to integrate over the flow to see the larger picture of the flow as a whole. The balance is determining what goes into and out of the shell. Momentum is created within the shell through fluid entering and leaving the shell and by shear stress. In addition, there are pressure and gravitational forces on the shell. From this, it is possible to find a velocity for any point across the flow.

## Applications

Shell balances can be used in many situations. For example, flow in a pipe, the flow of multiple fluids around each other, or flow due to pressure difference. Although terms in the shell balance and boundary conditions will change, the basic set up and process is the same.

## Requirements for shell balance calculations

The fluid must exhibit:

- Laminar flow
- No bends or curves
- Steady state
- Two boundary conditions

Boundary Conditions are used to find constants of integration.

- [[Fluid]] - Solid Boundary: [[No-slip condition]], the velocity of a liquid at a solid is equal to the velocity of the solid.
- Liquid - Gas Boundary: Shear stress = 0.
- Liquid - Liquid Boundary: Equal velocity and shear stress on both liquids.

## Performing shell balances

A fluid is flowing between and in contact with two horizontal surfaces of contact area A. A differential shell of height Δy is utilized (see diagram below).

The top surface is moving at velocity U and the bottom surface is stationary.

- Density of fluid = ρ
- Viscosity of fluid = μ
- Velocity in x direction = , shown by the diagonal line above. This is what a shell balance is solving for.

### Conservation of momentum

- (Rate of momentum in) - (rate of momentum out) + (sum of all forces) = 0

To perform a shell balance, follow the following basic steps:

1. Find momentum from shear stress.(Momentum from Shear Stress Into System) - (Momentum from Shear Stress Out of System). Momentum from Shear Stress goes into the shell at *y* and leaves the system at *y* + Δ*y*. Shear stress = *τ**'yx*, area = *A*, momentum = *τ**'yx**A*.
1. Find momentum from the flow. Momentum flows into the system at *x* = 0 and out at *x* = *L*. The flow is steady state. Therefore, the momentum flow at *x* = 0 is equal to the moment of flow at *x* = *L*. Therefore, these cancel out.
1. Find gravity force on the shell.
1. Find pressure forces.
1. Plug into conservation of momentum and solve for *τ**yx*.
1. Apply Newton's law of viscosity for a [[Newtonian fluid]]*τ**'yx* = -*μ*(*dV**'x*/*dy*).
1. Integrate to find the equation for velocity and use Boundary Conditions to find constants of integration.

Boundary 1: Top Surface: y = 0 and Vx = U

Boundary 2: Bottom Surface: y = D and Vx = 0

## Resources

-

-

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
Text from Wikipedia, "Shell balance", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390351098), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
