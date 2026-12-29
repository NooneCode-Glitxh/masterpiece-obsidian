---
type: idea
words: 3579
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1392750528"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-21
made: build.py
aliases:
  - "Airy wave theory"
---

# Airy wave theory

In [[Fluid dynamics|fluid dynamics]], **Airy wave theory** (often referred to as **linear wave theory**) gives a linearised description of the propagation of [[Gravity wave|gravity wave]]s on the surface of a homogeneous [[Fluid|fluid]] layer. The theory assumes that the fluid layer has a uniform mean depth, and that the fluid flow is inviscid, incompressible and irrotational. This theory was first published, in correct form, by George Biddell Airy in the 19th century.

Airy wave theory is often applied in ocean engineering and coastal engineering for the modelling of random [[Sea state|sea state]]s – giving a description of the wave kinematics and dynamics of high-enough accuracy for many purposes. Further, several second-order nonlinear properties of surface gravity waves, and their propagation, can be estimated from its results. Airy wave theory is also a good approximation for [[Tsunami|tsunami]] waves in the ocean, before they steepen near the coast.

This linear theory is often used to get a quick and rough estimate of wave characteristics and their effects. This approximation is accurate for small ratios of the [[Wave height|wave height]] to water depth (for waves in shallow water), and wave height to wavelength (for waves in deep water).

## Description

Airy wave theory uses a potential flow (or velocity potential) approach to describe the motion of gravity waves on a fluid surface. The use of (inviscid and irrotational) potential flow in water waves is remarkably successful, given its failure to describe many other fluid flows where it is often essential to take viscosity, [[Vorticity|vorticity]], [[Ideas/T/Turbulence|turbulence]] or flow separation into account. This is due to the fact that for the oscillatory part of the fluid motion, wave-induced vorticity is restricted to some thin oscillatory Stokes boundary layers at the boundaries of the fluid domain.

Airy wave theory is often used in ocean engineering and coastal engineering. Especially for random waves, sometimes called [[Wave turbulence|wave turbulence]], the evolution of the wave statistics – including the wave spectrum – is predicted well over not too long distances (in terms of wavelengths) and in not too shallow water. Diffraction is one of the wave effects which can be described with Airy wave theory. Further, by using the WKBJ approximation, [[Wave shoaling|wave shoaling]] and refraction can be predicted.

Earlier attempts to describe surface gravity waves using potential flow were made by, among others, Laplace, Poisson, Cauchy and Kelland. But Airy was the first to publish the correct derivation and formulation in 1841. Soon after, in 1847, the linear theory of Airy was extended by Stokes for non-linear wave motion – known as [[Stokes wave|Stokes' wave theory]] – correct up to third order in the wave steepness. Even before Airy's linear theory, Gerstner derived a nonlinear [[Trochoidal wave|trochoidal wave]] theory in 1802, which however is not irrotational.

Airy wave theory is a linear theory for the propagation of waves on the surface of a potential flow and above a horizontal bottom. The free surface elevation of one wave component is sinusoidal, as a function of horizontal position and time :

where
- is the wave amplitude in metres,
- is the cosine function,
- is the angular wavenumber in radians per metre, related to the wavelength by ,
- is the angular frequency in radians per second, related to the period and frequency by .

The waves propagate along the water surface with the phase speed :

The angular wavenumber and frequency are not independent parameters (and thus also wavelength and period are not independent), but are coupled. Surface gravity waves on a fluid are [[Dispersion (water waves)|dispersive]] waves – exhibiting frequency dispersion – meaning that each wavenumber has its own frequency and phase speed.

Note that in engineering the [[Wave height|wave height]] – the difference in elevation between crest and trough – is often used:

valid in the present case of linear periodic waves.

Underneath the surface, there is a fluid motion associated with the free surface motion. While the surface elevation shows a propagating wave, the fluid particles are in an orbital motion. Within the framework of Airy wave theory, the orbits are closed curves: circles in deep water and ellipses in finite depth—with the circles dying out before reaching the bottom of the fluid layer, and the ellipses becoming flatter near the bottom of the fluid layer. So while the wave propagates, the fluid particles just orbit (oscillate) around their average position. With the propagating wave motion, the fluid particles transfer energy in the wave propagation direction, without having a mean velocity. The diameter of the orbits reduces with depth below the free surface. In deep water, the orbit's diameter is reduced to 4% of its free-surface value at a depth of half a wavelength.

In a similar fashion, there is also a pressure oscillation underneath the free surface, with wave-induced pressure oscillations reducing with depth below the free surface – in the same way as for the orbital motion of fluid parcels.

## Mathematical formulation of the wave motion

### Flow problem formulation

The waves propagate in the horizontal direction, with coordinate , and a fluid domain bound above by a free surface at , with the vertical coordinate (positive in the upward direction) and being time. The level corresponds with the mean surface elevation. The impermeable bed underneath the fluid layer is at . Further, the flow is assumed to be incompressible and irrotational – a good approximation of the flow in the fluid interior for waves on a liquid surface – and potential theory can be used to describe the flow. The velocity potential is related to the [[Flow velocity|flow velocity]] components and in the horizontal and vertical directions by:

Then, due to the continuity equation for an incompressible flow, the potential has to satisfy the Laplace equation:

Boundary conditions are needed at the bed and the free surface in order to close the system of equations. For their formulation within the framework of linear theory, it is necessary to specify what the base state (or zeroth-order solution) of the flow is. Here, we assume the base state is rest, implying the mean flow velocities are zero.

The bed being impermeable, leads to the kinematic bed boundary-condition:

In case of deep water – by which is meant infinite water depth, from a mathematical point of view – the flow velocities have to go to zero in the limit as the vertical coordinate goes to minus infinity: .

At the free surface, for infinitesimal waves, the vertical motion of the flow has to be equal to the vertical velocity of the free surface. This leads to the kinematic free-surface boundary-condition:

If the free surface elevation was a known function, this would be enough to solve the flow problem. However, the surface elevation is an extra unknown, for which an additional boundary condition is needed. This is provided by Bernoulli's equation for an unsteady potential flow. The pressure above the free surface is assumed to be constant. This constant pressure is taken equal to zero, without loss of generality, since the level of such a constant pressure does not alter the flow. After linearisation, this gives the dynamic free-surface boundary condition:

Because this is a linear theory, in both free-surface boundary conditions – the kinematic and the dynamic one, equations and – the value of and at the fixed mean level is used.

### Solution for a progressive monochromatic wave

For a propagating wave of a single frequency – a monochromatic wave – the surface elevation is of the form:

The associated velocity potential, satisfying the Laplace equation (1) in the fluid interior, as well as the kinematic boundary conditions at the free surface (2), and bed (3), is:

with and the hyperbolic sine and hyperbolic cosine function, respectively. But and also have to satisfy the dynamic boundary condition, which results in non-trivial (non-zero) values for the wave amplitude only if the linear [[Dispersion (water waves)|dispersion relation]] is satisfied:

with the hyperbolic tangent. So angular frequency and wavenumber – or equivalently period and wavelength – cannot be chosen independently, but are related. This means that wave propagation at a fluid surface is an eigenproblem. When and satisfy the dispersion relation, the wave amplitude can be chosen freely (but small enough for Airy wave theory to be a valid approximation).

### Table of wave quantities

In the table below, several flow quantities and parameters according to Airy wave theory are given. The given quantities are for a bit more general situation as for the solution given above. Firstly, the waves may propagate in an arbitrary horizontal direction in the plane. The wavenumber vector is , and is perpendicular to the cams of the wave crests. Secondly, allowance is made for a mean flow velocity , in the horizontal direction and uniform over (independent of) depth . This introduces a Doppler shift in the dispersion relations. At an Earth-fixed location, the *observed angular frequency* (or *absolute angular frequency*) is . On the other hand, in a frame of reference moving with the mean velocity (so the mean velocity as observed from this reference frame is zero), the angular frequency is different. It is called the *intrinsic angular frequency* (or *relative angular frequency*), denoted . So in pure wave motion, with , both frequencies and are equal. The wave number (and wavelength ) are independent of the frame of reference, and have no Doppler shift (for monochromatic waves).

The table only gives the oscillatory parts of flow quantities – velocities, particle excursions and pressure – and not their mean value or drift.

The oscillatory particle excursions and are the time integrals of the oscillatory flow velocities and respectively.

Water depth is classified into three regimes:

- **deep water** – for a water depth larger than half the wavelength, , the phase speed of the waves is hardly influenced by depth (this is the case for most wind waves on the sea and ocean surface),
- **shallow water** – for a water depth smaller than 5% of the wavelength, , the phase speed of the waves is only dependent on water depth, and no longer a function of period or wavelength; and
- **intermediate depth** – all other cases, , where both water depth and period (or wavelength) have a significant influence on the solution of Airy wave theory.

In the limiting cases of deep and shallow water, simplifying approximations to the solution can be made. While for intermediate depth, the full formulations have to be used.

## Surface tension effects

Due to surface tension, the dispersion relation changes to:

with the surface tension in newtons per metre. All above equations for linear waves remain the same, if the gravitational acceleration is replaced by

As a result of surface tension, the waves propagate faster. Surface tension only has influence for short waves, with wavelengths less than a few decimeters in case of a water–air interface. For very short wavelengths – 2 mm or less, in case of the interface between air and water – gravity effects are negligible. Note that surface tension can be altered by surfactants.

The group velocity of capillary waves – dominated by surface tension effects – is greater than the phase velocity . This is opposite to the situation of surface gravity waves (with surface tension negligible compared to the effects of gravity) where the phase velocity exceeds the group velocity.

## Interfacial waves

Surface waves are a special case of interfacial waves, on the interface between two fluids of different density.

### Two layers of infinite depth

Consider two fluids separated by an interface, and without further boundaries. Then their dispersion relation is given through

where and are the densities of the two fluids, below and above the interface, respectively. Further *γ* is the surface tension on the interface.

For interfacial waves to exist, the lower layer has to be heavier than the upper one, . Otherwise, the interface is unstable and a Rayleigh–Taylor instability develops.

### Two layers between horizontal rigid planes

For two homogeneous layers of fluids, of mean thickness below the interface and above – under the action of gravity and bounded above and below by horizontal rigid walls – the dispersion relationship for gravity waves is provided by:

where again and are the densities below and above the interface, while is the hyperbolic cotangent function. For the case is zero this reduces to the dispersion relation of surface gravity waves on water of finite depth .

### Two layers bounded above by a free surface

In this case the dispersion relation allows for two modes: a barotropic mode where the free surface amplitude is large compared with the amplitude of the interfacial wave, and a baroclinic mode where the opposite is the case – the interfacial wave is higher than and in antiphase with the free surface wave. The dispersion relation for this case is of a more complicated form.

## Second-order wave properties

Several second-order wave properties, ones that are quadratic in the wave amplitude , can be derived directly from Airy wave theory. They are of importance in many practical applications, such as forecasts of wave conditions. Using a WKBJ approximation, second-order wave properties also find their applications in describing waves in case of slowly varying bathymetry, and mean-flow variations of currents and surface elevation. As well as in the description of the wave and mean-flow interactions due to time and space-variations in amplitude, frequency, wavelength and direction of the wave field itself.

### Table of second-order wave properties

In the table below, several second-order wave properties – as well as the dynamical equations they satisfy in case of slowly varying conditions in space and time – are given. More details on these can be found below. The table gives results for wave propagation in one horizontal spatial dimension. Further on in this section, more detailed descriptions and results are given for the general case of propagation in two-dimensional horizontal space.

The last four equations describe the evolution of slowly varying wave trains over bathymetry in interaction with the mean flow, and can be derived from a variational principle: Whitham's averaged Lagrangian method. In the mean horizontal-momentum equation, is the still water depth, that is, the bed underneath the fluid layer is located at . Note that the mean-flow velocity in the mass and momentum equations is the *mass transport velocity* , including the splash-zone effects of the waves on horizontal mass transport, and not the mean Eulerian velocity (for example, as measured with a fixed flow meter).

### Wave energy density

Wave energy is a quantity of primary interest, since it is a primary quantity that is transported with the wave trains. As can be seen above, many wave quantities like surface elevation and orbital velocity are oscillatory in nature with zero mean (within the framework of linear theory). In water waves, the most used energy measure is the mean wave energy density per unit horizontal area. It is the sum of the kinetic and potential energy density, integrated over the depth of the fluid layer and averaged over the wave phase. Simplest to derive is the mean potential energy density per unit horizontal area of the surface gravity waves, which is the deviation of the potential energy due to the presence of the waves:

The overbar denotes the mean value (which in the present case of periodic waves can be taken either as a time average or an average over one wavelength in space).

The mean kinetic energy density per unit horizontal area of the wave motion is similarly found to be:

with the intrinsic frequency, see the table of wave quantities. Using the dispersion relation, the result for surface gravity waves is:

As can be seen, the mean kinetic and potential energy densities are equal. This is a general property of energy densities of progressive linear waves in a conservative system. Adding potential and kinetic contributions, and , the mean energy density per unit horizontal area of the wave motion is:

In case of surface tension effects not being negligible, their contribution also adds to the potential and kinetic energy densities, giving

so

with the surface tension.

### Wave action, wave energy flux and radiation stress

In general, there can be an energy transfer between the wave motion and the mean fluid motion. This means, that the wave energy density is not in all cases a conserved quantity (neglecting dissipative effects), but the total energy density – the sum of the energy density per unit area of the wave motion and the mean flow motion – is. However, there is for slowly varying wave trains, propagating in slowly varying bathymetry and mean-flow fields, a similar and conserved wave quantity, the wave action :

with the action flux and the group velocity vector. Action conservation forms the basis for many [[Wind wave model|wind wave model]]s and [[Wave turbulence|wave turbulence]] models. It is also the basis of coastal engineering models for the computation of [[Wave shoaling|wave shoaling]]. Expanding the above wave action conservation equation leads to the following evolution equation for the wave energy density:

with:
- is the mean wave energy density flux,
- is the [[Radiation stress|radiation stress]] tensor and
- is the mean-velocity shear rate tensor.

In this equation in non-conservation form, the Frobenius inner product is the source term describing the energy exchange of the wave motion with the mean flow. Only in the case that the mean shear-rate is zero, , the mean wave energy density is conserved. The two tensors and are in a Cartesian coordinate system of the form:

with and the components of the wavenumber vector and similarly and the components in of the mean velocity vector .

### Wave mass flux and wave momentum

The mean horizontal momentum per unit area induced by the wave motion – and also the wave-induced mass flux or mass transport – is:

which is an exact result for periodic progressive water waves, also valid for nonlinear waves. However, its validity strongly depends on the way how wave momentum and mass flux are defined. Stokes already identified two possible definitions of phase velocity for periodic nonlinear waves:
- *Stokes first definition of wave celerity* (S1) – with the mean Eulerian flow velocity equal to zero for all elevations ' below the wave troughs, and
- *Stokes second definition of wave celerity* (S2) – with the mean mass transport equal to zero.

The above relation between wave momentum and wave energy density is valid within the framework of Stokes' first definition.

However, for waves perpendicular to a coast line or in closed laboratory wave channel, the second definition (S2) is more appropriate. These wave systems have zero mass flux and momentum when using the second definition. In contrast, according to Stokes' first definition (S1), there is a wave-induced mass flux in the wave propagation direction, which has to be balanced by a mean flow in the opposite direction – called the undertow.

So in general, there are quite some subtleties involved. Therefore also the term pseudo-momentum of the waves is used instead of wave momentum.

#### Mass and momentum evolution equations

For slowly varying bathymetry, wave and mean-flow fields, the evolution of the mean flow can de described in terms of the mean mass-transport velocity defined as:

Note that for deep water, when the mean depth goes to infinity, the mean Eulerian velocity and mean transport velocity become equal.

The equation for mass conservation is:

where is the mean water depth, slowly varying in space and time.

Similarly, the mean horizontal momentum evolves as:

with the still-water depth (the sea bed is at ), is the wave radiation-stress tensor, is the identity matrix and is the dyadic product:

Note that mean horizontal momentum is only conserved if the sea bed is horizontal (the still-water depth is a constant), in agreement with Noether's theorem.

The system of equations is closed through the description of the waves. Wave energy propagation is described through the wave-action conservation equation (without dissipation and nonlinear wave interactions):

The wave kinematics are described through the wave-crest conservation equation:

with the angular frequency a function of the (angular) wavenumber , related through the [[Dispersion (water waves)|dispersion relation]]. For this to be possible, the wave field must be coherent. By taking the curl of the wave-crest conservation, it can be seen that an initially irrotational wavenumber field stays irrotational.

### Stokes drift

When following a single particle in pure wave motion , according to linear Airy wave theory, a first approximation gives closed elliptical orbits for water particles. However, for nonlinear waves, particles exhibit a [[Stokes drift]] for which a second-order expression can be derived from the results of Airy wave theory (see the table above on second-order wave properties). The Stokes drift velocity , which is the particle drift after one wave cycle divided by the period, can be estimated using the results of linear theory:

so it varies as a function of elevation. The given formula is for Stokes first definition of wave celerity. When is integrated over depth, the expression for the mean wave momentum is recovered.

## See also

- Boussinesq approximation (water waves) – nonlinear theory for waves in [[Waves and shallow water|shallow water]].
- [[Capillary wave]] – surface waves under the action of surface tension
- [[Cnoidal wave]] – nonlinear periodic waves in shallow water, solutions of the Korteweg–de Vries equation
- Mild-slope equation – refraction and diffraction of surface waves over varying depth
- Ocean surface wave – real water waves as seen in the ocean and sea
- [[Stokes wave]] – nonlinear periodic waves in non-shallow water
- Wave power – using ocean and sea waves for power generation.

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
Text from Wikipedia, "Airy wave theory", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392750528), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
