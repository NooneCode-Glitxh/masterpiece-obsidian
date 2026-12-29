---
type: idea
words: 737
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1378657686"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-05
made: build.py
aliases:
  - "Fluid"
---

# Fluid

In physics, a **fluid** is a liquid, gas, or other material that may continuously move and deform (***flow***) under an applied shear stress, or external force. They have zero shear modulus, or, in simpler terms, are substances which cannot resist any shear force applied to them.

## Introduction

Although the term *fluid* generally includes both the liquid and gas phases, its definition varies among branches of science. Definitions of *solid* vary as well, and depending on field, some substances can have both fluid and solid properties. Non-Newtonian fluids like Silly Putty appear to behave similar to a solid when a sudden force is applied. Substances with a very high viscosity such as pitch appear to behave like a solid (see pitch drop experiment) as well. In particle physics, the concept is extended to include fluidic matters other than liquids or gases. A fluid in medicine or biology refers to any liquid constituent of the body (body fluid), whereas "liquid" is not used in this sense. Sometimes liquids given for fluid replacement, either by drinking or by injection, are also called fluids (e.g. "drink plenty of fluids"). In hydraulics, fluid is a term which refers to liquids with certain properties, and is broader than (hydraulic) oils.

## Physics

Fluids display properties such as:
- lack of resistance to permanent deformation, resisting only relative rates of deformation in a dissipative, frictional manner, and
- the ability to flow (also described as the ability to take on the shape of the container).

These properties are typically a function of their inability to support a shear stress in static equilibrium. By contrast, solids respond to shear either with a spring-like restoring force—meaning that deformations are reversible—or they require a certain initial stress before they deform (see plasticity).

Solids respond with restoring forces to both shear stresses and to normal stresses, both compressive and tensile. By contrast, ideal fluids only respond with restoring forces to normal stresses, called pressure: fluids can be subjected both to compressive stress—corresponding to positive pressure—and to tensile stress, corresponding to negative pressure. Solids and liquids both have tensile strengths, which when exceeded in solids creates irreversible deformation and fracture, and in liquids cause the onset of cavitation.

Both solids and liquids have free surfaces, which cost some amount of free energy to form. In the case of solids, the amount of free energy to form a given unit of surface area is called surface energy, whereas for liquids the same quantity is called surface tension. In response to surface tension, the ability of liquids to flow results in behaviour differing from that of solids, though at equilibrium both tend to minimise their surface energy: liquids tend to form rounded droplets, whereas pure solids tend to form crystals. Gases, lacking free surfaces, freely diffuse.

## Modelling

In a solid, shear stress is a function of strain, but in a fluid, shear stress is a function of strain rate. A consequence of this behavior is Pascal's law which describes the role of pressure in characterizing a fluid's state.

The behavior of fluids can be described by the Navier–Stokes equations—a set of partial differential equations which are based on:
- continuity (conservation of mass),
- conservation of linear momentum,
- conservation of angular momentum,
- conservation of energy.

The study of fluids is fluid mechanics, which is subdivided into [[Fluid dynamics|fluid dynamics]] and fluid statics depending on whether the fluid is in motion.

### Classification

Depending on the relationship between shear stress and the rate of strain and its derivatives, fluids can be characterized as one of the following:
- [[Newtonian fluid]]s: where stress is directly proportional to rate of strain
- Non-Newtonian fluids: where stress is not proportional to rate of strain, its higher powers and derivatives.

Newtonian fluids follow Newton's law of viscosity and may be called viscous fluids.

Fluids may be classified by their compressibility:
- Compressible fluid: A fluid that causes volume reduction or density change when pressure is applied to the fluid or when the fluid becomes supersonic.
- Incompressible fluid: A fluid that does not vary in volume with changes in pressure or flow velocity (i.e., ρ=constant) such as water or oil.

Newtonian and incompressible fluids do not actually exist, but are assumed to be for theoretical settlement. Virtual fluids that completely ignore the effects of viscosity and compressibility are called perfect fluids.

## See also

- Matter
- Liquid
- Gas
- Supercritical fluid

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

- Fluid, Encyclopedia Britannica: <https://www.britannica.com/science/fluid-physics>
- Whats That Stuff? Silly Putty, American Chemical Society: <https://pubsapp.acs.org/cen/whatstuff/stuff/7848scit3.html>
- Silly Putty for Potholes, Science: <https://www.science.org/content/article/silly-putty-potholes>
- Measuring Hall viscosity of graphenes electron fluid: <https://www.science.org/doi/10.1126/science.aau0685>
- Fluid (B.1.b.), Oxford University Press: <https://archive.org/details/in.ernet.dli.2015.271841/page/n361/mode/1up>
- body fluid, Tabers online – Tabers medical dictionary: <https://www.tabers.com/tabersonline/view/Tabers-Dictionary/748149/all/fluid?q=body+fluid#4>
- What is Fluid Power?, National Fluid Power Association: <https://www.nfpa.com/home/About-NFPA/What-is-Fluid-Power.htm>

---
Text from Wikipedia, "Fluid", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1378657686), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
