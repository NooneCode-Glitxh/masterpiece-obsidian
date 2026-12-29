---
type: idea
words: 489
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1333876783"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-01-20
made: build.py
aliases:
  - "Stokes stream function"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ae/Stokes_sphere.svg/500px-Stokes_sphere.svg.png"
---

# Stokes stream function

![Stokes stream function|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ae/Stokes_sphere.svg/500px-Stokes_sphere.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stokes_sphere.svg)*

In [[Fluid dynamics|fluid dynamics]], the **Stokes stream function** is used to describe the streamlines and [[Flow velocity|flow velocity]] in a three-dimensional incompressible flow with axisymmetry. A surface with a constant value of the Stokes stream function encloses a streamtube, everywhere tangential to the flow velocity vectors. Further, the volume flux within this streamtube is constant, and all the streamlines of the flow are located on this surface. The velocity field associated with the Stokes stream function is solenoidal—it has zero divergence. This stream function is named in honor of George Gabriel Stokes.

## Cylindrical coordinates

Consider a cylindrical coordinate system ( *ρ* , *φ* , *z* ), with the *z*–axis the line around which the incompressible flow is axisymmetrical, *φ* the azimuthal angle and *ρ* the distance to the *z*–axis. Then the flow velocity components *uρ* and *uz* can be expressed in terms of the Stokes stream function by:

The azimuthal velocity component *uφ* does not depend on the stream function. Due to the axisymmetry, all three velocity components ( *uρ* , *uφ* , *uz* ) only depend on *ρ* and *z* and not on the azimuth *φ*.

The volume flux, through the surface bounded by a constant value *ψ* of the Stokes stream function, is equal to *2π ψ*.

## Spherical coordinates

In spherical coordinates ( *r* , *θ* , *φ* ), *r* is the radial distance from the origin, *θ* is the zenith angle and *φ* is the azimuthal angle. In axisymmetric flow, with *θ* = 0 the rotational symmetry axis, the quantities describing the flow are again independent of the azimuth *φ*. The flow velocity components *ur* and *uθ* are related to the Stokes stream function through:

Again, the azimuthal velocity component *uφ* is not a function of the Stokes stream function *ψ*. The volume flux through a stream tube, bounded by a surface of constant *ψ*, equals *2π ψ*, as before.

### Vorticity

The [[Vorticity|vorticity]] is defined as:

, where

with the unit vector in the –direction.

As a result, from the calculation the vorticity vector is found to be equal to:

### Comparison with cylindrical

The cylindrical and spherical coordinate systems are related through

and

## Alternative definition with opposite sign

As explained in the general [[Stream function|stream function]] article, definitions using an opposite sign convention – for the relationship between the Stokes stream function and flow velocity – are also in use.

## Zero divergence

In cylindrical coordinates, the divergence of the velocity field **u** becomes:

as expected for an incompressible flow.

And in spherical coordinates:

## Streamlines as curves of constant stream function

From calculus it is known that the gradient vector is normal to the curve (see e.g. Level set#Level sets versus the gradient). If it is shown that everywhere using the formula for in terms of then this proves that level curves of are streamlines.

Cylindrical coordinates:

In cylindrical coordinates,

.

and

So that

Spherical coordinates:

And in spherical coordinates

and

So that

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
Text from Wikipedia, "Stokes stream function", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1333876783), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
