---
type: idea
words: 733
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1354601132"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-17
made: build.py
aliases:
  - "Self-similar solution"
---

# Self-similar solution

In the study of partial differential equations, particularly in [[Fluid dynamics|fluid dynamics]], a **self-similar solution** is a form of solution which is similar to itself if the independent and dependent variables are appropriately scaled. Self-similar solutions appear whenever the problem lacks a characteristic length or time scale (for example, the Blasius boundary layer of an infinite plate, but not of a finite-length plate). These include, for example, the Blasius boundary layer or the Sedov–Taylor shell.

## Concept

A powerful tool in physics is the concept of dimensional analysis and scaling laws. By examining the physical effects present in a system, we may estimate their size and hence which, for example, might be neglected. In some cases, the system may not have a fixed natural length or time scale, while the solution depends on space or time. It is then necessary to construct a scale using space or time and the other dimensional quantities present—such as the viscosity . These constructs are not 'guessed' but are derived immediately from the scaling of the governing equations.

## Classification

The normal self-similar solution is also referred to as a **self-similar solution of the first kind**, since another type of self-similar exists for finite-sized problems, which cannot be derived from dimensional analysis, known as a **self-similar solution of the second kind**.

### Self-similar solution of the second kind

The early identification of self-similar solutions of the second kind can be found in problems of imploding shock waves (Guderley–Landau–Stanyukovich problem), analyzed by G. Guderley (1942) and Lev Landau and K. P. Stanyukovich (1944), and propagation of shock waves by a short impulse, analysed by Carl Friedrich von Weizsäcker and Yakov Borisovich Zel'dovich (1956), who also classified it as the second kind for the first time. An independent study about the same field was published by Leonid Ivanovich Sedov in 1959. A complete description was made in 1972 by Grigory Barenblatt and Yakov Borisovich Zel'dovich. The self-similar solution of the second kind also appears in different contexts such as in boundary-layer problems subjected to small perturbations, as was identified by Keith Stewartson, Paul A. Libby and Herbert Fox. Moffatt eddies are also a self-similar solution of the second kind.

## Examples

### Rayleigh problem

A simple example is a semi-infinite domain bounded by a rigid wall and filled with viscous fluid. At time the wall is made to move with constant speed in a fixed direction (for definiteness, say the direction and consider only the plane), one can see that there is no distinguished length scale given in the problem. This is known as the Rayleigh problem. The boundary conditions of no-slip is

Also, the condition that the plate has no effect on the fluid at infinity is enforced as

Now, from the Navier–Stokes equations

one can observe that this flow will be rectilinear, with gradients in the direction and flow in the direction, and that the pressure term will have no tangential component so that . The component of the Navier–Stokes equations then becomes

and the scaling arguments can be applied to show that

which gives the scaling of the co-ordinate as

This allows one to pose a self-similar ansatz such that, with and dimensionless,

The above contains all the relevant physics and the next step is to solve the equations, which for many cases will include numerical methods. This equation is

with solution satisfying the boundary conditions that

which is a self-similar solution of the first kind.

### Semi-infinite solid approximation

In transient heat transfer applications, such as impingement heating on a ship deck during missile launches and the sizing of thermal protection systems, self-similar solutions can be found for semi-infinite solids. The governing equation when heat conduction is the primary heat transfer mechanism is the one-dimensional energy equation:where is the material's density, is the material's specific heat capacity, is the material's thermal conductivity. In the case when the material is assumed to be homogeneous and its properties constant, the energy equation is reduced to the heat equation:with being the thermal diffusivity. By introducing the similarity variable and assuming that , the PDE can be transformed into the ODE:If a simple model of thermal protection system sizing is assumed, where decomposition, pyrolysis gas flow, and surface recession are ignored, with the initial temperature and a constant surface temperature , then the ODE can be solved for the temperature at a depth and time :where is the error function.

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

- An Introduction to Fluid Dynamics, Cambridge University Press: <https://books.google.com/books?id=Rla7OihRvUgC>
- Transient Heat Conduction in Semi-Infinite Solids with Temperature Dependent Properties, US Army Ballistic Research Laboratory: <https://apps.dtic.mil/sti/tr/pdf/ADA166613.pdf>
- Lecture #1: Stagnation Point Heating, NASA: <https://tfaws.nasa.gov/TFAWS12/Proceedings/Aerothermodynamics%20Course.pdf>

---
Text from Wikipedia, "Self-similar solution", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1354601132), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
