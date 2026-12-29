---
type: idea
words: 1831
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1354951707"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-19
made: build.py
aliases:
  - "Newtonian fluid"
---

# Newtonian fluid

A **Newtonian fluid** is a [[Fluid|fluid]] in which the viscous stresses arising from its [[Fluid dynamics|flow]] are at every point linearly correlated to the local strain rate—the rate of change of its deformation over time; a Newtonian fluid's rate of flow cannot be altered by shaking, pumping, or stirring the fluid. Stresses are proportional to magnitude of the fluid's velocity vector.

A fluid is Newtonian only if the tensors that describe the viscous stress and the strain rate are related by a constant viscosity tensor that does not depend on the stress state and velocity of the flow. If the fluid is also isotropic (i.e., its mechanical properties are the same along any direction), the viscosity tensor reduces to two real coefficients, describing the fluid's resistance to continuous shear deformation and continuous compression or expansion, respectively.

Newtonian fluids are the easiest mathematical models of fluids that account for viscosity. While no real fluid fits the definition perfectly, many common liquids and gases, such as water and air, can be assumed to be Newtonian for practical calculations under ordinary conditions. However, non-Newtonian fluids are relatively common and include oobleck (which becomes stiffer when vigorously sheared) and non-drip paint (which becomes thinner when sheared). Other examples include many polymer solutions (which exhibit the Weissenberg effect), molten polymers, many solid suspensions, blood, and most highly viscous fluids.

Newtonian fluids are named after Isaac Newton, who first used the differential equation to postulate the relation between the shear strain rate and shear stress for such fluids.

## Definition

An element of a flowing liquid or gas will endure forces from the surrounding fluid, including viscous stress forces that cause it to gradually deform over time. These forces can be mathematically first order approximated by a viscous stress tensor, usually denoted by .

The deformation of a fluid element, relative to some previous state, can be first order approximated by a strain tensor that changes with time. The time derivative of that tensor is the strain rate tensor, that expresses how the element's deformation is changing with time; and is also the gradient of the velocity vector field at that point, often denoted .

The tensors and can be expressed by 3×3 matrices, relative to any chosen coordinate system. The fluid is said to be Newtonian if these matrices are related by the equation

where is a fixed 3×3×3×3 fourth order tensor that does not depend on the velocity or stress state of the fluid.

### Incompressible isotropic case

For an incompressible and isotropic Newtonian fluid in laminar flow only in the direction (i.e. where viscosity is isotropic in the fluid), the shear stress is related to the strain rate by the simple constitutive equation

where
- is the shear stress ("skin drag") in the fluid,
- is a scalar constant of proportionality, the dynamic viscosity of the fluid
- is the derivative in the direction , normal to , of the [[Flow velocity|flow velocity]] component that is oriented along the direction .

In case of a general 2‑D incompressibile flow in the plane , the Newton constitutive equation become:

where:
- is the shear stress ("skin drag") in the fluid,
- is the partial derivative in the direction of the [[Flow velocity|flow velocity]] component that is oriented along the direction .
- is the partial derivative in the direction of the flow velocity component that is oriented along the direction .

We can now generalize to the case of an incompressible flow with a general direction in the 3‑D space, the above constitutive equation becomes

where
- is the th spatial coordinate
- is the fluid's velocity in the direction of axis
- is the -th component of the stress acting on the faces of the fluid element perpendicular to axis . It is the -th component of the shear stress tensor

or written in more compact tensor notation

where is the flow velocity gradient.

An alternative way of stating this constitutive equation is:

where

is the rate-of-strain tensor. So this decomposition can be made explicit as:

This constitutive equation is also called the **Newton law of viscosity**.

The total stress tensor can always be decomposed as the sum of the isotropic stress tensor and the deviatoric stress tensor :

where is the identity tensor.

In the incompressible case, the isotropic stress is simply proportional to the thermodynamic pressure :

and the deviatoric stress is coincident with the shear stress tensor :

The stress constitutive equation then becomes

or written in more compact tensor notation

### General compressible case

The Newton's constitutive law for a compressible flow results from the following assumptions on the Cauchy stress tensor:

the stress is **Galilean invariant**: it does not depend directly on the flow velocity, but only on spatial derivatives of the flow velocity. So the stress variable is the tensor gradient , or more simply the rate-of-strain tensor:

the deviatoric stress is **linear** in this variable: , where is independent on the strain rate tensor, is the fourth-order tensor representing the constant of proportionality, called the viscosity or elasticity tensor, and : is the double-dot product.

the fluid is assumed to be isotropic, as with gases and simple liquids, and consequently is an isotropic tensor; furthermore, since the deviatoric stress tensor is symmetric, by Helmholtz decomposition it can be expressed in terms of two scalar Lamé parameters, the second viscosity and the dynamic viscosity , as it is usual in linear elasticity:

where is the identity tensor, and is the trace of the rate-of-strain tensor. So this decomposition can be explicitly defined as:

Since the trace of the rate-of-strain tensor in three dimensions is the divergence (i.e. rate of expansion) of the flow:

Given this relation, and since the trace of the identity tensor in three dimensions is three:

the trace of the stress tensor in three dimensions becomes:

So by alternatively decomposing the stress tensor into **isotropic** and **deviatoric** parts, as usual in fluid dynamics:

Introducing the bulk viscosity ,

we arrive to the linear constitutive equation in the form usually employed in [[Thermal hydraulics|thermal hydraulics]]:

which can also be arranged in the other usual form:

Note that in the compressible case the pressure is no more proportional to the isotropic stress term, since there is the additional bulk viscosity term:

and the deviatoric stress tensor is still coincident with the shear stress tensor (i.e. the deviatoric stress in a Newtonian fluid has no normal stress components), and it has a compressibility term in addition to the incompressible case, which is proportional to the shear viscosity:

Note that the incompressible case correspond to the assumption that the pressure constrains the flow so that the volume of fluid elements is constant: isochoric flow resulting in a solenoidal velocity field with .

So one returns to the expressions for pressure and deviatoric stress seen in the preceding paragraph.

Both bulk viscosity and dynamic viscosity need not be constant – in general, they depend on two thermodynamics variables if the fluid contains a single chemical species, say for example, pressure and temperature. Any equation that makes explicit one of these transport coefficient in the conservation variables is called an equation of state.

Apart from its dependence of pressure and temperature, the second viscosity coefficient also depends on the process, that is to say, the second viscosity coefficient is not just a material property. Example: in the case of a sound wave with a definitive frequency that alternatively compresses and expands a fluid element, the second viscosity coefficient depends on the frequency of the wave. This dependence is called the *dispersion*. In some cases, the second viscosity can be assumed to be constant in which case, the effect of the volume viscosity is that the mechanical pressure is not equivalent to the thermodynamic pressure: as demonstrated below.

However, this difference is usually neglected most of the time (that is whenever we are not dealing with processes such as sound absorption and attenuation of shock waves, where second viscosity coefficient becomes important) by explicitly assuming . The assumption of setting is called as the **Stokes hypothesis**. The validity of Stokes hypothesis can be demonstrated for monoatomic gas both experimentally and from the kinetic theory; for other gases and liquids, Stokes hypothesis is generally incorrect.

Finally, note that Stokes hypothesis is less restrictive that the one of incompressible flow. In fact, in the incompressible flow both the bulk viscosity term, and the shear viscosity term in the divergence of the flow velocity term disappears, while in the Stokes hypothesis the first term also disappears but the second one still remains.

### For anisotropic fluids

More generally, in a non-isotropic Newtonian fluid, the coefficient that relates internal friction stresses to the spatial derivatives of the velocity field is replaced by a nine-element viscous stress tensor .

There is general formula for friction force in a liquid: The vector differential of friction force is equal the viscosity tensor increased on vector product differential of the area vector of adjoining a liquid layers and rotor of velocity:

where is the viscosity tensor. The diagonal components of viscosity tensor is molecular viscosity of a liquid, and not diagonal components – turbulence eddy viscosity.

## Newton's law of viscosity

The following equation illustrates the relation between shear rate and shear stress for a fluid with laminar flow only in the direction x:

where:
- is the shear stress in the components x and y, i.e. the force component on the direction x per unit surface that is normal to the direction y (so it is parallel to the direction x)
- is the dynamic viscosity, and
- is the flow velocity gradient along the direction y, that is normal to the flow velocity .

If viscosity does not vary with rate of deformation the fluid is Newtonian.

### Power law model

The power law model is used to display the behavior of Newtonian and non-Newtonian fluids and measures shear stress as a function of strain rate.

The relationship between shear stress, strain rate and the velocity gradient for the power law model are:

where
- is the absolute value of the strain rate to the (*n*−1) power;
- is the velocity gradient;
- *n* is the power law index.

If
- *n* &lt; 1 then the fluid is a pseudoplastic.
- *n* = 1 then the fluid is a Newtonian fluid.
- *n* > 1 then the fluid is a dilatant.

### Fluid model

The relationship between the shear stress and shear rate in a casson fluid model is defined as follows:

where *τ*0 is the yield stress and

where *α* depends on protein composition and *H* is the Hematocrit number.

## Examples

Water, air, alcohol, glycerol, and thin motor oil are all examples of Newtonian fluids over the range of shear stresses and shear rates encountered in everyday life. Single-phase fluids made up of small molecules are generally (although not exclusively) Newtonian.

## See also

- Fluid mechanics
- Non-Newtonian fluid
- Strain rate tensor
- Viscosity
- Viscous stress tensor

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

- An Introduction to Fluid Dynamics, Cambridge Mathematical Library series, Cambridge U: <https://books.google.com/books?id=Rla7OihRvUgC&pg=PP1>
- Micro- and Nanoscale Fluid Mechanics: Transport in Microfluidic Devices, Cambridge University Press: <http://www.kirbyresearch.com/textbook>

---
Text from Wikipedia, "Newtonian fluid", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1354951707), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
