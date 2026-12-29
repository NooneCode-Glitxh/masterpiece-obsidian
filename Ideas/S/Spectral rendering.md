---
type: idea
words: 264
sources: 15
source: "https://en.wikipedia.org/w/index.php?oldid=1391028481"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-11
made: build.py
aliases:
  - "Spectral rendering"
---

# Spectral rendering

In computer graphics, **spectral rendering** is a technique in which a scene's light transport is modeled with real wavelengths. This process is typically slower than traditional [[Rendering (computer graphics)|rendering]], which renders the scene in its red, green, and blue components and then overlays the images. Spectral rendering is often used in [[Ray tracing (graphics)|ray tracing]] or [[Photon mapping|photon mapping]] to more accurately simulate the scene, often for comparison with an actual photograph to test the rendering algorithm (as in a Cornell Box) or to simulate different portions of the electromagnetic spectrum for the purpose of scientific work. The images simulated are not necessarily more realistic *appearing,* but when compared to a real image pixel for pixel the result is often much closer.

Spectral rendering can also simulate light sources and objects more effectively, as the light's emission spectrum can be used to release photons at a particular wavelength in proportion to the spectrum. Objects' spectral reflectance curves can similarly be used to reflect certain portions of the spectrum more accurately.

As an example, certain properties of tomatoes make them appear differently under sunlight than under fluorescent light. Using the blackbody radiation equations to simulate sunlight or the emission spectrum of a fluorescent bulb in combination with the tomato's spectral reflectance curve, more accurate images of each scenario can be produced.

## Implementations

Render engines that define themselves as being capable of spectral rendering:

- Vred

- Arion

- FluidRay

- Indigo Renderer

- LuxCoreRender

- mental ray

- Mitsuba

- Octane Render

- Spectral Studio

- Thea Render

- Ocean

- ART

- Manuka

- Predict Engine

- Malia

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

- Technical Specifications -: <https://www.autodesk.com/products/vred/overview?term=1-YEAR&tab=subscription>
- Technical Specifications - Provisional, www.randomcontrol.com: <http://www.randomcontrol.com/arion-tech-specs>
- Fast 3D Rendering, Spectral Rendering, Volumetrics & More Features: <http://www.fluidray.com/features>
- Technical Specifications | Indigo Renderer: <http://www.indigorenderer.com/features/technical>
- Lux Render - General News 2021: <http://www.luxrender.net/wiki/Features#Physically_based.2C_spectral_rendering>
- mental images: Features, www.mentalimages.com: <http://www.mentalimages.com/products/mental-ray/about-mental-ray/features.html>
- Mitsuba 2 - A Retargetable Forward and Inverse Renderer: <http://www.mitsuba-renderer.org/index.html>
- Octane Render, render.otoy.com: <http://render.otoy.com/features.php>
- Spectral Studio - Features: <http://www.spectralpixel.com/index.php/features>
- Thea Products: <http://www.thearender.com/cms/index.php/features/tech-tour/37.html>
- Spectral rendering: <http://www.eclat-digital.com/spectral-rendering/>
- About ART « the ART Homepage @ CGG: <https://cgg.mff.cuni.cz/ART/about/>

---
Text from Wikipedia, "Spectral rendering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1391028481), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
