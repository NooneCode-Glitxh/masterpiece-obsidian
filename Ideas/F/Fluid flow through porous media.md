---
type: idea
words: 659
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1390351090"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-09
made: build.py
aliases:
  - "Fluid flow through porous media"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/MIT_1.101_Introduction_to_Civil_and_Environmental_Engineering_Design_I%2C_Fall_2006_-_Darcy%27s_Experiment.jpg/500px-MIT_1.101_Introduction_to_Civil_and_Environmental_Engineering_Design_I%2C_Fall_2006_-_Darcy%27s_Experiment.jpg"
---

# Fluid flow through porous media

![Fluid flow through porous media|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/MIT_1.101_Introduction_to_Civil_and_Environmental_Engineering_Design_I%2C_Fall_2006_-_Darcy%27s_Experiment.jpg/500px-MIT_1.101_Introduction_to_Civil_and_Environmental_Engineering_Design_I%2C_Fall_2006_-_Darcy%27s_Experiment.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MIT_1.101_Introduction_to_Civil_and_Environmental_Engineering_Design_I%2C_Fall_2006_-_Darcy%27s_Experiment.jpg)*

In fluid mechanics, **fluid flow through porous media** is the manner in which fluids behave when flowing through a porous medium, for example sponge or wood, or when filtering water using sand or another porous material. As commonly observed, some fluid flows through the media while some mass of the fluid is stored in the pores present in the media.

Classical flow mechanics in porous media assumes that the medium is homogenous, isotropic, and has an intergranular pore structure. It also assumes that the fluid is a [[Newtonian fluid]], that the reservoir is isothermal, that the well is vertical, etc. Traditional flow issues in porous media often involve single-phase steady state flow, multi-well interference, oil-water two-phase flow, natural gas flow, elastic energy driven flow, oil-gas two-phase flow, and gas-water two-phase flow.

The physicochemical flow process will involve various physical property changes and chemical reactions in contrast to the basic Newtonian fluid in the classical flow theory of porous system. Viscosity, surface tension, phase state, concentration, temperature, and other physical characteristics are examples of these properties. Non-Newtonian fluid flow, mass transfer through diffusion, and multiphase and multicomponent fluid flow are the primary flow issues.

## Governing laws

The movement of a fluid through porous media is described by the combination of Darcy's law with the principle of conservation of mass in order to express the capillary force or fluid velocity as a function of various other parameters including the effective pore radius, liquid viscosity or permeability. However, the use of Darcy's law alone does not produce accurate results for heterogeneous media like shale, and tight sandstones, where there is a huge proportion of nanopores. This necessitates the use of a flow model that considers the weighted proportion of various flow regimes like Darcy flow, transition flow, slip flow, and free molecular flow.

### Darcy's law

The basic law governing the flow of fluids through porous media is Darcy's law, which was formulated by the French civil engineer Henry Darcy in 1856 on the basis of his experiments on vertical water filtration through sand beds.

According to Darcy's law, the fluid's viscosity, effective fluid permeability, and fluid pressure gradient determine the flow rate at any given location in the reservoir.

For transient processes in which the flux varies from point to-point, the following differential form of Darcy's law is used.

Darcy's law is valid for situation where the porous material is already saturated with the fluid. For the calculation of capillary imbibition speed of a liquid to an initially dry medium, Washburn's or Bosanquet's equations are used.

### Mass conservation

Mass conservation of fluid across the porous medium involves the basic principle that mass flux in minus mass flux out equals the increase in amount stored by a medium. This means that total mass of the fluid is always conserved. In mathematical form, considering a time period from to , length of porous medium from to and being the mass stored by the medium, we have

Furthermore, we have that , where is the pore volume of the medium between and and is the density. So where is the porosity. Dividing both sides by , while , we have for 1 dimensional linear flow in a porous medium the relation

In three dimensions, the equation can be written as

The mathematical operation on the left-hand side of this equation is known as the divergence of , and represents the rate at which fluid diverges from a given region, per unit volume.

## Diffusion equation

Using product rule(and chain rule) on right hand side of the above mass conservation equation (i),

Here, = [[Compressibility|compressibility]] of the fluid and = compressibility of porous medium. Now considering the left hand side of the mass conservation equation, which is given by Darcy's law as

Equating the results obtained in & , we get

The second term on the left side is usually negligible, and we obtain the diffusion equation in 1 dimension as

where .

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

- Flow regime evolution and stress-dependent permeability in nanoporous rocks, Elsevier: <https://www.sciencedirect.com/science/article/abs/pii/S0016236121022857>
- Dynamics of fluids in Porous Media, Courier Corporation: <https://books.google.com/books?id=fBMeVSZ_3u8C&dq=Mass+conservation+in+porous+media&pg=PP1>
- Flow in porous media: <http://imperial.ac.uk>

---
Text from Wikipedia, "Fluid flow through porous media", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390351090), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
