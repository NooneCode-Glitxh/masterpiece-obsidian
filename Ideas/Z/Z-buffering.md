---
type: idea
words: 1675
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1386774987"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-20
made: build.py
aliases:
  - "Z-buffering"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Z_buffer.svg/500px-Z_buffer.svg.png"
---

# Z-buffering

![Z-buffering|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Z_buffer.svg/500px-Z_buffer.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Z_buffer.svg)*

A **z-buffer**, also known as a **depth buffer**, is a type of data buffer used in computer graphics to store the depth information of fragments. The values stored represent the distance to the camera, with 0 being the closest. The encoding scheme may be flipped with the highest number being the value closest to camera.

In a [[Graphics pipeline|3D-rendering pipeline]], when an object is projected on the screen, the depth (z-value) of a generated fragment in the projected screen image is compared to the value already stored in the buffer (**depth test**), and replaces it if the new value is closer. It works in tandem with the rasterizer, which computes the colored values. The fragment output by the rasterizer is saved if it is not overlapped by another fragment.

Z-buffering is a technique used in almost all contemporary computers, laptops, and mobile phones for generating 3D computer graphics. The primary use now is for [[Video game graphics|video games]], which require fast and accurate processing of 3D scenes.

## Usage

### Occlusion

Determining what should be displayed on the screen and what should be omitted is a multi-step process utilising various [[Hidden-surface determination|techniques]]. Using a z-buffer is the final step in this process.

Each time an object is rendered into the framebuffer the z-buffer is used to compare the z-values of the fragments with the z-value already in the z-buffer (i.e., check what is closer), if the new z-value is closer than the old value, the fragment is written into the framebuffer and this new closer value is written into the z-buffer. If the z-value is further away than the value in the z-buffer, the fragment is discarded. This is repeated for all objects and surfaces in the scene (often in parallel). In the end, the z-buffer will allow correct reproduction of the usual depth perception: a close object hides one further away. This is called **depth testing**.

The granularity of a z-buffer has a great influence on the scene quality: the traditional 16-bit z-buffer can result in artifacts (called "[[Z-fighting|z-fighting]]" or **stitching**) when two objects are very close to each other. A more modern 24-bit or 32-bit z-buffer behaves much better, although the problem cannot be eliminated without additional algorithms. An 8-bit z-buffer is almost never used since it has too little precision.

### Shadow mapping

Z-buffer data obtained from rendering a surface from a light's point-of-view permits the creation of shadows by the [[Shadow mapping|shadow mapping]] technique.

## History

Z-buffering was first described in 1974 by Wolfgang Straßer in his PhD thesis on fast algorithms for rendering occluded objects. A similar solution to determining overlapping polygons is the painter's algorithm, which is capable of handling non-opaque scene elements, though at the cost of efficiency and incorrect results.

Z-buffers are often implemented in hardware within consumer graphics cards. Z-buffering is also used (implemented as software as opposed to hardware) for producing computer-generated special effects for films.

## Developments

Even with small enough granularity, quality problems may arise when precision in the z-buffer's distance values are not spread evenly over distance. Nearer values are much more precise (and hence can display closer objects better) than values that are farther away. Generally, this is desirable, but sometimes it will cause artifacts to appear as objects become more distant. A variation on z-buffering which results in more evenly distributed precision is called **w-buffering** (see below).

At the start of a new scene, the z-buffer must be cleared to a defined value, usually 1.0, because this value is the upper limit (on a scale of 0 to 1) of depth, meaning that no object is present at this point through the viewing frustum.

The invention of the z-buffer concept is most often attributed to Edwin Catmull, although Wolfgang Straßer described this idea in his 1974 Ph.D. thesis months before Catmull's invention.

On older PC graphics cards (usually from the year 1999 to 2005), z-buffer management uses a significant chunk of the available memory bandwidth. Various methods have been employed to reduce the performance cost of z-buffering, such as lossless compression (computer resources to compress/decompress are cheaper than bandwidth) and ultra-fast hardware z-clear that makes obsolete the "one frame positive, one frame negative" trick (skipping inter-frame clear altogether using signed numbers to cleverly check depths).

Some games, notably several games later in the Nintendo 64's life cycle, decided to either minimize z-buffering (for example, rendering the background first without z-buffering and only using z-buffering for the foreground objects) or to omit it entirely, to reduce memory bandwidth requirements and memory requirements respectively. [[Super Smash Bros|Super Smash Bros.]] and [[F-Zero X]] are two Nintendo 64 games that minimized z-buffering to increase framerates. Several [[Factor 5]] games also minimized or omitted z-buffering. On the Nintendo 64 z-Buffering can consume up to 4x as much bandwidth as opposed to not using z-buffering.

[[MechWarrior 2 - 31st Century Combat|Mechwarrior 2]] on PC supported resolutions up to 800 × 600 on the original 4 MB 3dfx Voodoo due to not using z-buffering.

## Z-culling

In [[Rendering (computer graphics)|rendering]], z-culling is early pixel elimination based on depth, a method that provides an increase in performance when rendering of hidden surfaces is costly. It is a direct consequence of z-buffering, where the depth of each pixel candidate is compared to the depth of the existing geometry behind which it might be hidden.

When using a z-buffer, a pixel can be culled (discarded) as soon as its depth is known, which makes it possible to skip the entire process of lighting and texturing a pixel that would not be visible anyway. Also, time-consuming pixel shaders will generally not be executed for the culled pixels. This makes z-culling a good optimization candidate in situations where fillrate, lighting, texturing, or pixel shaders are the main bottlenecks.

While z-buffering allows the geometry to be unsorted, sorting polygons by increasing depth (thus using a reverse painter's algorithm) allows each screen pixel to be rendered fewer times. This can increase performance in fillrate-limited scenes with large amounts of overdraw, but if not combined with z-buffering it suffers from severe problems such as:
- polygons occluding one another in a cycle (e.g. triangle A occludes B, B occludes C, C occludes A)
- the lack of any canonical "closest" point on a triangle (i.e. no matter whether one sorts triangles by their centroid or closest point or furthest point, one can always find two triangles A and B such that A is "closer" but in reality B should be drawn first).

As such, a reverse painter's algorithm cannot be used as an alternative to z-culling (without strenuous re-engineering), except as an optimization to z-culling. For example, an optimization might be to keep polygons sorted according to x/y-location and z-depth to provide bounds, in an effort to quickly determine if two polygons might possibly have an occlusion interaction.

## Mathematics

The range of depth values in camera space to be rendered is often defined between a and value of .

After a perspective transformation, the new value of , or , is defined by:

After an orthographic projection, the new value of , or , is defined by:

where is the old value of in camera space, and is sometimes called or .

The resulting values of are normalized between the values of –1 and 1, where the plane is at –1 and the plane is at 1. Values outside of this range correspond to points which are not in the viewing frustum, and shouldn't be rendered.

### Fixed-point representation

Typically, these values are stored in the z-buffer of the hardware graphics accelerator in fixed point format. First they are normalized to a more common range which is [0, 1] by substituting the appropriate conversion into the previous formula:

Simplifying:

Second, the above formula is multiplied by where d is the depth of the z-buffer (usually 16, 24, or 32 bits) and rounding the result to an integer:

This formula can be inverted and derived in order to calculate the z-buffer resolution (the "granularity" mentioned earlier). The inverse of the above :

where

The z-buffer resolution in terms of camera space would be the incremental value resulted from the smallest change in the integer stored in the z-buffer, which is +1 or –1. Therefore, this resolution can be calculated from the derivative of as a function of :

Expressing it back in camera space terms, by substituting by the above :

This shows that the values of are grouped much more densely near the plane, and much more sparsely farther away, resulting in better precision closer to the camera. The smaller is, the less precision there is far away—having the plane set too closely is a common cause of undesirable rendering artifacts in more distant objects.

To implement a z-buffer, the values of are linearly interpolated across screen space between the vertices of the current polygon, and these intermediate values are generally stored in the z-buffer in fixed point format.

### W-buffer

To implement a w-buffer, the old values of in camera space, or , are stored in the buffer, generally in floating point format. However, these values cannot be linearly interpolated across screen space from the vertices—they usually have to be inverted, interpolated, and then inverted again. The resulting values of , as opposed to , are spaced evenly between and . There are implementations of the w-buffer that avoid the inversions altogether.

Whether a z-buffer or w-buffer results in a better image depends on the application.

## Algorithmics

The following pseudocode demonstrates the process of z-buffering:

// First of all, initialize the depth of each pixel.

d(i, j) = infinite // Max length

// Initialize the color value for each pixel to the background color

c(i, j) = background color

// For each polygon, do the following steps:

for (each pixel in polygon's projection)

{

// Find depth, i.e., z, of polygon

// at (x, y) corresponding to pixel (i, j)

if (z &lt; d(i, j))

{

d(i, j) = z;

c(i, j) = color;

}

}

## See also

- [[Z-fighting]]
- Irregular z-buffer
- Z-order
- A-buffer
- Depth map
- HyperZ
- [[Stencil buffer]]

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

- Real-Time Rendering, Fourth Edition, CRC Press: <https://books.google.com/books?id=0g1mDwAAQBAJ&dq=%22shadow+mapping%22+%22z-buffer%22&pg=PA234>
- Schnelle Kurven- und Flächendarstellung auf grafischen Sichtgeräten: <https://isgwww.cs.uni-magdeburg.de/graphics/misc/Wolfgang_Stra%C3%9Fer_Schnelle_Kurven-_und_Flaechendarstellung_auf_grafischen_Sichtgeraeten.pdf>
- How I implemented MegaTextures on real Nintendo 64 hardware: <https://www.youtube.com/watch?v=Sf036fO-ZUk>
- 3D Acceleration Comparison Ep11: Mechwarrior 2 - 3DFX / PowerVR / S3 Virge / ATI Rage / Matrox Mys: <https://www.youtube.com/watch?v=wWzWdwj9NvU>
- Open GL / FAQ 2 - Depth Buffer Precision: <https://www.khronos.org/opengl/wiki/Depth_Buffer_Precision#Why_is_my_depth_buffer_precision_so_poor.3F>
- Depth buffer - the gritty details: <http://www.codermind.com/articles/Depth-buffer-tutorial.html>
- Learning to Love your Z-buffer: <https://www.sjbaker.org/steve/omniv/love_your_z_buffer.html>

---
Text from Wikipedia, "Z-buffering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1386774987), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
