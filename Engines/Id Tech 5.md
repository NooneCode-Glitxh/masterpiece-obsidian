---
type: engine
words: 826
sources: 14
source: "https://en.wikipedia.org/w/index.php?oldid=1388553842"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Id Tech 5"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Id_Tech_5_Logo.svg/500px-Id_Tech_5_Logo.svg.png"
---

# Id Tech 5

![Id Tech 5|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Id_Tech_5_Logo.svg/500px-Id_Tech_5_Logo.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Id_Tech_5_Logo.svg)*

**id Tech 5** is a proprietary [[Game engine|game engine]] developed by [[Id Software|id Software]]. The engine was first demonstrated at the WWDC 2007 by John D. Carmack on an eight-core computer; however, the demo used only a single core with single-threaded OpenGL implementation running on a 512 MB 7000 class Quadro video card. id Tech 5 was first used in the video game *[[Rage (video game)|Rage]]*, followed by *[[Wolfenstein - The New Order|Wolfenstein: The New Order]]*, *[[The Evil Within]]* and *[[Wolfenstein - The Old Blood|Wolfenstein: The Old Blood]]*. It was followed by [[Id Tech 6|id Tech 6]].

## Features

The initial demonstration of the engine featured 20 GB of texture data (using a more advanced MegaTexture approach called *Virtual Texturing*, which supports textures with resolutions up to 128,000 × 128,000 pixels), and a completely dynamic and changeable world. This technique allows the engine to automatically stream textures into memory as needed, meaning that developers need not concern themselves with memory restraints or texture limits. This has the advantage of simplifying the creation of content, by eliminating the need to adapt content for different platforms. The engine automatically optimizes resources for cross-platform development, making it possible to render the same models on different platforms, while creating them for only one platform, further simplifying cross-platform development.

One of the visually evident features the renderer included is a penumbra in the shadowing (soft edges), by using shadow maps. In contrast, id Tech 4, which featured volume-based shadows, had very sharply defined shadows. Numerous other advanced graphical effects such as various materials for lighting, [[High-dynamic-range rendering|high-dynamic-range rendering]]-centric effects, bloom, crepuscular rays ([[Volumetric lighting|volumetric lighting]]), radiosity, soft particles, pixel shader effects, alpha to coverage, post processing, Screen Space Reflection, dynamic water surfaces, procedural animation, cloth simulation, depth of field, and motion blur, are contained. Multi-threaded processing on the CPU is done for many of its tasks, including rendering, game logic, AI, physics, and sound processing.

The engine comes with a content-creation tools package called id Studio, which is supposed to be much more user-friendly and polished than in earlier versions. Previously, content creation required artists to run various command-line tools beyond the level editor's own tools, while id Tech 5 allows for all work to be done 'in-engine'.

While id Software used the engine solely for creating shooter games, the engine also has the capability to operate outside of this genre. Steve Nix from id Software stated that "Not only do we think people can make games outside the action-shooter space with our technology, we encourage it. We'd actually like to see those games made."

## Marketing and licensing

The engine was first publicly shown during the 2007 Apple Worldwide Developers Conference keynote address, then was later shown privately to an audience of potential licensees at E3 2007. The first public demonstration focusing exclusively on the engine took place at QuakeCon in the same year during the annual keynote held by John Carmack.

An interview with John Carmack, the lead graphics engine developer at id (at the time), indicated that like its predecessors, id Tech 5 would eventually be released as open-source. The move to open source would likely come many years after id Tech 5's release as a proprietary engine. At QuakeCon 2007, Carmack told LinuxGames that he would integrate as little proprietary software as possible into id Tech 5, as "eventually id Tech 5 is going to be open source also. This is still the law of the land at id, that the policy is that we’re not going to integrate stuff that’s going to make it impossible for us to do an eventual open source release." Carmack resigned from id in 2013, and no source code release followed the launch of [[Id Tech 6|id Tech 6]] in 2016.

At QuakeCon 2010, id CEO Todd Hollenshead announced that while id Tech 5 could be shared with internal ZeniMax Media developers, the engine will not be available for external licensing. On November 10, 2010, it was announced that the first ZeniMax internal developer to work with the engine would be [[MachineGames]].

## Void and Stem engines

During the development of *[[Dishonored 2]]*, [[Arkane Studios]] rewrote the majority of the id Tech 5 for purposes required for the development of the game. The new version of the engine was named the "Void" engine. Arkane removed unneeded elements from the engine like the mini open world and overhauled the graphics. The new engine was intended to improve in-game lighting and post-processing to help the game's visuals, and allow the game to visualize [[Subsurface scattering|subsurface scattering]]. The same engine was used in a standalone expansion pack *[[Dishonored - Death of the Outsider|Dishonored: Death of the Outsider]]*. Arkane later made their 2021 game *[[Deathloop]]* also using the upgraded Void engine.

During the development of *[[The Evil Within]]*, [[Tango Gameworks]] also made heavy changes to the id Tech 5 engine for their own game. During the development of *[[The Evil Within 2]]* further changes were made; the new version of the engine was named the "Stem" engine.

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

- From Texture Virtualization to Massive Parallelization, Id Software: <http://s09.idav.ucdavis.edu/talks/05-JP_id_Tech_5_Challenges.pdf>
- E3 Q&A: ids Nix on Tech 5 Engine licensing, GameSpot: <http://www.gamespot.com/news/6175061.html>
- RAGE 60fps demo on iPhone 4 by John Carmack, YouTube: <https://www.youtube.com/watch?v=hDI52v1ZUSQ>
- E3 2007: id Into the Future, IGN: <http://pc.ign.com/articles/804/804112p2.html>
- LinuxGames - Embrace your inner penguin: <http://www.linuxgames.com/archives/9374>
- id Tech 5 Rage Engine No Longer Up For External Licensing, Gamasutra: <https://www.gamedeveloper.com/programming/id-tech-5-i-rage-i-engine-no-longer-up-for-external-licensing>
- Void engine allows Arkane to push the boundaries in every corner, Gameplanet: <http://www.gameplanet.co.nz/pc/features/g57bd06ce9b1e3/Art-director-Sebastien-Mitton-on-Dishonored-2s-supernatural-systems/>
- Harvey Smith wants Dishonored to become a pen and paper RPG: <https://www.vg247.com/harvey-smith-wants-dishonored-to-become-a-pen-and-paper-rpg>
- Arkane is investigating Deathloops performance issues "as a priority", PCGamesN: <https://www.pcgamesn.com/deathloop/mixed-steam-reviews-performance-issues-stuttering>
- The Evil within | Polygon E3 2014, Polygon (website): <https://www.polygon.com/a/e3-2014/the-evil-within>
- The Evil Within -- First Look, IGN: <https://www.ign.com/articles/2013/04/22/the-evil-within-first-look>
- The Evil within 2 Powered by Modified idTech: STEM Engine: <https://www.relyonhorror.com/latest-news/evil-within-2-powered-modified-idtech-stem-engine/>

---
Text from Wikipedia, "Id Tech 5", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388553842), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
