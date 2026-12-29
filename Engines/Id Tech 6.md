---
type: engine
words: 727
sources: 18
source: "https://en.wikipedia.org/w/index.php?oldid=1388563490"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Id Tech 6"
---

# Id Tech 6

**id Tech 6** is a multiplatform [[Game engine|game engine]] developed by [[Id Software|id Software]]. It is the successor to [[Id Tech 5|id Tech 5]] and was first used to create the 2016 video game *[[Doom (2016 video game)|Doom]]*. Internally, the development team also used the codename *id Tech 666* to refer to the engine. The PC version of the engine is based on the Vulkan API and the OpenGL API.

John Carmack started talking about his vision regarding the engine that would succeed [[Id Tech 5|id Tech 5]] several years before the latter debuted in *[[Rage (video game)|Rage]]*, but following his departure from id Software in 2014, Tiago Sousa was hired to replace him as the lead renderer programmer at the company.

On June 24, 2009, id Software was acquired by ZeniMax Media. It was later announced in 2010 that id Software's technology would be available only to other companies also belonging to ZeniMax Media. It was followed up by [[Id Tech 7|id Tech 7]].

## Preliminary information

In 2008 and while id Tech 5 had yet to be fully formed, John Carmack said the next engine by id Software would be looking towards a direction where [[Ray tracing (graphics)|ray tracing]] and classic raster graphics would be mixed. The engine would work by raycasting the geometry represented by voxels (instead of triangles) stored in an octree. Carmack claimed that this format would also be a more efficient way to store the 2D data as well as the 3D geometry data, because of not having packing and bordering issues. The goal of the engine would be to virtualize geometry the same way that id Tech 5 virtualized textures. This would be a change from past engines which for the most part use mesh-based systems. However, he also explained during QuakeCon 08, that the hardware that would be capable of id Tech 6 did not yet exist at the time.

In July 2011, Carmack explained that id Software was beginning research for the development of id Tech 6. It's unknown if Carmack's vision of the engine at the time was still the same he described in 2008.

Eventually, the plans for a rendering approach with voxel-based raycasting were abandoned in favor of conventional mesh-based rasterization.

## Technology

An early version of the fourth main *Doom* game was being built on id Tech 5 but id Software restarted development in late 2011 to early 2012, after [[Bethesda Game Studios|Bethesda]] expressed concerns about its creative and technological direction. When development was restarted it was decided to begin with the id Tech 5-based *Rage* codebase but take "big leaps back in certain areas of tech" and "[merge] Doom features to Rage".

*Doom* was first shown to the public during QuakeCon 2014, where it was confirmed it was running on an early version of id Tech 6. The developers' goals when creating the engine were described as being able to drive good looking games running at 1080p on 60 fps but also reintroduce real-time dynamic lighting which was largely removed from id Tech 5. The engine still uses virtual textures (dubbed [[Id Tech 4|"MegaTextures"]] in id Tech 4 and 5) but they are of higher quality and no longer restrict the appearance of realtime lighting and shadows. Physically based rendering has also been confirmed. A technical analysis of *Doom* found that the engine supports motion blur, bokeh depth of field, HDR bloom, [[Shadow mapping|shadow mapping]], lightmaps, irradiance volumes, [[Image-based lighting|image-based lighting]], FXAA, [[Volumetric lighting|volumetric lighting]]/smoke, [[Destructible environment|destructible environment]]s, water physics, skin sub-surface scattering, SMAA and TSSAA anti-aliasing, [[Glossary of computer graphics|directional occlusion]], screen space reflections, normal maps, GPU accelerated particles which are correctly lit and shadowed, triple buffer v-sync which acts like fast sync, unified volumetric fog (every light, shadow, indirect lighting affects it, including water caustics / underwater light scattering), tessellated water surface (on the fly without GPU tessellation. Caustics are dynamically generated and derived from water surface), and chromatic aberration. On July 11, 2016, id Software released an update for the game that added support for Vulkan.

Following Carmack's departure from id Software, Tiago Sousa, who had worked as the lead R&D graphics engineer of several versions of the [[CryEngine]] at [[Crytek]], was hired to lead development of the rendering. Bethesda's Pete Hines has commented that while id Tech 6 reuses code written by Carmack, most of the decisions made about the engine's direction were taken after he left.

## See also

- First-person shooter engine
- List of game engines
- List of first-person shooter engines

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

- The new Doom game is just titled Doom, runs on id Tech 6, and more details, Polygon (website): <http://www.polygon.com/2014/7/17/5913883/doom-4-quakecon-reveal>
- id Tech 5 Rage Engine No Longer Up For External Licensing, Gamasutra: <https://www.gamedeveloper.com/programming/id-tech-5-i-rage-i-engine-no-longer-up-for-external-licensing>
- John Carmack on id Tech 6, Ray Tracing, Consoles, Physics and more, PC Perspective: <http://www.pcper.com/reviews/Graphics-Cards/John-Carmack-id-Tech-6-Ray-Tracing-Consoles-Physics-and-more>
- Current Generation Parallelism In Games, UC Davis: <http://s08.idav.ucdavis.edu/olick-current-and-next-generation-parallelism-in-games.pdf>
- E3 2008: The John Carmack Interview. Rage, id Tech 6, Doom 4 Details, and More!, Maximum PC: <http://www.maximumpc.com/article/features/e3_2008_the_john_carmack_interview_rage_id_tech_6_doom_4_details_and_more?page=0%2C1>
- John Carmack on id Tech 6, Ray Tracing, Consoles, Physics and more, PC Perspective: <http://www.pcper.com/article.php?aid=532>
- QuakeCon 08: id Tech 6 Will Utilize Hardware That Doesnt Exist Right Now; Next-Gen Will Still Be Polygon-Based, Maximum PC: <http://www.maximumpc.com/article/news/quakecon_08_id_tech_6_will_utilize_hardware_that_doesnt_exist_right_now_nextgen_will_still_be_polygonbased>
- Doom Creator More Excited About Games Now Than Ever, IndustryGamers: <http://www.industrygamers.com/news/doom-creator-more-excited-about-games-now-than-ever//article.php?aid=532>
- Five Years And Nothing To Show: How Doom 4 Got Off Track, Kotaku: <http://kotaku.com/five-years-and-nothing-to-show-how-doom-4-got-off-trac-468097062>
- Powering DOOM with id Tech 6, Bethesda Softworks: <https://www.youtube.com/watch?v=R6itJ19T99c>
- Doom debuts the new id Tech 6 engine, GameZone: <http://www.gamezone.com/news/doom-debuts-the-new-id-tech-6-engine-3424473>
- Doom Tech Analysis: The Best-Looking 60fps Console Shooter?, Digital Foundry: <https://www.youtube.com/watch?v=la0O0SyM3gg>

---
Text from Wikipedia, "Id Tech 6", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388563490), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
