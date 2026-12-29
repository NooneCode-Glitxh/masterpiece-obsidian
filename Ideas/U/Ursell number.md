---
type: idea
words: 244
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1380084203"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-13
made: build.py
aliases:
  - "Ursell number"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/Sine_wave_amplitude.svg/500px-Sine_wave_amplitude.svg.png"
---

# Ursell number

![Ursell number|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/Sine_wave_amplitude.svg/500px-Sine_wave_amplitude.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sine_wave_amplitude.svg)*

In [[Fluid dynamics|fluid dynamics]], the **Ursell number** indicates the nonlinearity of long surface gravity waves on a [[Fluid|fluid]] layer. This dimensionless parameter is named after Fritz Ursell, who discussed its significance in 1953.

The Ursell number is derived from the [[Stokes wave|Stokes wave expansion]], a perturbation series for nonlinear periodic waves, in the long-wave limit of [[Waves and shallow water|shallow water]] – when the wavelength is much larger than the water depth. Then the Ursell number *U* is defined as:

which is, apart from a constant 3 / (32 π2), the ratio of the amplitudes of the second-order to the first-order term in the free surface elevation.

The used parameters are:
- *H* : the [[Wave height|wave height]], *i.e.* the difference between the elevations of the wave crest and trough,
- *h* : the mean water depth, and
- *λ* : the wavelength, which has to be large compared to the depth, *λ* ≫ *h*.

So the Ursell parameter *U* is the relative wave height *H* / *h* times the relative wavelength *λ* / *h* squared.

For long waves (*λ* ≫ *h*) with small Ursell number, *U* ≪ 32 π2 / 3 ≈ 100, linear wave theory is applicable. Otherwise (and most often) a non-linear theory for fairly long waves (*λ* > 7 *h*) – like the Korteweg–de Vries equation or Boussinesq equations – has to be used.

The parameter, with different normalisation, was already introduced by George Gabriel Stokes in his historical paper on surface gravity waves of 1847.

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

- On the theory of oscillatory waves, Cambridge University Press: <https://archive.org/details/mathphyspapers01stokrich>

---
Text from Wikipedia, "Ursell number", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1380084203), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
