---
type: idea
words: 428
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1359523871"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-15
made: build.py
aliases:
  - "Lambertian reflectance"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/58/Lambert2.svg/500px-Lambert2.svg.png"
---

# Lambertian reflectance

![Lambertian reflectance|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/5/58/Lambert2.svg/500px-Lambert2.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lambert2.svg)*

**Lambertian reflectance** is the property that defines an ideal "matte" or [[Diffuse reflection|diffusely reflecting]] surface. The apparent brightness of a Lambertian surface to an observer is the same regardless of the observer's angle of view. More precisely, the reflected radiant intensity obeys Lambert's cosine law, which makes the reflected radiance the same in all directions. Lambertian reflectance is named after Johann Heinrich Lambert, who introduced the concept of perfect diffusion in his 1760 book *Photometria*.

## Examples

Unfinished wood exhibits roughly Lambertian reflectance, but wood finished with a glossy coat of polyurethane does not, since the glossy coating creates [[Specular highlight|specular highlight]]s. Though not all rough surfaces are Lambertian, this is often a good approximation, and is frequently used when the characteristics of the surface are unknown.

Spectralon is a material which is designed to exhibit an almost perfect Lambertian reflectance.

## Use in computer graphics

In computer graphics, Lambertian reflection is often used as a model for [[Diffuse reflection|diffuse reflection]]. This technique causes all closed polygons (such as a triangle within a 3D mesh) to reflect light equally in all directions when rendered. The reflection decreases when the surface is tilted away from being perpendicular to the light source, however, because the area is illuminated by a smaller fraction of the incident radiation.

The reflection is calculated by taking the dot product of the surface's unit normal vector, , and a normalized light-direction vector, , pointing from the surface to the light source. This number is then multiplied by the color of the surface and the intensity of the light hitting the surface:

,

where is the brightness of the diffusely reflected light, is the color and is the intensity of the incoming light. Because

,

where is the angle between the directions of the two vectors, the brightness will be highest if the surface is perpendicular to the light vector, and lowest if the light vector intersects the surface at a grazing angle.

Lambertian reflection from polished surfaces is typically accompanied by specular reflection (gloss), where the surface luminance is highest when the observer is situated at the perfect reflection direction (i.e. where the direction of the reflected light is a reflection of the direction of the incident light in the surface), and falls off sharply.

## Other waves

While Lambertian reflectance usually refers to the reflection of light by an object, it can be used to refer to the reflection of any wave. For example, in ultrasound imaging, "rough" tissues are said to exhibit Lambertian reflectance.

## See also

- [[List of common shading algorithms]]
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

## Where the facts come from

- Light Scattering Technology for Food Property, Quality and Safety Assessment, CRC Press: <https://books.google.com/books?id=phZjDAAAQBAJ&pg=PA26>
- Interactive Computer Graphics: A Top-Down Approach Using OpenGL, Addison-Wesley: <https://books.google.com/books?id=Fsy_QgAACAAJ>
- GPU-Based Simulation of Ultrasound Imaging Artifacts for Cryosurgery Training: <http://dx.doi.org/10.1177/1533034615623062>

---
Text from Wikipedia, "Lambertian reflectance", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1359523871), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
