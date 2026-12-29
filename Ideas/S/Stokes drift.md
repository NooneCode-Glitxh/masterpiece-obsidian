---
type: idea
words: 1045
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1392198533"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-18
made: build.py
aliases:
  - "Stokes drift"
image: "https://upload.wikimedia.org/wikipedia/commons/4/4a/Deep_water_wave.gif"
---

# Stokes drift

![Stokes drift|360](https://upload.wikimedia.org/wikipedia/commons/4/4a/Deep_water_wave.gif)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Deep_water_wave.gif)*

For a pure wave motion in [[Fluid dynamics|fluid dynamics]], the **Stokes drift velocity** is the average velocity when following a specific [[Fluid|fluid]] parcel as it travels with the fluid flow. For instance, a particle floating at the free surface of water waves, experiences a net Stokes drift velocity in the direction of wave propagation.

More generally, the Stokes drift velocity is the difference between the average Lagrangian [[Flow velocity|flow velocity]] of a fluid parcel, and the average Eulerian [[Flow velocity|flow velocity]] of the [[Fluid|fluid]] at a fixed position. This nonlinear phenomenon is named after George Gabriel Stokes, who derived expressions for this drift in his 1847 study of water waves.

The **Stokes drift** is the difference in end positions, after a predefined amount of time (usually one wave period), as derived from a description in the Lagrangian and Eulerian coordinates. The end position in the Lagrangian description is obtained by following a specific fluid parcel during the time interval. The corresponding end position in the Eulerian description is obtained by integrating the [[Flow velocity|flow velocity]] at a fixed position—equal to the initial position in the Lagrangian description—during the same time interval.

The Stokes drift velocity equals the Stokes drift divided by the considered time interval.

Often, the Stokes drift velocity is loosely referred to as Stokes drift.

Stokes drift may occur in all instances of oscillatory flow which are inhomogeneous in space. For instance in water waves, tides and atmospheric waves.

In the Lagrangian description, fluid parcels may drift far from their initial positions. As a result, the unambiguous definition of an average Lagrangian velocity and Stokes drift velocity, which can be attributed to a certain fixed position, is by no means a trivial task. However, such an unambiguous description is provided by the *Generalized Lagrangian Mean* (GLM) theory of Andrews and McIntyre in 1978.

The Stokes drift is important for the mass transfer of various kinds of material and organisms by oscillatory flows. It plays a crucial role in the generation of Langmuir circulations.

For nonlinear and periodic water waves, accurate results on the Stokes drift have been computed and tabulated.

## Mathematical description

The Lagrangian motion of a fluid parcel with position vector *x = **ξ**(**α**, t)* in the Eulerian coordinates is given by

where

∂***ξ***/∂*t* is the partial derivative of ***ξ***(***α***, *t*) with respect to *t*,

***ξ***(***α***, *t*) is the Lagrangian position vector of a fluid parcel,

**u**(**x**, *t*) is the Eulerian velocity,

**x** is the position vector in the [[Lagrangian and Eulerian specification of the flow field|Eulerian coordinate system]],

***α*** is the position vector in the [[Lagrangian and Eulerian specification of the flow field|Lagrangian coordinate system]],

*t* is time.

Often, the Lagrangian coordinates ***α*** are chosen to coincide with the Eulerian coordinates **x** at the initial time *t* = *t*0:

If the average value of a quantity is denoted by an overbar, then the average Eulerian velocity vector **ū**E and average Lagrangian velocity vector **ū**L are

Different definitions of the average may be used, depending on the subject of study (see ergodic theory):
- time average,
- space average,
- ensemble average,
- phase average.

The Stokes drift velocity **ū**S is defined as the difference between the average Eulerian velocity and the average Lagrangian velocity:

In many situations, the mapping of average quantities from some Eulerian position **x** to a corresponding Lagrangian position ***α*** forms a problem. Since a fluid parcel with label ***α*** traverses along a path of many different Eulerian positions **x**, it is not possible to assign ***α*** to a unique **x**.

A mathematically sound basis for an unambiguous mapping between average Lagrangian and Eulerian quantities is provided by the theory of the generalized Lagrangian mean (GLM) by Andrews and McIntyre (1978).

## Example: A one-dimensional compressible flow

For the Eulerian velocity as a monochromatic wave of any nature in a continuous medium: one readily obtains by the perturbation theory – with as a small parameter – for the particle position :

Here the last term describes the Stokes drift velocity

## Example: Deep water waves

The Stokes drift was formulated for water waves by George Gabriel Stokes in 1847. For simplicity, the case of infinitely deep water is considered, with linear wave propagation of a sinusoidal wave on the free surface of a fluid layer:

where

*η* is the elevation of the free surface in the *z* direction (meters),

*a* is the wave amplitude (meters),

*k* is the wave number: *k* = 2*π*/*λ* (radians per meter),

*ω* is the angular frequency: *ω* = 2*π*/*T* (radians per second),

*x* is the horizontal coordinate and the wave propagation direction (meters),

*z* is the vertical coordinate, with the positive *z* direction pointing out of the fluid layer (meters),

*λ* is the wavelength (meters),

*T* is the wave period (seconds).

As derived below, the horizontal component *ū*S(*z*) of the Stokes drift velocity for deep-water waves is approximately:

As can be seen, the Stokes drift velocity *ū*S is a nonlinear quantity in terms of the wave amplitude *a*. Further, the Stokes drift velocity decays exponentially with depth: at a depth of a quarter wavelength, *z* = −*λ*/4, it is about 4% of its value at the mean free surface, *z* = 0.

### Derivation

It is assumed that the waves are of infinitesimal amplitude and the free surface oscillates around the mean level *z* = 0. The waves propagate under the action of gravity, with a acceleration vector by gravity (pointing downward in the negative *z* direction). Further the fluid is assumed to be inviscid and incompressible, with a constant mass density. The fluid flow is irrotational. At infinite depth, the fluid is taken to be at rest.

Now the flow may be represented by a velocity potential *φ*, satisfying the Laplace equation and

In order to have non-trivial solutions for this eigenvalue problem, the wavelength and wave period may not be chosen arbitrarily, but must satisfy the deep-water [[Dispersion (water waves)|dispersion]] relation:

with *g* the acceleration by gravity in (m/s2). Within the framework of linear theory, the horizontal and vertical components, *ξx* and *ξz* respectively, of the Lagrangian position ***ξ*** are

The horizontal component *ū*S of the Stokes drift velocity is estimated by using a Taylor expansion around **x** of the Eulerian horizontal velocity component *ux* = ∂*ξx* / ∂*t* at the position ***ξ***:

## See also

- [[Coriolis–Stokes force]]
- Darwin drift
- Lagrangian and Eulerian coordinates
- [[Material derivative]]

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
Text from Wikipedia, "Stokes drift", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392198533), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
