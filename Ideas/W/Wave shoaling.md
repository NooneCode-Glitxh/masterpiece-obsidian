---
type: idea
words: 724
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1388521246"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Wave shoaling"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/86/Surfer_2.jpg/500px-Surfer_2.jpg"
---

# Wave shoaling

![Wave shoaling|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/86/Surfer_2.jpg/500px-Surfer_2.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Surfer_2.jpg)*

In [[Fluid dynamics|fluid dynamics]], **wave shoaling** is the effect by which surface waves, entering shallower water, increase in [[Wave height|wave height]]. It is caused by the fact that the group velocity, which is also the wave-energy transport velocity, decreases with water depth. Under stationary conditions, a decrease in transport speed must be compensated by an increase in energy density in order to maintain a constant energy flux. Shoaling waves will also exhibit a reduction in wavelength while the frequency remains constant.

In other words, as the waves approach the shore and the water gets shallower, the waves get taller, slow down, and get closer together.

Particularly in a waterbody [[Waves and shallow water|shallow]] enough for its surface to be affected by its bottom and where depth contours parallel the shore, a wave packet that does dissipate its energy by [[Breaking wave|breaking]] will rise in height as it enters yet shallower water. This is plainly evident for [[Tsunami|tsunami]]s as they wax in height when approaching a coastline, often with devastating results.

## Overview

Waves nearing the coast experience changes in wave height through different effects. Some of the important wave processes are refraction, diffraction, reflection, wave breaking, [[Wave–current interaction|wave–current interaction]], friction, wave growth due to the wind, and wave shoaling. In the absence of the other effects, wave shoaling is the change of wave height that occurs solely by changes in mean water depth – without alterations in wave propagation direction or energy dissipation. Pure wave shoaling occurs for long-crested waves propagating perpendicular to the parallel depth contour lines of a mildly sloping sea-bed. Then the wave height at a certain location can be expressed as:

with the shoaling coefficient and the wave height in deep water. The shoaling coefficient depends on the local water depth and the wave frequency (or equivalently on and the wave period ). Deep water means that the waves are (hardly) affected by the sea bed, which occurs when the depth is larger than about half the deep-water wavelength

## Physics

For non-[[Breaking wave|breaking wave]]s, the energy flux associated with the wave motion, which is the product of the wave energy density with the group velocity, between two wave rays is a conserved quantity (i.e. a constant when following the energy of a wave packet from one location to another). Under stationary conditions the total energy transport must be constant along the wave ray – as first shown by William Burnside in 1915.

For waves affected by refraction and shoaling (i.e. within the geometric optics approximation), the rate of change of the wave energy transport is:

where is the co-ordinate along the wave ray and is the energy flux per unit crest length. A decrease in group speed and distance between the wave rays must be compensated by an increase in energy density . This can be formulated as a shoaling coefficient relative to the wave height in deep water.

For shallow water, when the wavelength is much larger than the water depth – in the case of a constant ray distance (i.e. perpendicular wave incidence on a coast with parallel depth contours) – wave shoaling satisfies Green's law:

with the mean water depth, the wave height and the fourth root of

## Water wave refraction

Following Phillips (1977) and Mei (1989), denote the phase of a wave ray as

.

The local wave number vector is the gradient of the phase function,

,

and the angular frequency is proportional to its local rate of change,

.

The equations above and the following equation have direct analogues in Hamiltonian mechanics and the Hamilton-Jacobi theory of classical mechanics. Simplifying to one dimension and cross-differentiating it is now easily seen that the above definitions indicate simply that the rate of change of wavenumber is balanced by the convergence of the frequency along a ray;

.

Assuming stationary conditions , this implies that wave crests are conserved and the frequency must remain constant along a wave ray as .

As waves enter shallower waters, the decrease in group velocity caused by the reduction in water depth leads to a reduction in wave length because the nondispersive [[Waves and shallow water|shallow water limit]] of the [[Dispersion (water waves)|dispersion relation]] for the wave phase speed,

dictates that

,

i.e., a steady increase in *k* (decrease in ) as the phase speed decreases under constant .

## See also

-
-
-
-
-
-
-
-
-
-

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

- Radiation stresses in water waves; a physical discussion, with applications: <http://chinacat.coastal.udel.edu/cieg682/protect/longuet-higgins-stewart-dsr64.pdf>
- Guide to Wave Analysis and Forecasting, World Meteorological Organization: <http://www.wmo.int/pages/prog/amp/mmop/documents/WMO%20No%20702/WMO702.pdf>
- On the modification of a train of waves as it advances into shallow water: <https://zenodo.org/record/1447774>
- Water wave mechanics for engineers and scientists, World Scientific: <https://books.google.com/books?id=9-M4U_sfin8C&q=Water%20wave%20mechanics%20for%20engineers%20and%20scientists&pg=PP1>
- Random Seas and Design of Maritime Structures, World Scientific: <https://books.google.com/books?id=kneahaZ-2UQC&q=Random%20Seas%20and%20Design%20of%20Maritime%20Structures.%20Advanced%20Series%20on%20Ocean%20Engineering&pg=PP1>
- The dynamics of the upper ocean (2nd ed.), Cambridge University Press: <https://books.google.com/books?id=fYk6AAAAIAAJ&dq=phillips+dynamics+of+the+upper+ocean&pg=PA23>
- The Applied Dynamics of Ocean Surface Waves, World Scientific: <https://books.google.com/books?id=LKCQorj3XZwC&q=mei+1989+page+63&pg=PA62>
- Waves in the Ocean: Linear Treatment, Scripps Institution of Oceanography, University of: <https://falk.ucsd.edu/pdf/LinearWaveNotes_4March2019.pdf>

---
Text from Wikipedia, "Wave shoaling", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388521246), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
