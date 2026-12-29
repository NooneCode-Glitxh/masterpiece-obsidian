---
type: idea
words: 843
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1392982358"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-23
made: build.py
aliases:
  - "Peregrine soliton"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/01/Soliton_de_Peregrine.png/500px-Soliton_de_Peregrine.png"
---

# Peregrine soliton

![Peregrine soliton|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/0/01/Soliton_de_Peregrine.png/500px-Soliton_de_Peregrine.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Soliton_de_Peregrine.png)*

The **Peregrine soliton** (or **Peregrine breather**) is an analytic solution of the nonlinear Schrödinger equation. This soliton or breather solution was proposed in 1983 by Howell Peregrine, researcher at the mathematics department of the University of Bristol.

## Main properties

Contrary to the usual fundamental soliton that can maintain its profile unchanged during propagation, the Peregrine soliton presents a double spatio-temporal localization. Therefore, starting from a weak oscillation on a continuous background, the Peregrine soliton develops undergoing a progressive increase of its amplitude and a narrowing of its temporal duration. At the point of maximum compression, the amplitude is three times the level of the continuous background (and if one considers the intensity as it is relevant in optics, there is a factor 9 between the peak intensity and the surrounding background). After this point of maximal compression, the wave's amplitude decreases and its width increases.

These features of the Peregrine soliton are fully consistent with the quantitative criteria usually used in order to qualify a wave as a [[Rogue wave|rogue wave]]. Therefore, the Peregrine soliton is an attractive hypothesis to explain the formation of those waves which have a high amplitude and may appear from nowhere and disappear without a trace.

## Mathematical expression

### In the spatio-temporal domain

The Peregrine soliton is a solution of the one-dimensional nonlinear Schrödinger equation that can be written in normalized units as follows:

*'*'

with the spatial coordinate and the temporal coordinate. being the envelope of a surface wave in deep water. The dispersion is anomalous and the nonlinearity is self-focusing (note that similar results could be obtained for a normally dispersive medium combined with a defocusing nonlinearity).

The Peregrine analytical expression is:

so that the temporal and spatial maxima are obtained for and .

### In the spectral domain

It is also possible to mathematically express the Peregrine soliton according to the spatial frequency :

with being the Dirac delta function.

This corresponds to a modulus (with the constant continuous background here omitted):

One can notice that for any given time , the modulus of the spectrum exhibits a typical triangular shape when plotted on a logarithmic scale. The broadest spectrum is obtained for , which corresponds to the maximum of compression of the spatio-temporal nonlinear structure.

### Different interpretations of the Peregrine soliton

#### As a rational soliton

The Peregrine soliton is a first-order rational soliton.

#### As an Akhmediev breather

The Peregrine soliton can also be seen as the limiting case of the space-periodic Akhmediev breather when the period tends to infinity.

#### As a Kuznetsov–Ma soliton

The Peregrine soliton can also be seen as the limiting case of the time-periodic Kuznetsov–Ma breather when the period tends to infinity.

## Experimental demonstration

Mathematical predictions by H. Peregrine had initially been established in the domain of hydrodynamics. This is however very different from where the Peregrine soliton has been for the first time experimentally generated and characterized.

### Generation in optics

In 2010, more than 25 years after the initial work of Peregrine, researchers took advantage of the analogy that can be drawn between hydrodynamics and optics in order to generate Peregrine solitons in optical fibers. In fact, the evolution of light in fiber optics and the evolution of surface waves in deep water are both modelled by the nonlinear Schrödinger equation (note however that spatial and temporal variables have to be switched). Such an analogy has been exploited in the past in order to generate optical solitons in optical fibers.

More precisely, the nonlinear Schrödinger equation can be written in the context of optical fibers under the following dimensional form:

with being the second order dispersion (supposed to be anomalous, i.e. ) and being the nonlinear Kerr coefficient. and are the propagation distance and the temporal coordinate respectively.

In this context, the Peregrine soliton has the following dimensional expression:

.

is a nonlinear length defined as with being the power of the continuous background. is a duration defined as .

By using exclusively standard optical communication components, it has been shown that even with an approximate initial condition (in the case of this work, an initial sinusoidal beating), a profile very close to the ideal Peregrine soliton can be generated. However, the non-ideal input condition lead to substructures that appear after the point of maximum compression. Those substructures have also a profile close to a Peregrine soliton, which can be analytically explained using a Darboux transformation.

The typical triangular spectral shape has also been experimentally confirmed.

### Generation in hydrodynamics

These results in optics have been confirmed in 2011 in hydrodynamics with experiments carried out in a 15-m long water wave tank. In 2013, complementary experiments using a scale model of a chemical tanker ship have discussed the potential devastating effects on the ship.

### Generation in other fields of physics

Other experiments carried out in the physics of plasmas have also highlighted the emergence of Peregrine solitons in other fields ruled by the nonlinear Schrödinger equation.

## See also

- Nonlinear Schrödinger equation
- Breather
- [[Rogue wave]]
- Optical rogue waves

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

- Universal triangular spectra in parametrically-driven systems: <https://hal.archives-ouvertes.fr/hal-00582946/file/NA2011.pdf>
- Peregrine soliton generation and breakup in standard telecommunications fiber: <https://hal.archives-ouvertes.fr/hal-00542997/file/OL_-_Hammani_-_2010.pdf>
- Peregrines Soliton observed at last, bris.ac.uk: <http://www.bris.ac.uk/news/2010/7184.html>
- Akhmediev breather evolution in optical fiber for realistic initial conditions: <https://hal.archives-ouvertes.fr/hal-00605272/file/Erkintalo2011.pdf>
- Spectral dynamics of modulation instability described using Akhmediev breather theory: <https://hal.archives-ouvertes.fr/hal-00592275/file/OL_-_Hammani_-_2011A.pdf>
- Rogue waves captured, www.sciencenews.org: <http://www.sciencenews.org/view/generic/id/74610/title/Rogue_waves_captured>

---
Text from Wikipedia, "Peregrine soliton", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392982358), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
