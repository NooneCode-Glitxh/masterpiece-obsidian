---
type: engine
words: 417
sources: 12
source: "https://en.wikipedia.org/w/index.php?oldid=1388588630"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Id Tech 7"
---

# Id Tech 7

**id Tech 7** is a multiplatform proprietary [[Game engine|game engine]] developed by [[Id Software|id Software]]. As part of the id Tech series of game engines, it is the successor to [[Id Tech 6|id Tech 6]]. The software was first demonstrated at QuakeCon 2018 as part of the id Software announcement of *[[Doom Eternal]]*.

*[[Indiana Jones and the Great Circle]]* features a fork of id Tech 7 known as "Motor".

## Technology

id Tech 7 features ten times the geometric detail of id Tech 6 and higher texture fidelity. Moreover the capabilities of the game engine allow it to have a new system called "Destructible Demons", in which enemies' bodies become progressively destroyed and deteriorate in combat as they suffer damage. On PC, id Tech 7 supports Vulkan rendering only. Ray tracing and DLSS were added in June 2021. According to engine developer Axel Gneiting, the engine doesn't have a "main thread"; everything is implemented as jobs.

### Improvements in comparison to id Tech 6

- 1 million fewer lines of code, due in part to the removal of the OpenGL render-engine
- Unified HDR lighting and shadowing
- Full HDR support on PS4, PS4 Pro, PS5, Xbox One S, Xbox One X, Xbox Series S, Xbox Series X, PC and Stadia
- Multi PBR material compositing, blending, and painting
- Increased texture fidelity and geometric detail due to removal of MegaTexture pipeline, used since [[Id Tech 4|id Tech 4]]
- Enhanced global illumination quality
- Greatly improved particle system as more particles are running on the GPU, which allows for bigger explosions, more atmospheric volumetrics and more vibrant particle effects
- The framerate limit has been increased to 1000 FPS. The frame limit was 250 FPS in id Tech 6.
- Rewritten jobs-system to use all available CPU cores more efficiently
- Improved post-processing effects, including more detailed anti-aliasing and enhanced motion blur
- Support for gameplay areas twice the size of those in id Tech 6
- Improved image streaming
- Expanded decal system
- Improved LOD system
- Improved animation system, supporting Alembic animations caching.
- New GPU triangle-, light- and occlusion-culling system to not render what is offscreen
- Dramatically improved compression
- Improved level loading times, including after death screens
- DLSS 2.3.0
- Ray-traced reflections on PlayStation 5, Xbox Series X (not available on Xbox Series S) and PCs with hardware accelerated [[Ray tracing (graphics)|ray tracing]]
- Variable rate shading on Xbox Series X and Xbox Series S

## See also

- First-person shooter engine
- List of game engines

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

- Indiana Jones and the Great Circle review: most cinematic game ever made, Creative Bloq: <https://www.creativebloq.com/entertainment/gaming/indiana-jones-and-the-great-circle-review-most-cinematic-game-ever-made>
- DOOM Eternal tech details: id Tech 7 can display 10 times higher geometric detail, demons will be destructible, www.dsogaming.com: <https://www.dsogaming.com/news/doom-eternal-tech-details-id-tech-7-can-display-10-times-higher-geometric-detail-demons-will-be-destructible/>
- GDC 2019 Developer Session: First Light – Bringing DOOM to Stadia, Google Stadia: <https://www.youtube.com/watch?v=qdz4b5psrhE&t=2322>
- DOOM Eternal: How id Tech 7 Is Maximized for Current Tech and Next-Gen, IGN First: <https://www.youtube.com/watch?v=9S5ABf53rDo>
- Doom Eternal Engine Upgrades: id Software Reveals New Details!, Digital Foundry: <https://www.youtube.com/watch?v=aCOklD_PVLo>
- Doom Eternal – The Digital Foundry Tech Review – id Tech 7 Is Incredible, Digital Foundry: <https://www.youtube.com/watch?v=UsmqWSZpgJY>
- NVIDIA Officially Announces DLSS 2.3, TechPowerUp: <https://www.techpowerup.com/289038/nvidia-officially-announces-dlss-2-3>
- DLSS Keeps Getting Better – Nvidia Launches DLSS 2.3, OC3D: <https://overclock3d.net/news/gpu-displays/dlss_keeps_getting_better_nvidia_launches_dlss_2_3/>
- DOOM Eternal - Next Gen & Update 6 Release Notes, Bethesda Slayer Club: <https://slayersclub.bethesda.net/en/article/1KfyxFsr3bsnLNW4LXa2f9/doom-eternal-next-gen-update-6-release-notes>
- Doom Eternal ushers in idTech 7, bloody new powers, Ars Technica: <https://arstechnica.com/gaming/2018/08/doom-eternal-reveals-new-powers-puts-hell-back-on-earth/>
- Doom Eternal Unleashes Bloody Debut Gameplay at QuakeCon, Wccftech: <https://wccftech.com/doom-eternal-debut-gameplay-quakecon/>
- DOOM Eternal tech details: id Tech 7 can display 10 times higher geometric detail, demons will be destructible, DSOG – Dark Side of Gaming: <https://www.dsogaming.com/news/doom-eternal-tech-details-id-tech-7-can-display-10-times-higher-geometric-detail-demons-will-be-destructible/>

---
Text from Wikipedia, "Id Tech 7", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388588630), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
