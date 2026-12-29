---
type: idea
words: 516
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1389584951"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-04
made: build.py
aliases:
  - "Phong shading"
image: "https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG"
---

# Phong shading

![Phong shading|360](https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Activemarker2.PNG)*

**Phong shading**, **Phong interpolation**, or **normal-vector interpolation shading** is an interpolation technique for surface [[Shading|shading]] invented by computer graphics pioneer Bui Tuong Phong. Phong shading interpolates surface normals across rasterized polygons and computes pixel colors based on the interpolated normals and a reflection model. *Phong shading* may also refer to the specific combination of Phong interpolation and the [[Phong reflection model]].

## History

Phong shading and the [[Phong reflection model]] were developed at the University of Utah by Bui Tuong Phong, who published them in his 1973 Ph.D. dissertation and a 1975 paper. Phong's methods were considered radical at the time of their introduction, but have since become the *de facto* baseline shading method for many rendering applications. Phong's methods have proven popular due to their generally efficient use of computation time per rendered pixel.

## Phong interpolation

Phong shading improves upon [[Gouraud shading]] and provides a better approximation of the shading of a smooth surface. Phong shading assumes a smoothly varying surface normal vector. The Phong interpolation method works better than Gouraud shading when applied to a reflection model with small [[Specular highlight|specular highlight]]s such as the Phong reflection model.

The most serious problem with Gouraud shading occurs when specular highlights are found in the middle of a large polygon. Since these specular highlights are absent from the polygon's vertices and Gouraud shading interpolates based on the vertex colors, the specular highlight will be missing from the polygon's interior. This problem is fixed by Phong shading.

Unlike Gouraud shading, which interpolates colors across polygons, in Phong shading, a normal vector is linearly interpolated across the surface of the polygon from the polygon's vertex normals. The surface normal is interpolated and normalized at each pixel and then used in a reflection model, e.g. the [[Phong reflection model]], to obtain the final pixel color. Phong shading is more computationally expensive than Gouraud shading since the reflection model must be computed at each pixel instead of at each vertex.

In modern graphics hardware, variants of this algorithm are implemented using pixel or fragment shaders.

## Phong reflection model

*Phong shading* may also refer to the specific combination of Phong interpolation and the [[Phong reflection model]], which is an empirical model of local illumination. It describes the way a surface reflects light as a combination of the [[Diffuse reflection|diffuse reflection]] of rough surfaces with the specular reflection of shiny surfaces. It is based on Bui Tuong Phong's informal observation that shiny surfaces have small intense [[Specular highlight|specular highlight]]s, while dull surfaces have large highlights that fall off more gradually. The reflection model also includes an *ambient* term to account for the small amount of light that is scattered about the entire scene.

## See also

- [[List of common shading algorithms]]
- Blinn–Phong shading model – Phong reflection model modified to trade precision with computing efficiency
- Flat shading – shading of polygons with a single color
- [[Gouraud shading]] – shading of polygons by interpolating colors that are computed at vertices
- [[Phong reflection model]] – reflection model often used with Phong shading
- [[Specular highlight]] – other specular lighting equations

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
Text from Wikipedia, "Phong shading", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1389584951), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
