---
type: idea
words: 366
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1306818407"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-08-19
made: build.py
aliases:
  - "Volumetric path tracing"
---

# Volumetric path tracing

**Volumetric path tracing** is a method for rendering images in computer graphics which was first introduced by Lafortune and Willems. This method enhances the rendering of the lighting in a scene by extending the [[Path tracing|path tracing]] method with the effect of light scattering. It is used for photorealistic effects of participating media like fire, explosions, smoke, clouds, fog or soft shadows.

Like in the path tracing method, a ray is followed backwards, beginning from the eye, until reaching the light source. In volumetric path tracing, scattering events can occur along with ray tracing. When a light ray hits a surface, a certain amount gets scattered into the media.

## Description

The algorithm is based on the volumetric rendering equation, which extends the rendering equation with a scattering term.

It is composed of an absorption, out-scattering, emission and an in-scattering part. The absorption and out-scattering together form the extinction term. The in-scattering is the most expensive part to calculate because it needs an integration over all paths in the scene that consist of radiance. Therefore, thousands of paths need to be traced to achieve a result with good quality and without much noise. For a better handling, the in-scattering term can be split into two components, the single scattering and the multiple scattering.

## Algorithm

In volumetric path tracing, a distance between the ray and the surface gets sampled and compared with the distance of the nearest intersection of the ray with the surface. If the sampled distance is smaller, a scatter event occurs. In that case the path is evaluated and traced from the scatter point in the media, not from the surface point on which it falls. The rest of the procedure continues in the same manner, until reaching the light source.

## Sampling

A possible way of sampling distances is the *ray marching* method, which works similarly to [[Ray tracing (graphics)|ray tracing]] but operates on a distance field of the scene and acts in discrete steps. The scattering inside the media can be determined by a phase function using importance sampling. Therefore, the *Henyey–Greenstein phase function* — a non-isotropic phase function for simulating the scattering of materials like oceans, clouds or skin — can be applied.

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

- Evaluation of Visual Parameters in Volumetric Path Tracing, Department of Science and Technology, Linköping Un: <http://www.diva-portal.org/smash/get/diva2:796154/FULLTEXT01.pdf>
- The Henyey–Greenstein phase function: <http://www.astro.umd.edu/~jph/HG_note.pdf>

---
Text from Wikipedia, "Volumetric path tracing", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1306818407), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
