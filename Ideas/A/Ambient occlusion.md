---
type: idea
words: 791
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1376838951"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-26
made: build.py
aliases:
  - "Ambient occlusion"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/91/AmbientOcclusion_German.jpg/500px-AmbientOcclusion_German.jpg"
---

# Ambient occlusion

![Ambient occlusion|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/91/AmbientOcclusion_German.jpg/500px-AmbientOcclusion_German.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AmbientOcclusion_German.jpg)*

In 3D computer graphics, [[3D modeling|modeling]], and [[Computer animation|animation]], **ambient occlusion** is a [[Shading|shading]] and [[Rendering (computer graphics)|rendering]] technique used to calculate how exposed each point in a scene is to [[Shading|ambient lighting]]. For example, the interior of a tube is typically more occluded (and hence darker) than the exposed outer surfaces, and becomes darker the deeper inside the tube one goes.

Ambient occlusion can be seen as an accessibility value that is calculated for each surface point. In scenes with open sky this is done by estimating the amount of visible sky for each point, while in indoor environments only objects within a certain radius are taken into account and the walls are assumed to be the origin of the ambient light. The result is a [[Diffuse reflection|diffuse]], non-directional shading effect that casts no clear shadows, but that darkens enclosed and sheltered areas and can affect the rendered image's overall tone. It is often used as a post-processing effect.

Unlike local methods such as [[Phong shading]], ambient occlusion is a global method, meaning that the illumination at each point is a function of other geometry in the scene. However, it is a very crude approximation to full [[Global illumination|global illumination]]. The appearance achieved by ambient occlusion alone is similar to the way an object might appear on an overcast day.

The first method that allowed simulating ambient occlusion in real time was developed by the research and development department of [[Crytek]] ([[CryEngine|CryEngine 2]]). With the release of hardware capable of real time ray tracing (GeForce 20 series) by Nvidia in 2018, [[Ray tracing (graphics)|ray traced]] ambient occlusion (RTAO) became possible in games and other real time applications. This feature was added to the [[Unreal Engine]] with version 4.22.

## Implementation

In the absence of hardware-assisted [[Ray tracing (graphics)|ray traced]] ambient occlusion, real-time applications such as computer games can use [[Screen space ambient occlusion|screen space ambient occlusion]] (SSAO) techniques such as horizon-based ambient occlusion (HBAO) and ground-truth ambient occlusion (GTAO) as a faster approximation of true ambient occlusion, using [[Z-buffering|per-pixel depth]], rather than scene geometry, to form an ambient occlusion map.

Ambient occlusion is related to accessibility shading, which determines appearance based on how easy it is for a surface to be touched by various elements (e.g., dirt, light, etc.). It has been popularized in production animation due to its relative simplicity and efficiency.

The ambient occlusion shading model offers a better perception of the 3D shape of the displayed objects. This was shown in a paper where the authors report the results of perceptual experiments showing that depth discrimination under diffuse uniform sky lighting is superior to that predicted by a direct lighting model.

The occlusion at a point on a surface with normal can be computed by integrating the visibility function over the hemisphere with respect to projected solid angle:

where is the visibility function at , defined to be zero if is occluded in the direction and one otherwise, and is the infinitesimal solid angle step of the integration variable . A variety of techniques are used to approximate this integral in practice: perhaps the most straightforward way is to use the Monte Carlo method by casting rays from the point and testing for intersection with other scene geometry (i.e., ray casting). Another approach (more suited to hardware acceleration) is to render the view from by [[Rasterisation|rasterizing]] black geometry against a white background and taking the (cosine-weighted) average of rasterized fragments. This approach is an example of a "gathering" or "inside-out" approach, whereas other algorithms (such as depth-map ambient occlusion) employ "scattering" or "outside-in" techniques.

In addition to the ambient occlusion value, a "bent normal" vector is often generated, which points in the average direction of occluded samples. The bent normal can be used to look up incident radiance from an environment map to approximate [[Image-based lighting|image-based lighting]]. However, there are some situations in which the direction of the bent normal is a misrepresentation of the dominant direction of illumination, e.g.,

In this example, light may reach the point p only from the left or right sides, but the bent normal points to the average of those two sources, which is directly toward the obstruction.

### Variants

- [[Screen space ambient occlusion]] (SSAO)
- [[Screen space directional occlusion]] (SSDO)
- [[Ray-traced ambient occlusion]] (RTAO)
- High Definition Ambient Occlusion (HDAO)
- Horizon Based Ambient Occlusion+ (HBAO)
- Alchemy Ambient Occlusion (AAO)
- Angle Based Ambient Occlusion (ABAO)
- Pre Baked Ambient Occlusion (PBAO)
- Voxel Accelerated Ambient Occlusion (VXAO)
- Ground Truth based Ambient Occlusion (GTAO)

## Recognition

In 2010, Hayden Landis, Ken McGaugh and Hilmar Koch were awarded a Scientific and Technical Academy Award for their work on ambient occlusion rendering.

## See also

- [[Global illumination]]
- [[Photon mapping]]
- Radiosity
- [[Ray tracing (graphics)|Ray tracing]]
- [[High-dynamic-range rendering]]
- Blender (software)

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

- AMBIENT OCCLUSION: AN EXTENSIVE GUIDE ON ITS ALGORITHMS AND USE IN VR, ARVIlab: <https://vr.arvilab.com/blog/ambient-occlusion>
- Ray Traced Ambient Occlusion, Nvidia: <https://www.youtube.com/watch?v=yag6e2Npw4M>
- Unreal Engine Adds Support for DX12 Raytracing, ExtremeTech: <https://www.extremetech.com/computing/285701-unreal-engine-adds-support-for-dx12-raytracing>
- Practical Realtime Strategies for Accurate Indirect Occlusion: <http://iryoku.com/downloads/Practical-Realtime-Strategies-for-Accurate-Indirect-Occlusion.pdf>

---
Text from Wikipedia, "Ambient occlusion", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1376838951), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
