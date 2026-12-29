---
type: idea
words: 1202
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1355034281"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-19
made: build.py
aliases:
  - "Compressibility"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/22/Carnot_heat_engine_2.svg/500px-Carnot_heat_engine_2.svg.png"
---

# Compressibility

![Compressibility|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/22/Carnot_heat_engine_2.svg/500px-Carnot_heat_engine_2.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carnot_heat_engine_2.svg)*

In thermodynamics and fluid mechanics, the **compressibility** (also known as the **coefficient of compressibility** or, if the temperature is held constant, the **isothermal compressibility**) is a measure of the instantaneous relative volume change of a [[Fluid|fluid]] or solid as a response to a pressure (or mean stress) change. In its simple form, the compressibility (denoted in some fields) may be expressed as

,

where is volume and is pressure. The choice to define compressibility as the negative of the fraction makes compressibility positive in the (usual) case that an increase in pressure induces a reduction in volume. The reciprocal of compressibility at fixed temperature is called the isothermal bulk modulus.

## Definition

The specification above is incomplete, because for any object or system the magnitude of the compressibility depends strongly on whether the process is isentropic or isothermal. Accordingly, **isothermal** compressibility is defined:

where the subscript indicates that the partial differential is to be taken at constant temperature.

**Isentropic** compressibility is defined:

where is entropy. For a solid, the distinction between the two is usually negligible.

Since the density of a material is inversely proportional to its volume, it can be shown that in both cases

For instance, for an ideal gas,

. Hence .

Consequently, the isothermal

compressibility of an ideal gas is

.

The ideal gas (where the particles do not interact with each other) is an abstraction. The particles in real materials interact with each other. Then, the relation between the pressure, density and temperature is known as the equation of state denoted by some function . The Van der Waals equation is an example of an equation of state for a realistic gas.

.

Knowing the equation of state, the compressibility can be determined for any substance.

### Relation to speed of sound

The speed of sound is defined in classical mechanics as:

It follows, by replacing partial derivatives, that the isentropic compressibility can be expressed as:

### Relation to bulk modulus

The inverse of the compressibility is called the bulk modulus, often denoted (sometimes or ).).

The compressibility equation relates the isothermal compressibility (and indirectly the pressure) to the structure of the liquid.

## Thermodynamics

The isothermal compressibility is generally related to the isentropic (or adiabatic) compressibility by a few relations:

where is the heat capacity ratio, is the volumetric coefficient of thermal expansion, is the particle density, and is the thermal pressure coefficient.

In an extensive thermodynamic system, the application of statistical mechanics shows that the isothermal compressibility is also related to the relative size of fluctuations in particle density:

where is the chemical potential.

The term "compressibility" is also used in thermodynamics to describe deviations of the thermodynamic properties of a real gas from those expected from an ideal gas.

The **compressibility factor** is defined as

where is the pressure of the gas, is its temperature, and is its molar volume, all measured independently of one another. In the case of an ideal gas, the compressibility factor is equal to unity, and the familiar ideal gas law is recovered:

can, in general, be either greater or less than unity for a real gas.

The deviation from ideal gas behavior tends to become particularly significant (or, equivalently, the compressibility factor strays far from unity) near the critical point, or in the case of high pressure or low temperature. In these cases, a generalized compressibility chart or an alternative equation of state better suited to the problem must be utilized to produce accurate results.

## Earth science

The Earth sciences use *compressibility* to quantify the ability of a soil or rock to reduce in volume under applied pressure. This concept is important for specific storage, when estimating groundwater reserves in confined aquifers. Geologic materials are made up of two portions: solids and voids (or same as porosity). The void space can be full of liquid or gas. Geologic materials reduce in volume only when the void spaces are reduced, which expel the liquid or gas from the voids. This can happen over a period of time, resulting in settlement.

It is an important concept in geotechnical engineering in the design of certain structural foundations. For example, the construction of high-rise structures over underlying layers of highly compressible bay mud poses a considerable design constraint, and often leads to use of driven piles or other innovative techniques.

## Fluid dynamics

The degree of compressibility of a fluid has strong implications for its dynamics. Most notably, the propagation of sound is dependent on the compressibility of the medium.

## Aerodynamics

Compressibility is an important factor in aerodynamics. At low speeds, the compressibility of air is not significant in relation to aircraft design, but as the airflow nears and exceeds the speed of sound, a host of new aerodynamic effects become important in the design of aircraft. These effects, often several of them at a time, made it very difficult for World War II era aircraft to reach speeds much beyond 800 km/h.

Many effects are often mentioned in conjunction with the term "compressibility", but regularly have little to do with the compressible nature of air. From a strictly aerodynamic point of view, the term should refer only to those side-effects arising as a result of the changes in airflow from an incompressible fluid (similar in effect to water) to a compressible fluid (acting as a gas) as the speed of sound is approached. There are two effects in particular, wave drag and critical mach.

One complication occurs in hypersonic aerodynamics, where dissociation causes an increase in the "notional" molar volume because a mole of oxygen, as O2, becomes 2 moles of monatomic oxygen and N2 similarly dissociates to 2 N. Since this occurs dynamically as air flows over the aerospace object, it is convenient to alter the compressibility factor , defined for an initial 30 gram moles of air, rather than track the varying mean molecular weight, millisecond by millisecond. This pressure dependent transition occurs for atmospheric oxygen in the 2,500–4,000 K temperature range, and in the 5,000–10,000 K range for nitrogen.

In transition regions, where this pressure dependent dissociation is incomplete, both beta (the volume/pressure differential ratio) and the differential, constant pressure heat capacity greatly increases. For moderate pressures, above 10,000 K the gas further dissociates into free electrons and ions. for the resulting plasma can similarly be computed for a mole of initial air, producing values between 2 and 4 for partially or singly ionized gas. Each dissociation absorbs a great deal of energy in a reversible process and this greatly reduces the thermodynamic temperature of hypersonic gas decelerated near the aerospace object. Ions or free radicals transported to the object surface by diffusion may release this extra (nonthermal) energy if the surface catalyzes the slower recombination process.

## Negative compressibility

For ordinary materials, the bulk compressibility (sum of the linear compressibilities on the three axes) is positive, that is, an increase in pressure squeezes the material to a smaller volume. This condition is required for mechanical stability. However, under very specific conditions, materials can exhibit a compressibility that can be negative.

## See also

- Compressible flow
- Mach number
- Mach tuck
- Poisson ratio
- Prandtl–Glauert singularity, associated with supersonic flight
- Shear strength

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

- Coefficient of compressibility - AMS Glossary, Glossary.AMetSoc.org: <http://glossary.ametsoc.org/wiki/Coefficient_of_compressibility>
- Isothermal compressibility of gases -, Petrowiki.org: <http://petrowiki.org/Isothermal_compressibility_of_gases>
- Negative compressibility: <https://www.um.edu.mt/library/oar//handle/123456789/18943>

---
Text from Wikipedia, "Compressibility", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1355034281), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
