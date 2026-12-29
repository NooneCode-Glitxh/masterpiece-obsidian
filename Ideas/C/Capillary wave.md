---
type: idea
words: 1402
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1390776468"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-10
made: build.py
aliases:
  - "Capillary wave"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/2006-01-14_Surface_waves.jpg/500px-2006-01-14_Surface_waves.jpg"
---

# Capillary wave

![Capillary wave|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/2006-01-14_Surface_waves.jpg/500px-2006-01-14_Surface_waves.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:2006-01-14_Surface_waves.jpg)*

A **capillary wave** is a wave traveling along the phase boundary of a fluid, whose dynamics and phase velocity are dominated by the effects of surface tension.

Capillary waves are common in nature, and are often referred to as **ripples**. The wavelength of capillary waves on water is typically less than a few centimeters, with a phase speed in excess of 0.2–0.3 meter per second.

A longer wavelength on a fluid interface will result in **gravity–capillary waves** which are influenced by both the effects of surface tension and gravity, as well as by fluid inertia. Ordinary [[Gravity wave|gravity wave]]s have a still longer wavelength.

Light breezes upon the surface of water which stir up such small ripples are also sometimes referred to as "cat's paws". On the open ocean, much larger [[Wind wave|ocean surface waves]] ([[Wind wave|seas]] and swells) may result from coalescence of smaller wind-caused ripple-waves.

## Dispersion relation

The dispersion relation describes the relationship between wavelength and frequency in waves. Distinction can be made between pure capillary waves – fully dominated by the effects of surface tension – and gravity–capillary waves which are also affected by gravity.

### Capillary waves, proper

The dispersion relation for capillary waves is

where is the angular frequency, the surface tension, the density of the

heavier fluid, the density of the lighter fluid, and the wavenumber. The wavelength is

For the boundary between fluid and vacuum (free surface), the dispersion relation reduces to

### Gravity–capillary waves

When capillary waves are also affected substantially by gravity, they are called gravity–capillary waves. Their dispersion relation reads, for waves on the interface between two fluids of infinite depth:

where is the acceleration due to gravity, and are the densities of the two fluids . The factor in the first term is the Atwood number.

#### Gravity wave regime

For large wavelengths (small ), only the first term is relevant, and one has [[Gravity wave|gravity wave]]s.

In this limit, the waves have a group velocity half the phase velocity: following a single wave's crest in a group one can see the wave appearing at the back of the group, growing and finally disappearing at the front of the group.

#### Capillary wave regime

Shorter (large ) waves (e.g. 2 mm for the water–air interface), which are proper capillary waves, do the opposite: an individual wave appears at the front of the group, grows when moving towards the group center and finally disappears at the back of the group. Phase velocity is two thirds of group velocity in this limit.

#### Phase velocity minimum

Between these two limits is a point at which the dispersion caused by gravity cancels out the dispersion due to the capillary effect. At a certain wavelength, the group velocity equals the phase velocity, and there is no dispersion. At precisely this same wavelength, the phase velocity of gravity–capillary waves as a function of wavelength (or wave number) has a minimum. Waves with wavelengths much smaller than this critical wavelength are dominated by surface tension, and much above by gravity. The value of this wavelength and the associated minimum phase speed are

For the air–water interface, is found to be 1.7 cm, and is 0.23 m/s.

If one drops a small stone or droplet into liquid, the waves then propagate outside an expanding circle of fluid at rest; this circle is a caustic which corresponds to the minimal group velocity.

#### Derivation

As Richard Feynman put it, "[water waves] that are easily seen by everyone and which are usually used as an example of waves in elementary courses [...] are the worst possible example [...]; they have all the complications that waves can have". The derivation of the general dispersion relation is therefore quite involved.

There are three contributions to the energy: due to gravity, to surface tension, and to hydrodynamics. The first two are potential energies and are responsible for the two terms inside the parenthesis, as is clear from the appearance of and . For gravity, an assumption is made of the density of the fluids being constant (i.e., incompressibility), and likewise (waves are not high enough for gravitation to change appreciably). For surface tension, the deviations from planarity (as measured by derivatives of the surface) are supposed to be small. For common waves both approximations are good enough.

The third contribution involves the kinetic energies of the fluids. It is the most complicated and calls for a hydrodynamic framework. Incompressibility is again involved (which is satisfied if the speed of the waves is much less than the speed of sound in the media), together with the flow being irrotational – the flow is then potential. These are typically also good approximations for common situations.

The resulting equation for the potential (which is Laplace equation) can be solved with the proper boundary conditions. On one hand, the velocity must vanish well below the surface (in the "deep water" case, which is the one we consider, otherwise a more involved result is obtained, see Ocean surface waves). On the other, its vertical component must match the motion of the surface. This contribution ends up being responsible for the extra outside the parenthesis, which causes *all* regimes to be dispersive, both at low values of and high ones (except around the one value at which the two dispersions cancel out).

Consider two fluid domains, separated by an interface with surface tension. The mean interface position is horizontal. It separates the upper from the lower fluid, both having a different constant mass densities: for the lower domain, and for the upper. The fluid is assumed to be inviscid and incompressible, and the flow is assumed to be irrotational. Then the flows are potential, and the velocity in the lower and upper layer can be obtained from and respectively. Here and are velocity potentials.

Three contributions to the energy are involved: the potential energy due to gravity, the potential energy due to the surface tension, and the kinetic energy of the flow. The part due to gravity is the simplest: integrating the potential energy density due to gravity, (or ) from a reference height to the position of the surface, :

assuming that the mean interface position is at .

An increase in area of the surface causes a proportional increase of energy due to surface tension:

where the first equality is the area in this (Monge's) representation, and the second applies for small values of the derivatives (surfaces not too rough).

The last contribution involves the kinetic energy of the fluid:

assumung that the fluid is incompressible and its flow is irrotational (often, sensible approximations). As a result, both and must satisfy the Laplace equation:

These equations can be solved with the proper boundary conditions: and must vanish well away from the surface (in the "deep water" case, which is the one we consider).

Using Green's identity and assuming the deviations of the surface elevation to be small (so the *z* integrations may be approximated by integrating up to instead of ), the kinetic energy can be written as

To find the dispersion relation, it is sufficient to consider a sinusoidal wave on the interface, propagating in the *x* direction:

with amplitude and wave phase . The kinematic boundary condition at the interface, relating the potentials to the interface motion, is that the vertical velocity components must match the motion of the surface :

To tackle the problem of finding the potentials, one may try separation of variables, when both fields can be expressed as

Then the contributions to the wave energy, horizontally integrated over one wavelength in the *x* direction and over a unit width in the *y* direction, become

The dispersion relation can now be obtained from the Lagrangian , with the sum of the potential energies by gravity and surface tension :

For sinusoidal waves and linear wave theory, the phase-averaged Lagrangian is always of the form , so that variation with respect to the only free parameter gives the dispersion relation . In our case is just the expression in the square brackets, so that the dispersion relation is

the same as above.

As a result, the average wave energy per unit horizontal area is

As usual for linear wave motions, the potential and kinetic energy are equal (*equipartition* holds): .

## See also

- Capillary action
- [[Dispersion (water waves)]]
- Ocean surface wave
- Thermal capillary wave
- Two-phase flow
- Wave-formed ripple

## Gallery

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

- On progressive waves: <https://zenodo.org/record/1447762>

---
Text from Wikipedia, "Capillary wave", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390776468), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
