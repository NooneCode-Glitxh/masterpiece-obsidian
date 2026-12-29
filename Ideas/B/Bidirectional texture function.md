---
type: idea
words: 273
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1382482253"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-28
made: build.py
aliases:
  - "Bidirectional texture function"
---

# Bidirectional texture function

**Bidirectional texture function** (BTF) is a 6-dimensional function depending on planar texture coordinates (x,y) as well as on view and illumination spherical angles. In practice this function is obtained as a set of several thousand color images of material sample taken during different camera and light positions.

The BTF is a representation of the appearance of texture as a function of viewing and illumination direction. It is an image-based representation, since the geometry of the surface is unknown and not measured. BTF is typically captured by imaging the surface at a sampling of the hemisphere of possible viewing and illumination directions. BTF measurements are collections of images. The term BTF was first introduced in and similar terms have since been introduced including BSSRDF and SBRDF (spatial BRDF). SBRDF has a very similar definition to BTF, i.e. BTF is also a spatially varying BRDF.

To cope with a massive BTF data with high redundancy, many compression methods were proposed.

Application of the BTF is in photorealistic material rendering of objects in virtual reality systems and for visual scene analysis, e.g., recognition of complex real-world materials using bidirectional feature histograms or 3D textons.

Biomedical and biometric applications of the BTF include recognition of skin texture.

## See also

- [[Bidirectional scattering distribution function|BSDF]] == [[Bidirectional reflectance distribution function|BRDF]] + BTDF, a 4+1 dimensional function of the scattering distribution from a single point/pixel/vertex.
- Columbia Utrecht Reflectance and Texture Database
- BTF Database Bonn and Measurement Lab
- CVPR 2010 BTF Modeling Tutorial
- BTFbase - BTF compression based on a multi-level vector quantization (free BTF shader)
- UTIA BTF Database - a new source of publicly available bidirectional texture function measurements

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

- Bidirectional Texture Function Compression based on Multi-Level Vector Quantization: <http://www3.interscience.wiley.com/journal/123233573/abstract>
- Reflectance and texture of real world surfaces: <http://www.ece.rutgers.edu/~kdana>
- Visual Texture: Accurate Material Appearance Measurement, Representation and Modeling, Springer-Verlag London 2013: <https://www.springer.com/computer/image+processing/book/978-1-4471-4901-9>

---
Text from Wikipedia, "Bidirectional texture function", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1382482253), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
