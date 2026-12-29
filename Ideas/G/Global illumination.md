---
type: idea
words: 811
sources: 32
source: "https://en.wikipedia.org/w/index.php?oldid=1366158836"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-07-26
made: build.py
aliases:
  - "Global illumination"
image: "https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG"
---

# Global illumination

![Global illumination|360](https://upload.wikimedia.org/wikipedia/commons/6/6d/Activemarker2.PNG)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Activemarker2.PNG)*

**Global illumination** (**GI**), or **indirect illumination**, refers to a group of algorithms used in 3D computer graphics meant to add more realistic [[Computer graphics lighting|lighting]] to 3D scenes. Such algorithms take into account not only the light that comes directly from a light source (*direct illumination*), but also subsequent "bounces" where light rays are reflected by other surfaces in the scene (*indirect illumination*).

The term "global illumination" was first used by Turner Whitted in his paper "An improved illumination model for shaded display", to differentiate between illumination calculations at a local scale (using geometric information directly, such as in [[Phong shading]]), a microscopic scale (extending local geometry with microfacet detail), and a global scale, including not only the geometry itself but also the visibility of every other object in the scene. Theoretically, reflections, refractions, transparency, and shadows are all examples of global illumination, because when simulating them, one object affects the rendering of another (as opposed to an object being affected only by a direct source of light). In practice, however, only the simulation of [[Diffuse reflection|diffuse inter-reflection]] or caustics is called global illumination, especially in real-time settings.

## Algorithms

Global illumination is a key aspect to the realism of a 3D scene. Naive 3D lighting will only take into account direct light, meaning any light which radiates off a light source and bounces directly into the virtual camera. Shadows will appear completely dark, due to light not interacting with any other surface before it reaches the camera. As this is not what occurs in real life, we perceive the resulting image as incomplete. Applying full global illumination allows for the missing effects that makes an image feel more natural. However, global illumination is computationally more expensive and consequently much slower to generate.Most algorithms, especially those focusing on real-time solutions, model diffuse inter-reflection exclusively, which is a very important part of global illumination; however, some also model indirect specular reflections, refraction, and indirect shadowing, which allows for a closer approximation of the reality and produces more appealing images. The algorithms used to calculate the distribution of light energy between surfaces of a scene are closely related to heat transfer simulations performed using finite-element methods in engineering design.

[[Radiosity (computer graphics)|Radiosity]], [[Ray tracing (graphics)|ray tracing]], [[Beam tracing|beam tracing]], [[Cone tracing|cone tracing]], [[Path tracing|path tracing]], [[Metropolis light transport]] and [[Photon mapping|photon mapping]] are all examples of algorithms used for global illumination in offline settings, some of which may be used together to yield results that trade between accuracy and speed, depending on the implementation.

## Real-time applications

Achieving accurate computation of global illumination in real-time remains difficult. On one end, the diffuse inter-reflection component of global illumination is sometimes approximated by an "ambient" term in the lighting equation, which is also called "ambient lighting" or "ambient color" in 3D software. Though this method is one of the cheapest ways to simulate indirect lighting, when used alone it does not provide an adequately realistic effect. Ambient lighting is known to "flatten" shadows in 3D scenes, making the overall visual effect more bland. Beyond ambient lighting, techniques which trace the path of light accurately have historically been either too slow for consumer hardware or limited to static and precomputed environments. A classic real-time approach is precomputed radiance transfer, which precomputes light transport so that low-frequency lighting can be changed in real time while preserving effects such as soft shadows and interreflections, but its original form generally assumed fixed geometry and could not vary lighting and view simultaneously in real time. This proves problematic, as most applications allow for input from a user that can affect their surroundings, and the precalculation steps may introduce constraints upon the artists. Consequently, research has been dedicated to finding a balance between adequate performance, accurate visual results, and interactivity.

Starting with Nvidia's RTX 20 series, consumer graphics hardware has been extended to allow for ray tracing computations to be performed in real time through hardware acceleration. This has allowed for further improvements, as applications can now harness the power of this acceleration to provide not only precise lighting results, but the ability to affect said lighting dynamically. Some content that has taken advantage of this capability includes [[Cyberpunk 2077]], [[Indiana Jones and the Great Circle]], and [[Alan Wake 2]], among others.

For an overview of the current state of real-time global illumination, see or.

## Procedure

Algorithms which attempt to simulate global illumination are numerical approximations of the rendering equation. Well-known algorithms for computing global illumination include [[Path tracing|path tracing]], [[Photon mapping|photon mapping]] and [[Radiosity (computer graphics)|radiosity]]. The following approaches can be distinguished here:
- Inversion:

 - Not applied in practice
- Expansion:

 - Bi-directional approach: [[Photon mapping]] + Distributed ray tracing, Bi-directional path tracing, [[Metropolis light transport]]
- Iteration:

 - [[Radiosity (computer graphics)|Radiosity]]

A full overview can be found in.

## See also

- Rendering equation
- Bias of an estimator
- [[Bidirectional scattering distribution function]]
- Consistent estimator
- [[Unbiased rendering]]
- Category:Global illumination software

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

- An improved illumination model for shaded display: <https://dl.acm.org/doi/10.1145/358876.358882>
- The Magic of Computer Graphics, CRC Press: <https://play.google.com/store/books/details?id=YjLOBQAAQBAJ>
- Precomputed Radiance Transfer for Real-Time Rendering in Dynamic, Low-Frequency Lighting Environments, Microsoft Research: <https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/prt.pdf>
- Precomputation-Based Rendering: <https://cseweb.ucsd.edu/~viscomp/classes/cse274/wi26/papers/prtsurvey.pdf>
- List of games that support ray tracing, PCGamingWiki: <https://www.pcgamingwiki.com/wiki/List_of_games_that_support_ray_tracing>
- NVIDIA DLSS & GeForce RTX: List Of All Games, Engines And Applications Featuring GeForce RTX-Powered Technology And Features, NVIDIA: <https://www.nvidia.com/en-us/geforce/news/nvidia-rtx-games-engines-apps/>
- The state-of-art of Dynamic Global Illumination in video-games: <https://enjmin.cnam.fr/recherche/le-blog/l-etat-d-avancement-de-la-dynamique-d-illumination-globale-dans-les-jeux-video-par-benoit-toth-1322932.kjsp?RH=1570198561448>
- Overview of Real-Time Global Illumination Rendering Methods without Pre-Processing: <https://www.jcad.cn/en/article/doi/10.3724/SP.J.1089.2024-00683>
- Toshiya Hachisuka at UTokyo, ci.i.u-tokyo.ac.jp: <http://www.ci.i.u-tokyo.ac.jp/~hachisuka/>
- Instant Radiosity: Keller (SIGGRAPH 1997), Cs.cornell.edu: <https://www.cs.cornell.edu/courses/cs6630/2012sp/slides/Boyadzhiev-Matzen-InstantRadiosity.pdf>
- Point-based Global Illumination, perso.telecom-paristech.fr: <https://perso.telecom-paristech.fr/boubek/PBGI/#topics>
- Point Based Global Illumination: An introduction, KU Leuven: <http://www.karstendaemen.com/thesis/files/intro_pbgi.pdf>

---
Text from Wikipedia, "Global illumination", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1366158836), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
