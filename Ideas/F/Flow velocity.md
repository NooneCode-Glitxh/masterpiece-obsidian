---
type: idea
words: 426
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1310854303"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-09-11
made: build.py
aliases:
  - "Flow velocity"
---

# Flow velocity

In continuum mechanics the **flow velocity** in [[Fluid dynamics|fluid dynamics]], also **macroscopic velocity** in statistical mechanics, or **drift velocity** in electromagnetism, is a vector field used to mathematically describe the motion of a continuum. The length of the flow velocity vector is scalar, the ***flow speed***.

It is also called **velocity field**; when evaluated along a line, it is called a **velocity profile** (as in, e.g., law of the wall).

## Definition

The flow velocity ***u*** of a fluid is a vector field

which gives the velocity of an *[[Fluid parcel|element of fluid]]* at a position and time

The flow speed *q* is the length of the flow velocity vector

and is a scalar field.

## Uses

The flow velocity of a fluid effectively describes everything about the motion of a fluid. Many physical properties of a fluid can be expressed mathematically in terms of the flow velocity. Some common examples follow:

### Steady flow

The flow of a fluid is said to be *steady* if does not vary with time. That is if

### Incompressible flow

If a fluid is incompressible the divergence of is zero:

That is, if is a solenoidal vector field.

### Irrotational flow

A flow is *irrotational* if the curl of is zero:

That is, if is an irrotational vector field.

A flow in a simply-connected domain which is irrotational can be described as a potential flow, through the use of a velocity potential with If the flow is both irrotational and incompressible, the Laplacian of the velocity potential must be zero:

### Vorticity

The *vorticity*, , of a flow can be defined in terms of its flow velocity by

If the vorticity is zero, the flow is irrotational.

## The velocity potential

If an irrotational flow occupies a simply-connected fluid region then there exists a scalar field such that

The scalar field is called the velocity potential for the flow. (See Irrotational vector field.)

## Bulk velocity

In many engineering applications the local flow velocity vector field is not known in every point and the only accessible velocity is the **bulk velocity** or **average flow velocity** (with the usual dimension of length per time), defined as the quotient between the volume flow rate (with dimension of cubed length per time) and the cross sectional area (with dimension of square length):

.

## See also

- Displacement field (mechanics)
- Drift velocity
- Enstrophy
- Group velocity
- Particle velocity
- Pitot tube
- Pressure gradient
- Strain rate
- Strain-rate tensor
- [[Stream function]]
- Velocity potential
- [[Vorticity]]
- Wind velocity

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

- Supersonic Flow and Shock Waves, Springer-Verlag New York Inc: <https://archive.org/details/supersonicflowsh0000cour/page/24>

---
Text from Wikipedia, "Flow velocity", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1310854303), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
