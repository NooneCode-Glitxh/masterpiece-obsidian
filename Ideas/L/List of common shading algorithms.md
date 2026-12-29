---
type: idea
words: 344
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1393669945"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-28
made: build.py
aliases:
  - "List of common shading algorithms"
---

# List of common shading algorithms

This article lists common [[Shader|shading algorithms]] used in computer graphics.

## Interpolation techniques

These techniques can be combined with any illumination model:
- Flat shading
- [[Gouraud shading]]
- [[Phong shading]]

## Illumination models

### Realistic

The illumination models listed here attempt to model the perceived brightness of a surface or a component of the brightness in a way that looks realistic. Some take physical aspects into consideration, like for example the Fresnel equations, microfacets, the rendering equation and [[Subsurface scattering|subsurface scattering]].

Diffuse reflection :

Light that is reflected on a non-metallic and/or a very rough surface gives rise to a [[Diffuse reflection|diffuse reflection]]. Models that describe the perceived brightness due to diffuse reflection include:
- [[Lambertian reflectance|Lambert]]
- [[Oren–Nayar reflectance model|Oren–Nayar]] (Rough opaque diffuse surfaces)
- Minnaert

Specular reflection :

Light that is reflected on a relatively smooth surface gives rise to a specular reflection. This kind of reflection is especially strong for metal surfaces. Models that describe the perceived brightness due to specular reflection include:
- [[Phong reflection model|Phong]]
- Blinn–Phong
- [[Specular highlight|Cook–Torrance]] (microfacets)
- [[Specular highlight|Ward anisotropic]]

Subsurface scattering :

[[Subsurface scattering]] is an indirect form of reflection where some of the light is transmitted into a semi-transparent material, scattered under the surface and bounced back out again. The light that is not absorbed by the material and bounced out through the surface again gives rise to a diffuse indirect reflection, which will illuminate the surface not only where it is lit, but also in the vicinity of where the light hits, as well as on the other side of thin parts of an object. Most non-metals can transmit light to a certain degree and are therefore affected by this effect. Subsurface scattering models include:
- Hanrahan–Krueger model of subsurface scattering

### Non-photorealistic

[[Non-photorealistic rendering]] favors stylization and artistic control over physically accurate depiction, using illumination and shading to provide a desired visual impression.

Used in cartoons, video games, movies or technical illustrations, and include:
- [[Cel shading]]
- [[Gooch shading]]

## See also

- [[Bidirectional reflectance distribution function]]
- Physically based rendering
- [[Unbiased rendering]]
- Gamma correction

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

---
Text from Wikipedia, "List of common shading algorithms", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1393669945), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
