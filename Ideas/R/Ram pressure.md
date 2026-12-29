---
type: idea
words: 1426
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1380332336"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-15
made: build.py
aliases:
  - "Ram pressure"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/33/NGC_4402_Hubble_heic0911c.jpg/500px-NGC_4402_Hubble_heic0911c.jpg"
---

# Ram pressure

![Ram pressure|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/33/NGC_4402_Hubble_heic0911c.jpg/500px-NGC_4402_Hubble_heic0911c.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NGC_4402_Hubble_heic0911c.jpg)*

**Ram pressure** is a pressure exerted on a body moving through a [[Fluid|fluid]] medium, caused by relative bulk motion of the fluid rather than random thermal motion. It causes a drag force to be exerted on the body. Ram pressure is given in tensor form as

,

where is the density of the fluid; is the momentum flux per second in the direction through a surface with normal in the direction. are the components of the fluid velocity in these directions. The total Cauchy stress tensor is the sum of this ram pressure and the isotropic thermal pressure (in the absence of viscosity).

In the simple case when the relative velocity is normal to the surface, and momentum is fully transferred to the object, the ram pressure becomes

.

## Derivation

The [[Lagrangian and Eulerian specification of the flow field|Eulerian form]] of the Cauchy momentum equation for a fluid is

for isotropic pressure , where is fluid velocity, the fluid density, and the gravitational acceleration. The Eulerian rate of change of momentum in direction at a point is thus (using Einstein notation):

Substituting the conservation of mass, expressed as

,

this is equivalent to

using the product rule and the Kronecker delta . The first term in the brackets is the isotropic thermal pressure, and the second is the ram pressure.

In this context, ram pressure is momentum transfer by advection (flow of matter carrying momentum across a surface into a body). The mass per unit second flowing into a volume bounded by a surface is

and the momentum per second it carries into the body is

equal to the ram pressure term. This discussion can be extended to 'drag' forces; if all matter incident upon a surface transfers all its momentum to the volume, this is equivalent (in terms of momentum transfer) to the matter entering the volume (the context above). On the other hand, if only velocity perpendicular to the surface is transferred, there are no shear forces, and the effective pressure on that surface increases by

,

where is the velocity component perpendicular to the surface.

## Example - sea level ram air pressure

What is the **sea level** ram air pressure at **100 mph**?

### Imperial units

- *ρ* = 0.0023769 sea level air density (slugs/ft3)
- *v*2 = 1472 (100 mph = 147 ft/sec)
- *P* = 0.5 × *ρ* × *v*2
- *P* = **25.68** (pressure in lbf/ft2)

### SI units

- *ρ* = 1.2250 sea level air density (kg/m3)
- *v*2 = 44.72 (100 mph = 44.7 m/s)
- *P* = 0.5 × *ρ* × *v*2
- *P* = **1224** (pressure in Pa = N/m2)

## Astrophysical examples of ram pressure

### Galactic ram pressure stripping

Within astronomy and astrophysics, James E. Gunn and J. Richard Gott first suggested that galaxies in a galaxy cluster moving through a hot intracluster medium would experience a pressure of

where is the ram pressure, the intracluster gas density, and the speed of the galaxy relative to the medium. This pressure can strip gas out of the galaxy where, essentially, the gas is gravitationally bound to the galaxy less strongly than the force from the intracluster medium 'wind' due to the ram pressure. Evidence of this ram pressure stripping can be seen in the image of NGC 4402. These ram pressure stripped galaxies will often have a large trailing tail and because of this they are commonly called "Jellyfish galaxies."

Ram pressure stripping is thought to have profound effects on the evolution of galaxies. As galaxies fall toward the center of a cluster, more and more of their gas is stripped out, including the cool, denser gas that is the source of continued star formation. Spiral galaxies that have fallen at least to the core of both the Virgo and Coma clusters have had their gas (neutral hydrogen) depleted in this way and simulations suggest that this process can happen relatively quickly, with 100% depletion occurring in 100 million years to a more gradual few billion years.

Recent radio observation of carbon monoxide (CO) emission from three galaxies (NGC 4330, NGC 4402, and NGC 4522) in the Virgo cluster point to the molecular gas not being stripped but instead being compressed by the ram pressure. Increased Hα emission, a sign of star formation, corresponds to the compressed CO region, suggesting that star formation may be accelerated, at least temporarily, while ram pressure stripping of neutral hydrogen is ongoing.

More recently, it has been shown that ram pressure can also lead to the removal of gas in isolated dwarf galaxies that plunge through the cosmic web (the so-called cosmic web stripping process). Although the typical overdensity within the cosmic web is significantly lower than that found in the environment of galaxy clusters, the high relative speed between a dwarf and the cosmic web renders ram pressure efficient. This is an attractive mechanism to explain not only the presence of isolated dwarf galaxies away from galaxy clusters with particularly low hydrogen abundance to stellar mass ratio, but also the compression of gas in the centre of a dwarf galaxy and the subsequent reignition of star formation.

### Ram pressure and atmospheric entry/re-entry

#### In meteoroids

Meteoroids enter Earth's atmosphere from outer space traveling at hypersonic speeds of at least 11 km/s (7 mi/s) and often much faster. Despite moving through the rarified upper reaches of Earth's atmosphere the immense speed at which a meteor travels nevertheless rapidly compresses the air in its path, creating a shock wave. The meteoroid then experiences what is known as ram pressure. As the air in front of the meteoroid is compressed its temperature quickly rises. This is not due to friction, rather it is simply a consequence of many molecules and atoms being made to occupy a smaller space than formerly. Ram pressure and the very high temperatures it causes are the reasons few meteors make it all the way to the ground and most simply burn up or are ablated into tiny fragments. Larger or more solid meteorites may explode instead in a meteor airburst.

##### Airburst explosions

The use of the term *explosion* is somewhat loose in this context, and can be confusing. This confusion is exacerbated by the tendency for airburst energies to be expressed in terms of nuclear weapon yields, as when the Tunguska airburst is given a rating in megatons of TNT. Large meteoroids do not explode in the sense of chemical or nuclear explosives. Rather, at a critical moment in its atmospheric entry the enormous ram pressure experienced by the leading face of the meteoroid converts the body's immense momentum into a force blowing it apart over a nearly instantaneous span of time.

In essence, the meteoroid is ripped apart by its own speed. This occurs when fine tendrils of superheated air force their way into cracks and faults in the leading face's surface. Once this high pressure plasma gains entry to the meteoroid's interior it exerts tremendous force on the body's internal structure. This occurs because the superheated air now exerts its force over a much larger surface area, as when the wind suddenly fills a sail. This sudden rise in the force exerted on the meteoroid overwhelms the body's structural integrity and it begins to break up. The breakup of the meteoroid yields an even larger total surface area for the superheated air to act upon and a cycle of amplification rapidly occurs. This is the explosion, and it causes the meteoroid to disintegrate with hypersonic velocity, a speed comparable to that of explosive detonation.

#### In spacecraft

Harry Julian Allen and Alfred J. Eggers of NACA used an insight about ram pressure to propose the blunt-body concept: a large, blunt body entering the atmosphere creates a boundary layer of compressed air which serves as a buffer between the body surface and the compression-heated air. In other words, kinetic energy is converted into heated air via ram pressure, and that heated air is quickly moved away from object surface with minimal physical interaction, and hence minimal heating of the body. This was counter-intuitive at the time, when sharp, streamlined profiles were assumed to be better. This blunt-body concept was used in Apollo-era capsules.

## See also

- Ram-air intake – an air intake system that aids in engine performance and cooling, commonly used on aircraft and other high-performance vehicles
- Ram air turbine – a propeller used by aircraft to generate power
- Parafoil – a non-rigid parachute airfoil inflated by wind, also known as a ram-air parachute
- Blue blob - ram-pressure stripping of gas from galaxies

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

- Wading through water, www.spacetelescope.org: <https://www.spacetelescope.org/images/potw1904a/>
- Metal Enrichment Processes - S. Schindler & A. Diaferio, ned.ipac.caltech.edu: <https://ned.ipac.caltech.edu/level5/Sept08/Schindler/Schindler2.html>
- Ram Pressure Stripping, astronomy.swin.edu.au: <http://astronomy.swin.edu.au/cosmos/R/ram+pressure+stripping>
- Gone with the Wind: The Origin of S0 Galaxies in Clusters: <https://cds.cern.ch/record/440905>
- H. Julian Allen: An Appreciation, NASA Ames History Office: <https://history.arc.nasa.gov/hist_pdfs/bio_allen_pub.pdf>

---
Text from Wikipedia, "Ram pressure", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1380332336), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
