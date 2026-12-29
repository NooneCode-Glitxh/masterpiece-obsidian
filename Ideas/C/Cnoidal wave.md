---
type: idea
words: 4449
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1392198502"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-18
made: build.py
aliases:
  - "Cnoidal wave"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/Periodic_waves_in_shallow_water.jpg/500px-Periodic_waves_in_shallow_water.jpg"
---

# Cnoidal wave

![Cnoidal wave|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d7/Periodic_waves_in_shallow_water.jpg/500px-Periodic_waves_in_shallow_water.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Periodic_waves_in_shallow_water.jpg)*

In [[Fluid dynamics|fluid dynamics]], a **cnoidal wave** is a nonlinear and exact periodic wave solution of the Korteweg–de Vries equation. These solutions are in terms of the Jacobi elliptic function *cn*, which is why they are coined *cn*oidal waves. They are used to describe surface gravity waves of fairly long wavelength, as compared to the water depth.

The cnoidal wave solutions were derived by Diederik Korteweg and Gustav de Vries, in their 1895 paper in which they also propose their [[Dispersion (water waves)|dispersive]] long-wave equation, now known as the Korteweg–de Vries equation. In the limit of infinite wavelength, the cnoidal wave becomes a solitary wave.

The Benjamin–Bona–Mahony equation has improved short-wavelength behaviour, as compared to the Korteweg–de Vries equation, and is another uni-directional wave equation with cnoidal wave solutions. Further, since the Korteweg–de Vries equation is an approximation to the Boussinesq equations for the case of one-way wave propagation, cnoidal waves are approximate solutions to the Boussinesq equations.

Cnoidal wave solutions can appear in other applications than surface gravity waves as well, for instance to describe ion acoustic waves in plasma physics.

## Background

### Korteweg–de Vries, and Benjamin–Bona–Mahony equations

The Korteweg–de Vries equation (KdV equation) can be used to describe the uni-directional propagation of weakly nonlinear and long waves—where long wave means: having long wavelengths as compared with the mean water depth—of surface gravity waves on a fluid layer. The KdV equation is a [[Dispersion (water waves)|dispersive]] wave equation, including both frequency dispersion and amplitude dispersion effects. In its classical use, the KdV equation is applicable for wavelengths *λ* in excess of about five times the average water depth *h*, so for *λ* > 5 *h*; and for the period *τ* greater than with *g* the strength of the gravitational acceleration. To envisage the position of the KdV equation within the scope of classical wave approximations, it distinguishes itself in the following ways:

- **Korteweg–de Vries equation** — describes the forward propagation of weakly nonlinear and dispersive waves, for long waves with *λ* > 7 *h*.
- **Shallow water equations** — are also nonlinear and do have amplitude dispersion, but no frequency dispersion; they are valid for very long waves, *λ* > 20 *h*.
- **Boussinesq equations** — have the same range of validity as the KdV equation (in their classical form), but allow for wave propagation in arbitrary directions, so not only forward-propagating waves. The drawback is that the Boussinesq equations are often more difficult to solve than the KdV equation; and in many applications wave reflections are small and may be neglected.
- **[[Airy wave theory]]** — has full frequency dispersion, so valid for arbitrary depth and wavelength, but is a linear theory without amplitude dispersion, limited to low-amplitude waves.
- **[[Stokes wave|Stokes' wave theory]]** — a perturbation-series approach to the description of weakly nonlinear and dispersive waves, especially successful in deeper water for relative short wavelengths, as compared to the water depth. However, for long waves the Boussinesq approach—as also applied in the KdV equation—is often preferred. This is because in shallow water the Stokes' perturbation series needs many terms before convergence towards the solution, due to the peaked crests and long flat troughs of the nonlinear waves. While the KdV or Boussinesq models give good approximations for these long nonlinear waves.

The KdV equation can be derived from the Boussinesq equations, but additional assumptions are needed to be able to split off the forward wave propagation. For practical applications, the Benjamin–Bona–Mahony equation (BBM equation) is preferable over the KdV equation, a forward-propagating model similar to KdV but with much better frequency-dispersion behaviour at shorter wavelengths. Further improvements in short-wave performance can be obtained by starting to derive a one-way wave equation from a modern improved Boussinesq model, valid for even shorter wavelengths.

### Cnoidal waves

The cnoidal wave solutions of the KdV equation were presented by Korteweg and de Vries in their 1895 paper, which article is based on the PhD thesis by de Vries in 1894. Solitary wave solutions for nonlinear and dispersive long waves had been found earlier by Boussinesq in 1872, and Rayleigh in 1876. The search for these solutions was triggered by the observations of this solitary wave (or "wave of translation") by Russell, both in nature and in laboratory experiments. Cnoidal wave solutions of the KdV equation are stable with respect to small perturbations.

The surface elevation *η*(*x*,*t*), as a function of horizontal position *x* and time *t*, for a cnoidal wave is given by:

where *H* is the [[Wave height|wave height]], *λ* is the wavelength, *c* is the phase speed and *η2* is the trough elevation. Further cn is one of the Jacobi elliptic functions and *K*(*m*) is the complete elliptic integral of the first kind; both are dependent on the elliptic parameter *m*. The latter, *m*, determines the shape of the cnoidal wave. For *m* equal to zero the cnoidal wave becomes a cosine function, while for values close to one the cnoidal wave gets peaked crests and (very) flat troughs. For values of *m* less than 0.95, the cnoidal function can be approximated with trigonometric functions.

An important dimensionless parameter for nonlinear long waves (*λ* ≫ *h*) is the Ursell parameter:

For small values of *U*, say *U* &lt; 5, a linear theory can be used, and at higher values nonlinear theories have to be used, like cnoidal wave theory. The demarcation zone between—third or fifth order—Stokes' and cnoidal wave theories is in the range 10–25 of the Ursell parameter. As can be seen from the formula for the Ursell parameter, for a given relative wave height *H*/*h* the Ursell parameter—and thus also the nonlinearity—grows quickly with increasing relative wavelength *λ*/*h*.

Based on the analysis of the full nonlinear problem of surface gravity waves within potential flow theory, the above cnoidal waves can be considered the lowest-order term in a perturbation series. Higher-order cnoidal wave theories remain valid for shorter and more nonlinear waves. A fifth-order cnoidal wave theory was developed by Fenton in 1979. A detailed description and comparison of fifth-order Stokes' and fifth-order cnoidal wave theories is given in the review article by Fenton.

Cnoidal wave descriptions, through a renormalisation, are also well suited to waves on deep water, even infinite water depth; as found by Clamond. A description of the interactions of cnoidal waves in shallow water, as found in real seas, has been provided by Osborne in 1994.

### Surface tension

In case surface tension effects are (also) important, these can be included in the cnoidal wave solutions for long waves.

## Periodic wave solutions

### Korteweg–de Vries equation

The Korteweg–de Vries equation (KdV equation), as used for water waves and in dimensional form, is:

where

Non-dimensionalisation

All quantities can be made dimensionless using the gravitational acceleration *g* and water depth *h*:

and

The resulting non-dimensional form of the KdV equation is

In the remainder, the tildes will be dropped for ease of notation.

Relation to a standard form

The form

is obtained through the transformation

and

but this form will not be used any further in this derivation.

Fixed-form propagating waves

Periodic wave solutions, travelling with phase speed *c*, are sought. These permanent waves have to be of the following:

with the wave phase:

Consequently, the partial derivatives with respect to space and time become:

and

where *'' denotes the ordinary derivative of *η*(*ξ*) with respect to the argument *ξ''.

Using these in the KdV equation, the following third-order ordinary differential equation is obtained:

Integration to a first-order ordinary differential equation

This can be integrated once, to obtain:

with *r* an integration constant. After multiplying with 4 , and integrating once more

with *s* another integration constant. This is written in the form

The cubic polynomial *f*(*η*) becomes negative for large positive values of *η*, and positive for large negative values of *η*. Since the surface elevation *η* is real valued, also the integration constants *r* and *s* are real. The polynomial *f* can be expressed in terms of its roots *η1*, *η2* and *η3*:

Because *f*(*η*) is real valued, the three roots *η1*, *η2* and *η3* are either all three real, or otherwise one is real and the remaining two are a pair of complex conjugates. In the latter case, with only one real-valued root, there is only one elevation *η* at which *f*(*η*) is zero. And consequently also only one elevation at which the surface slope *'' is zero. However, we are looking for wave like solutions, with two elevations—the wave crest and trough (physics)—where the surface slope is zero. The conclusion is that all three roots of *f*(*η'') have to be real valued.

Without loss of generality, it is assumed that the three real roots are ordered as:

Solution of the first-order ordinary-differential equation

Now, from equation it can be seen that only real values for the slope exist if *f*(*η*) is positive. This corresponds with *η2* ≤ *η*≤ *η1*, which therefore is the range between which the surface elevation oscillates, see also the graph of *f*(*η*). This condition is satisfied with the following representation of the elevation *η*(*ξ*):

in agreement with the periodic character of the sought wave solutions and with *ψ*(*ξ*) the phase of the trigonometric functions sin and cos. From this form, the following descriptions of various terms in equations and can be obtained:

Using these in equations and , the following ordinary differential equation relating *ψ* and *ξ* is obtained, after some manipulations:

with the right hand side still positive, since *η1* − *η3* ≥ *η1* − *η2*. Without loss of generality, we can assume that *ψ*(*ξ*) is a monotone function, since *f*(*η*) has no zeros in the interval *η2* &lt; *η* &lt; *η1*. So the above ordinary differential equation can also be solved in terms of *ξ*(*ψ*) being a function of *ψ*:

with:

and

where *m* is the so-called elliptic parameter, satisfying *0* ≤ *m* ≤ 1 (because *η3* ≤ *η2* ≤ *η1*).

If *ξ* = 0 is chosen at the wave crest *η*(0) = *η1* integration gives

with *F*(*ψ*|*m*) the incomplete elliptic integral of the first kind. The Jacobi elliptic functions cn and sn are inverses of *F*(*ψ*|*m*) given by

and

With the use of equation , the resulting cnoidal-wave solution of the KdV equation is found

What remains, is to determine the parameters: *η1*, *η2*, *Δ* and *m*.

Relationships between the cnoidal-wave parameters

First, since *η1* is the crest elevation and *η2* is the trough elevation, it is convenient to introduce the [[Wave height|wave height]], defined as *H* = *η1* − *η2*. Consequently, we find for *m* and for *Δ*:

and so

The cnoidal wave solution can be written as:

Second, the trough is located at *ψ* =  *π*, so the distance between *ξ* = 0 and *ξ* =  *λ* is, with *λ* the wavelength, from equation :

giving

where *K*(*m*) is the complete elliptic integral of the first kind. Third, since the wave oscillates around the mean water depth, the average value of *η*(*ξ*) has to be zero. So

where *E*(*m*) is the complete elliptic integral of the second kind. The following expressions for *η1*, *η2* and *η3* as a function of the elliptic parameter *m* and wave height *H* result:

and

Fourth, from equations and a relationship can be established between the phase speed *c* and the roots *η1*, *η2* and *η3*:

The relative phase-speed changes are depicted in the figure below. As can be seen, for *m* > 0.96 (so for 1 − *m* &lt; 0.04) the phase speed increases with increasing wave height *H*. This corresponds with the longer and more nonlinear waves. The nonlinear change in the phase speed, for fixed *m*, is proportional to the wave height *H*. Note that the phase speed *c* is related to the wavelength *λ* and period *τ* as:

Résumé of the solution

All quantities here will be given in their dimensional forms, as valid for surface gravity waves before non-dimensionalisation.

The cnoidal-wave solution of the KdV equation is:

with *H* the [[Wave height|wave height]]—the difference between crest and trough elevation, *η2* the trough elevation, *m* the elliptic parameter, *c* the phase speed and cn one of the Jacobi elliptic functions. The trough level *η2* and width parameter *Δ* can be expressed in terms of *H*, *h* and *m*:

and

with *K*(*m*) the complete elliptic integral of the first kind and *E*(*m*) the complete elliptic integral of the second kind. Note that *K*(*m*) and *E*(*m*) are denoted here as a function of the elliptic parameter *m* and not as a function of the elliptic modulus *k*, with *m* = *k2*.

The wavelength *λ*, phase speed *c* and wave period *τ* are related to *H*, *h* and *m* by:

and

with *g* the Earth's gravity.

Most often, the known wave parameters are the wave height *H*, mean water depth *h*, gravitational acceleration *g*, and either the wavelength *λ* or else the period *τ*. Then the above relations for *λ*, *c* and *τ* are used to find the elliptic parameter *m*. This requires numerical solution by some iterative method.

### Benjamin–Bona–Mahony equation

The Benjamin–Bona–Mahony equation (BBM equation), or regularised long wave (RLW) equation, is in dimensional form given by:

All quantities have the same meaning as for the KdV equation. The BBM equation is often preferred over the KdV equation because it has a better short-wave behaviour.

Derivation

The derivation is analogous to the one for the KdV equation. The dimensionless BBM equation is, non-dimensionalised using mean water depth *h* and gravitational acceleration *g*:

This can be brought into the standard form

through the transformation:

and

but this standard form will not be used here.

Analogue to the derivation of the cnoidal wave solution for the KdV equation, periodic wave solutions *η*(*ξ*), with *ξ* = *x*−*ct* are considered Then the BBM equation becomes a third-order ordinary differential equation, which can be integrated twice, to obtain:

with

Which only differs from the equation for the KdV equation through the factor *c* in front of (*'')2 in the left hand side. Through a coordinate transformation *β* = *ξ* /  the factor *c* may be removed, resulting in the same first-order ordinary differential equation for both the KdV and BBM equation. However, here the form given in the preceding equation is used. This results in a different formulation for *Δ'' as found for the KdV equation:

The relation of the wavelength *λ*, as a function of *H* and *m*, is affected by this change in

For the rest, the derivation is analogous to the one for the KdV equation, and will not be repeated here.

Résumé

The results are presented in dimensional form, for water waves on a fluid layer of depth *h*.

The cnoidal wave solution of the BBM equation, together with the associated relationships for the parameters is:

The only difference with the cnoidal wave solution of the KdV equation is in the equation for the wavelength *λ*. For practical applications, usually the water depth *h*, [[Wave height|wave height]] *H*, gravitational acceleration *g*, and either the wavelength *λ*, or—most often—the period (physics) *τ* are provided. Then the elliptic parameter *m* has to be determined from the above relations for *λ*, *c* and *τ* through some iterative method.

## Example

In this example, a cnoidal wave according to the Korteweg–de Vries (KdV) equation is considered. The following parameters of the wave are given:
- mean water depth *h* = 5 m,
- [[Wave height|wave height]] *H* = 3 m,
- wave period *τ* = 7 s, and
- gravitational acceleration *g* = 9.81 m/s2 (32 ft/s2).

Instead of the period *τ*, in other cases the wavelength *λ* may occur as a quantity known beforehand.

First, the dimensionless period is computed:

which is larger than seven, so long enough for cnoidal theory to be valid. The main unknown is the elliptic parameter *m*. This has to be determined in such a way that the wave period *τ*, as computed from cnoidal wave theory for the KdV equation:

and

is consistent with the given value of *τ*; here *λ* is the wavelength and *c* is the phase speed of the wave. Further, *K*(*m*) and *E*(*m*) are complete elliptic integrals of the first and second kind, respectively. Searching for the elliptic parameter *m* can be done by trial and error, or by use of a numerical root-finding algorithm. In this case, starting from an initial guess *m*init = 0.99, by trial and error the answer

is found. Within the process, the wavelength *λ* and phase speed *c* have been computed:
- wavelength *λ* = 50.8 m, and
- phase speed *c* = 7.26 m/s.

The phase speed *c* can be compared with its value according to the shallow water equations:

showing a 3.8% increase due to the effect of nonlinear amplitude [[Dispersion (water waves)|dispersion]], which wins in this case from the reduction of phase speed by frequency dispersion.

Now the wavelength is known, the [[Ursell number]] can be computed as well:

which is not small, so [[Airy wave theory|linear wave theory]] is not applicable, but cnoidal wave theory is. Finally, the ratio of wavelength to depth is *λ* / *h* = 10.2 > 7, again indicating this wave is long enough to be considered as a cnoidal wave.

## Solitary-wave limit

For very long nonlinear waves, with the parameter *m* close to one, *m* → 1, the Jacobi elliptic function cn can be approximated by

with

Here sinh, cosh, tanh and sech are hyperbolic functions. In the limit *m* = 1:

with sech(*z*) = 1 / cosh(*z*).

Further, for the same limit of *m* → 1, the complete elliptic integral of the first kind *K*(*m*) goes to infinity, while the complete elliptic integral of the second kind *E*(*m*) goes to one. This implies that the limiting values of the phase speed *c* and minimum elevelation *η2* become:

and

Consequently, in terms of the width parameter *Δ*, the solitary wave solution to both the KdV and BBM equation is:

The width parameter, as found for the cnoidal waves and now in the limit *m* → 1, is different for the KdV and the BBM equation:

But the phase speed of the solitary wave in both equations is the same, for a certain combination of height *H* and depth *h*.

## Limit of infinitesimal wave height

For infinitesimal wave height the results of cnoidal wave theory are expected to converge towards those of [[Airy wave theory]] for the limit of long waves *λ* ≫ *h*. First the surface elevation, and thereafter the phase speed, of the cnoidal waves for infinitesimal wave height will be examined.

### Surface elevation

The Jacobi elliptic function cn can be expanded into a Fourier series

**'(*m*) is known as the imaginary quarter period, while *K*(*m*) is also called the real quarter period of the Jacobi elliptic function. They are related through: **'(*m*) = *K*(1−*m*)

Since the interest here is in small wave height, corresponding with small parameter *m* ≪ 1, it is convenient to consider the Maclaurin series for the relevant parameters, to start with the complete elliptic integrals *K* and *E*:

Then the hyperbolic-cosine terms, appearing in the Fourier series, can be expanded for small *m* ≪ 1 as follows:

with the nome *q* given by

The nome *q* has the following behaviour for small *m*:

Consequently, the amplitudes of the first terms in the Fourier series are:

So, for *m* ≪ 1 the Jacobi elliptic function has the first Fourier series terms:

with

And its square is

The free surface *η*(*x*,*t*) of the cnoidal wave will be expressed in its Fourier series, for small values of the elliptic parameter *m*. First, note that the argument of the cn function is *ξ*/*Δ*, and that the wavelength *λ* = 2 *Δ* *K*(*m*), so:

Further, the mean free-surface elevation is zero. Therefore, the surface elevation of small amplitude waves is

Also the wavelength *λ* can be expanded into a Maclaurin series of the elliptic parameter *m*, differently for the KdV and the BBM equation, but this is not necessary for the present purpose.

For infinitesimal wave height, in the limit *m* → 0, the free-surface elevation becomes:

with

So the wave amplitude is *H*, half the [[Wave height|wave height]]. This is of the same form as studied in [[Airy wave theory]], but note that cnoidal wave theory is only valid for long waves with their wavelength much longer than the average water depth.

### Phase speed

The phase speed of a cnoidal wave, both for the KdV and BBM equation, is given by:

In this formulation the phase speed is a function of [[Wave height|wave height]] *H* and parameter *m*. However, for the determination of wave propagation for waves of infinitesimal height, it is necessary to determine the behaviour of the phase speed at constant wavelength *λ* in the limit that the parameter *m* approaches zero. This can be done by using the equation for the wavelength, which is different for the KdV and BBM equation:

Introducing the relative wavenumber *κh*:

and using the above equations for the phase speed and wavelength, the factor *H* / *m* in the phase speed can be replaced by *κh* and *m*. The resulting phase speeds are:

The limiting behaviour for small *m* can be analysed through the use of the Maclaurin series for *K*(*m*) and *E*(*m*), resulting in the following expression for the common factor in both formulas for *c*:

so in the limit *m* → 0, the factor *γ* → −. The limiting value of the phase speed for *m* ≪ 1 directly results.

The phase speeds for infinitesimal wave height, according to the cnoidal wave theories for the KdV equation and BBM equation, are

with *κ* = 2*π* / *λ* the wavenumber and *κh* the relative wavenumber. These phase speeds are in full agreement with the result obtained by directly searching for sine-wave solutions of the linearised KdV and BBM equations. As is evident from these equations, the linearised BBM equation has a positive phase speed for all *κh*. On the other hand, the phase speed of the linearised KdV equation changes sign for short waves with *κh* > . This is in conflict with the derivation of the KdV equation as a one-way wave equation.

## Direct derivation from the full inviscid-flow equations

Cnoidal waves can be derived directly from the inviscid, irrotational and incompressible flow equations, and expressed in terms of three invariants of the flow, as shown by in their research on undular bores. In a frame of reference moving with the phase speed, in which reference frame the flow becomes a steady flow, the cnoidal wave solutions can directly be related to the mass flux, momentum flux and energy head of the flow. Following —using a [[Stream function|stream function]] description of this incompressible flow—the horizontal and vertical components of the flow velocity are the spatial derivatives of the stream function *Ψ*(*ξ*,*z*): +*∂zΨ* and −*∂ξΨ*, in the *ξ* and *z* direction respectively (*ξ* = *x*−*ct*). The vertical coordinate *z* is positive in the upward direction, opposite to the direction of the gravitational acceleration, and the zero level of *z* is at the impermeable lower boundary of the fluid domain. While the free surface is at *z* = *ζ*(*ξ*); note that *ζ* is the local water depth, related to the surface elevation *η*(*ξ*) as *ζ* = *h* + *η* with *h* the mean water depth.

In this steady flow, the discharge *Q* through each vertical cross section is a constant independent of *ξ*, and because of the horizontal bed also the horizontal momentum flux *S*, divided by the density *ρ*, through each vertical cross section is conserved. Further, for this inviscid and irrotational flow, Bernoulli's principle can be applied and has the same Bernoulli constant *R* everywhere in the flow domain. They are defined as:

For fairly long waves, assuming the water depth *ζ* is small compared to the wavelength *λ*, the following relation is obtained between the water depth *ζ*(*ξ*) and the three invariants *Q*, *R* and *S*:

This nonlinear and first-order ordinary differential equation has cnoidal wave solutions.

For very long waves of infinitesimal amplitude on a fluid of depth *h* and with a uniform flow velocity *v*, the flow constants are according to the shallow water equations:

and

Equation can be brought into non-dimensional form by use of the discharge *Q* and gravitational acceleration *g*, and defining the critical depth *hc*:

related to the critical flow demarcation between subcritical flow and supercritical flow (see also Froude number). Consequently, the non-dimensional form of the equation is

with

and

### Derivation

First eliminate the pressure *p* from the momentum flux *S* by use of the Bernoulli equation:

The streamfunction *Ψ* is expanded as a Maclaurin series around the bed at *z* = 0, and using that the impermeable bed is a streamline and the irrotationality of the flow: *Ψ* = 0 and ∂*z*2*Ψ* = 0 at *z* = 0:

with *ub* the horizontal velocity at the bed *z* = 0. Because the waves are long, *h* ≫ *λ*, only terms up to *z3* and *ζ3* are retained in the approximations to *Q* and *S*. The momentum flux *S* then becomes:

The discharge *Q* becomes, since it is the value of the streamfunction *Ψ* at the free surface *z* = *ζ*:

As can be seen, the discharge *Q* is an O(*ζ*) quantity. From this, the bed velocity is seen to be

Note that *Q* / *ζ* is an order one quantity. This relation will be used to replace the bed velocity *ub* by *Q* and *ζ* in the momentum flux *S*. The following terms can be derived from it:

Consequently, the momentum flux *S* becomes, again retaining only terms up to proportional to *ζ3*:

Which can directly be recast in the form of equation .

## Potential energy

The potential energy density

with *ρ* the fluid density, is one of the infinite number of invariants of the KdV equation. This can be seen by multiplying the KdV equation with the surface elevation *η*(*x*,*t*); after repeated use of the chain rule the result is:

which is in conservation form, and is an invariant after integration over the interval of periodicity—the wavelength for a cnoidal wave. The potential energy is not an invariant of the BBM equation, but *ρg* [*η2* +  *h2* (*∂x* *η*)2] is.

First the variance of the surface elevation in a cnoidal wave is computed. Note that *η2* = −(1/*λ*) 0∫*λ* *H* cn2(*ξ*/*Δ*|m) d*x*, cn(*ξ*/*Δ*|m)  = cos *ψ*(*ξ*) and *λ* = 2 *Δ* *K*(*m*), so

The potential energy, both for the KdV and the BBM equation, is subsequently found to be

The infinitesimal wave-height limit (*m* → 0) of the potential energy is *Epot* =  *ρ* *g* *H2*, which is in agreement with [[Airy wave theory]]. The wave height is twice the amplitude, *H* = 2*a*, in the infinitesimal wave limit.

## See also

- Soliton
- [[Waves and shallow water]]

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

- Shallow water cnoidal wave interactions: <https://hal.archives-ouvertes.fr/hal-00303007/file/npg-1-241-1994.pdf>
- Catalog of worldwide tidal bore occurrences and characteristics, United States Geological Survey: <https://pubs.er.usgs.gov/#search:advance/page=1/page_size=100/advance=undefined/series_cd=CIR/report_number=1022:0>

---
Text from Wikipedia, "Cnoidal wave", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392198502), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
