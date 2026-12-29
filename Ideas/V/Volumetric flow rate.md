---
type: idea
words: 796
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1388938710"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-01
made: build.py
aliases:
  - "Volumetric flow rate"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/22/Carnot_heat_engine_2.svg/500px-Carnot_heat_engine_2.svg.png"
---

# Volumetric flow rate

![Volumetric flow rate|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/22/Carnot_heat_engine_2.svg/500px-Carnot_heat_engine_2.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carnot_heat_engine_2.svg)*

In physics and engineering, in particular [[Fluid dynamics|fluid dynamics]], the **volumetric flow rate** (also known as **volume flow rate**, or **volume velocity**) is the volume of fluid which passes per unit time; usually it is represented by the symbol (sometimes ). Its SI unit is cubic metres per second (m3/s).

It contrasts with *mass flow rate*, which is the other main type of fluid flow rate. In most contexts a mention of "rate of fluid flow" is likely to refer to the volumetric rate. In hydrometry, the volumetric flow rate is known as *discharge*.

The volumetric flow rate across a unit area is called *[[Volumetric flux|volumetric flux]]*, as defined by Darcy's law and represented by the symbol . Conversely, the integration of a volumetric flux over a given area gives the volumetric flow rate.

## Units

The SI unit is cubic metres per second (m3/s). Another unit used is standard cubic centimetres per minute (SCCM). In US customary units and imperial units, volumetric flow rate is often expressed as cubic feet per second (ft3/s) or gallons per minute (either US or imperial definitions). In oceanography, the sverdrup (symbol: Sv, not to be confused with the sievert) is a non-SI metric unit of flow, with 1 Sv equal to 1 e6m3/s; it is equivalent to the SI derived unit cubic hectometer per second (symbol: hm3/s or hm3⋅s−1). Named after Harald Sverdrup, it is used almost exclusively in oceanography to measure the volumetric rate of transport of ocean currents.

## Fundamental definition

Volumetric flow rate is defined by the limit

that is, the flow of volume of fluid through a surface per unit time .

Since this is only the time derivative of volume, a scalar quantity, the volumetric flow rate is also a scalar quantity. The change in volume is the amount that flows *after* crossing the boundary for some time duration, not simply the initial amount of volume at the boundary minus the final amount at the boundary, since the change in volume flowing through the area would be zero for steady flow.

IUPAC prefers the notation and for volumetric flow and mass flow respectively, to distinguish from the notation for heat.

## Alternative definition

Volumetric flow rate can also be defined by

where

= [[Flow velocity|flow velocity]],

= cross-sectional vector area/surface.

The above equation is only true for uniform or homogeneous flow velocity and a flat or planar cross section. In general, including spatially variable or non-homogeneous flow velocity and curved surfaces, the equation becomes a surface integral:

This is the definition used in practice. The area required to calculate the volumetric flow rate is real or imaginary, flat or curved, either as a cross-sectional area or a surface. The vector area is a combination of the magnitude of the area through which the volume passes through, , and a unit vector normal to the area, . The relation is .

### Derivation

The reason for the dot product is as follows. The only volume flowing *through* the cross-section is the amount normal to the area, that is, parallel to the unit normal. This amount is

where is the angle between the unit normal and the velocity vector of the substance elements. The amount passing through the cross-section is reduced by the factor . As increases less volume passes through. Substance which passes tangential to the area, that is perpendicular to the unit normal, does not pass through the area. This occurs when and so this amount of the volumetric flow rate is zero:

These results are equivalent to the dot product between velocity and the normal direction to the area.

## Relationship with mass flow rate

When the mass flow rate is known, and the density can be assumed constant, this is an easy way to get :

where

= mass flow rate (in kg/s),

= density (in kg/m3).

## Related quantities

In internal combustion engines, the time area integral is considered over the range of valve opening. The time lift integral is given by

where is the time per revolution, is the distance from the camshaft centreline to the cam tip, is the radius of the camshaft (that is, is the maximum lift), is the angle where opening begins, and is where the valve closes (seconds, mm, radians). This has to be factored by the width (circumference) of the valve throat. The answer is usually related to the cylinder's swept volume.

## Some key examples

- In cardiac physiology: the cardiac output
- In hydrology: discharge

 - List of rivers by discharge

 - List of waterfalls by flow rate

 - Weir § Flow measurement
- In dust collection systems: the air-to-cloth ratio

## See also

- Bulk velocity
- Flow measurement
- Flowmeter
- Mass flow rate
- Orifice plate
- Poiseuille's law
- Stokes flow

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

- Glossary, Ocean Surface Currents: <https://oceancurrents.rsmas.miami.edu/glossary.html#S>
- Sverdrups & Brine, Ecoworld: <http://www.ecoworld.com/technology/sverdrups-brine.html>

---
Text from Wikipedia, "Volumetric flow rate", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388938710), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
