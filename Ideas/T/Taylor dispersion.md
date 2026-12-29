---
type: idea
words: 1184
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1390372189"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-09
made: build.py
aliases:
  - "Taylor dispersion"
---

# Taylor dispersion

**Taylor dispersion** or **Taylor diffusion** or **Shear-induced dispersion** is an apparent or effective diffusion of some scalar field arising on the large scale due to the presence of a strong, confined, zero-mean shear flow on the small scale. Essentially, the shear acts to smear out the concentration distribution in the direction of the flow, enhancing the rate at which it spreads in that direction. The effect is named after the British fluid dynamicist G. I. Taylor, who described the shear-induced dispersion for large Peclet numbers. The analysis was later generalized by Rutherford Aris for arbitrary values of the Peclet number, and hence the process is sometimes also referred to as **Taylor-Aris dispersion**.

The canonical example is that of a simple diffusing species in uniform Poiseuille flow through a uniform circular pipe with no-flux boundary conditions, but is relevant in many other contexts, including the spread of pollutants in rivers and of drugs in blood flow and rivulet flow.

## Description

We use *z* as an axial coordinate and *r* as the radial coordinate, and assume axisymmetry. The pipe has radius *a*, and

the fluid velocity is:

The concentration of the diffusing species is denoted *c* and its

diffusivity is *D*. The concentration is assumed to be governed by

the linear advection–diffusion equation:

The concentration and velocity are written as the sum of a cross-sectional average (indicated by an overbar) and a deviation (indicated by a prime), thus:

Under some assumptions (see below), it is possible to derive an equation just involving the average quantities:

Observe how the effective diffusivity multiplying the derivative on the right hand side is greater than the original value of diffusion coefficient, D. The effective diffusivity is often written as:

where is the Péclet number, based on the channel radius . The interesting result is that for large values of the Péclet number, the effective diffusivity is inversely proportional to the molecular diffusivity. The effect of Taylor dispersion is therefore more pronounced at higher Péclet numbers.

In a frame moving with the mean velocity, i.e., by introducing , the dispersion process becomes a purely diffusion process,

with diffusivity given by the effective diffusivity.

The assumption is that for given , which is the case if the length scale in the direction is long enough to smooth the gradient in the direction. This can be translated into the requirement that the length scale in the direction satisfies:

.

Dispersion is also a function of channel geometry. An interesting phenomenon for example is that the dispersion of a flow between two infinite flat plates and a rectangular channel, which is infinitely thin, differs approximately 8.75 times. Here the very small side walls of the rectangular channel have an enormous influence on the dispersion.

While the exact formula will not hold in more general circumstances, the mechanism still applies, and the effect is stronger at higher Péclet numbers. Taylor dispersion is of particular relevance for flows in porous media modelled by Darcy's law.

## Derivation

One may derive the Taylor equation using method of averages, first introduced by Aris. The result can also be derived from large-time asymptotics, which is more intuitively clear. In the dimensional coordinate system , consider the fully-developed Poiseuille flow flowing inside a pipe of radius , where is the average velocity of the fluid. A species of concentration with some arbitrary distribution is to be released at somewhere inside the pipe at time . As long as this initial distribution is compact, for instance the species/solute is not released everywhere with finite concentration level, the species will be convected along the pipe with the mean velocity . In a frame moving with the mean velocity and scaled with following non-dimensional scales

where is the time required for the species to diffuse in the radial direction, is the diffusion coefficient of the species and is the Peclet number, the governing equations are given by

Thus in this moving frame, at times (in dimensional variables, ), the species will diffuse radially. It is clear then that when (in dimensional variables, ), diffusion in the radial direction will make the concentration uniform across the pipe, although however the species is still diffusing in the direction. Taylor dispersion quantifies this axial diffusion process for large .

Suppose (i.e., times large in comparison with the radial diffusion time ), where is a small number. Then at these times, the concentration would spread to an axial extent . To quantify large-time behavior, the following rescalings

can be introduced. The equation then becomes

If pipe walls do not absorb or react with the species, then the boundary condition must be satisfied at . Due to symmetry, at .

Since , the solution can be expanded in an asymptotic series, Substituting this series into the governing equation and collecting terms of different orders will lead to series of equations. At leading order, the equation obtained is

Integrating this equation with boundary conditions defined before, one finds . At this order, is still an unknown function. This fact that is independent of is an expected result since as already said, at times , the radial diffusion will dominate first and make the concentration uniform across the pipe.

Terms of order leads to the equation

Integrating this equation with respect to using the boundary conditions leads to

where is the value of at , an unknown function at this order.

Terms of order leads to the equation

This equation can also be integrated with respect to , but what is required is the solvability condition of the above equation. The solvability condition is obtained by multiplying the above equation by and integrating the whole equation from to . This is also the same as averaging the above equation over the radial direction. Using the boundary conditions and results obtained in the previous two orders, the solvability condition leads to

This is the required diffusion equation. Going back to the laboratory frame and dimensional variables, the equation becomes

By the way in which this equation is derived, it can be seen that this is valid for in which changes significantly over a length scale (or more precisely on a scale . At the same time scale , at any small length scale about some location that moves with the mean flow, say , i.e., on the length scale , the concentration is no longer independent of , but is given by

### Higher order asymptotics

Integrating the equations obtained at the second order, we find

where is an unknown at this order.

Now collecting terms of order , we find

The solvability condition of the above equation yields the governing equation for as follows

## Generalization to other flows

The shear dispersion for oscillatory flows was studied by E. J. Watson and L. B. Progozhin. The concept of shear dispersion accounting for the effect of variable fluid properties such as density, viscosity and diffusivity is generalized recently. The concept of shear dispersion can be generalised to spatio-temporal periodic flows. Extension to Ostroumov flows is due to M. Emin Erdogan and Phillip C. Chatwin.

## See also

- Erdogan–Chatwin equation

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

- Micro- and Nanoscale Fluid Mechanics: Transport in Microfluidic Devices., Cambridge University Press: <http://www.kirbyresearch.com/textbook>
- Methods of Mathematical Modelling, Springer: <https://link.springer.com/book/10.1007/978-3-319-23042-9>

---
Text from Wikipedia, "Taylor dispersion", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390372189), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
