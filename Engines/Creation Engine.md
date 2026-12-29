---
type: engine
words: 987
sources: 40
source: "https://en.wikipedia.org/w/index.php?oldid=1388566957"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Creation Engine"
---

# Creation Engine

**Creation Engine** is a [[Game engine|3D video game engine]] created by [[Bethesda Game Studios]] based on the [[Gamebryo]] engine. The Creation Engine has been used to create [[Role-playing video game|role-playing video game]]s such as *[[The Elder Scrolls V - Skyrim|The Elder Scrolls V: Skyrim]]*, *[[Fallout 4]]*, and *[[Fallout 76]].* A new iteration of the engine, Creation Engine 2, was used to create *[[Starfield (video game)|Starfield]].* A third iteration of the engine, Creation Engine 3, is currently in development for the production of *[[The Elder Scrolls VI - Sentinel|The Elder Scrolls VI: Sentinel]]* and *Fallout 5*. The Creation Engine has been tailor-made for large-scale open-world RPGs.

## Development

After using the [[Gamebryo]] engine to create *[[The Elder Scrolls III - Morrowind|The Elder Scrolls III: Morrowind]]*, *[[The Elder Scrolls IV - Oblivion|The Elder Scrolls IV: Oblivion]]*, and *[[Fallout 3]]*, Bethesda decided that Gamebryo's capabilities were becoming too outdated and began work on the Creation Engine for their next game, *[[The Elder Scrolls V - Skyrim|The Elder Scrolls V: Skyrim]]*, by forking the codebase used for *Fallout 3*.

Following the completion of *Skyrim*, Bethesda set out to enhance the graphical core of the Creation Engine by first adding a physically based [[Deferred shading|deferred]] renderer to allow for more dynamic lighting and to paint materials object surfaces with realistic materials. Bethesda worked with technology company Nvidia to implement [[Volumetric lighting|volumetric lighting]] through a technique that makes use of hardware tesselation. Additionally, the updated version of the Creation Engine powering Bethesda's *[[Fallout 4]]* offers more advanced character generation.

[[Bethesda Game Studios Austin]] (at the time BattleCry Studios) was tasked with modifying the Creation Engine to support multiplayer content in preparation for the development of *[[Fallout 76]]* shortly before the release of *Fallout 4*, while Bethesda Game Studios began development of *[[Starfield (video game)|Starfield]]* and downloadable content for *Fallout 4*. In conjunction with [[Id Software|id Software]], another ZeniMax subsidiary, BattleCry attempted to integrate id's *[[Quake (series)|Quake]]* [[Ideas/N/Netcode|netcode]] into *Fallout 4*'s engine. This was considered a challenge by experts in the online game industry. A primary issue facing the developers was that components of the core engine (dating back to Gamebryo used in *The Elder Scrolls III: Morrowind*) such as quests or world loading were designed centering on a single player (dubbed "Atlas" by the developers for its role in holding up the fabric of the loaded game world), a paradigm that would need to fundamentally change to allow multiple players spanning multiple worlds.

In addition to the network changes to the engine used in *Fallout 4*, the *Fallout 76* implementation of the engine was described at the game's E3 reveal as having "all new rendering, lighting, and landscape technology". Bethesda Game Studios claims the improvements also allow for a 16× increase in detail and the ability to view unique weather systems occurring at a distance.

### Creation Engine 2

In November 2020 at the Develop: Brighton online conference, Todd Howard confirmed that the studio was rebuilding the Creation Engine for their next-generation games. Bethesda revealed in June 2021 that they were working on a new iteration of the engine called Creation Engine 2, and that it would power their upcoming games *[[Starfield (video game)|Starfield]]* and *The Elder Scrolls VI*. Creation Engine 2 is Bethesda's largest overhaul to the engine since *[[The Elder Scrolls IV - Oblivion|The Elder Scrolls IV: Oblivion]]* and features real-time global illumination and advanced volumetric lighting. Creation Engine 2 also features improved post-processing effects, upgrades to animation and physics, and will serve as a technological baseline for future games.

### Creation Engine 3

On February 18, 2026, Todd Howard revealed that *The Elder Scrolls VI* was now poised to be powered by the newer Creation Engine 3. On March 17, 2026, Howard said that Creation Engine 3 allowed the team to make more stable builds that can be consistently tested, a critical part of the game's development. The studio spent several years upgrading to the new engine and is pleased with the technology behind Creation Engine 3. In July 2026, Bethesda Game Studios unveiled Creation Engine 3 and confirmed it would also be used to develop *Fallout 5*.

## Features

- Havok Behavior is a flexible animation tool that allows the developers to blend animations together in a few clicks. This means that animations such as walking and running can be blended together seamlessly to make the animations look much more realistic. This important addition enabled Bethesda to improve character animations in their games.
- An upgraded version of [[Radiant AI]] allows [[Non-player character|non-player character]]s (NPCs) to dynamically react and interact with the world around them. The player can observe an NPC eat breakfast, go to work, go to the pub, and then go to sleep. The improved AI allows NPCs to react to the player's actions and they can become friendly or hostile to the player because of their actions.
- Radiant Story allows for NPCs to dynamically create new quests for the player in unexplored places.
- In previous games, Bethesda licensed SpeedTree for trees and foliage, but when making *Skyrim* with Creation Engine, the Bethesda team made their own foliage rendering system. The new system is capable of rendering larger amounts of foliage at one time and allows for more freedom with animations.

### Creation Kit

The Creation Kit is a modding tool for Creation Engine games. The Creation Kit takes advantage of the Creation Engine's modular nature. It was created by Bethesda Game Studios for the modding community of [[The Elder Scrolls|*The Elder Scrolls* series]]. The tool can be used to create worlds, races, NPCs, weapons, update textures, and fix bugs. Mods created using this tool are hosted on the Steam Workshop, Nexus Mods, Bethesda.net and various other sites.

A *[[Fallout 4]]*–compatible Creation Kit was released in April 2016.

The Creation Kit is a new version of Bethesda's editor developed for Gamebryo, known as The Elder Scrolls Construction Set for *The Elder Scrolls III: Morrowind* and *The Elder Scrolls IV: Oblivion*, and as the Garden of Eden Creation Kit for *Fallout 3* (referencing an in-game item of the same name).

A new Creation Kit with support for *Starfield*'s Creation Engine 2 was released on June 9, 2024.

## Games using Creation Engine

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

- Game developers shed light on why Starfield didnt use Unreal Engine, Rock Paper Shotgun: <https://www.rockpapershotgun.com/game-developers-shed-light-on-why-starfield-didnt-use-unreal-engine-5>
- Impaired Creativity: Bethesda to Still Use Creation Engine for The Elder Scrolls VI, Starfield, TechPowerUp: <https://www.techpowerup.com/249476/impaired-creativity-bethesda-to-still-use-creation-engine-for-the-elder-scrolls-vi-starfield>
- YouTuber details Starfield Creation Engine 2 improvements, PCGamesN: <https://www.pcgamesn.com/starfield/creation-engine-2-youtuber>
- Lead Skyrim designer argues that Bethesdas primeval Creation Engine is perfectly tuned to the studios needs, so an Unreal switcheroo probabl, PC Gamer: <https://www.pcgamer.com/games/the-elder-scrolls/lead-skyrim-designer-argues-that-bethesdas-primeval-creation-engine-is-perfectly-tuned-to-the-studios-needs-so-an-unreal-swaparoo-probably-isnt-in-the-cards/>
- The Graphics Technology of Fallout 4, Bethesda Softworks: <https://bethesda.net/en/article/2Y37xeRPeUW0EgkgaKW8oA/the-graphics-technology-of-fallout-4>
- An inside look at the technology powering Fallout 4, one of the biggest games of the year, Insider: <https://www.businessinsider.com/fallout-4-graphics-technology-2015-11>
- E3 2015: Fallout 4 running on next-gen version of Creation Engine, Develop (UK magazine): <http://www.develop-online.net/news/e3-2015-fallout-4-running-on-next-gen-version-of-creation-engine/0207780>
- Fallout 4: how Creation Engine enhancements make the game shine, VG247: <https://www.vg247.com/fallout-4-pc-ps4-xbox-one-creation-engine>
- Bethesda explains how the Creation Engine made Fallout 4 so pretty, Destructoid: <https://www.destructoid.com/bethesda-explains-how-the-creation-engine-made-fallout-4-so-pretty/>
- The Making of Fallout 76 - Noclip Documentary, YouTube: <https://www.youtube.com/watch?v=gi8PTAJ2Hjs>
- Bethesda Game Studios E3 2018 Showcase, YouTube: <https://www.youtube.com/watch?v=hPlpOIfFbWI>
- Starfield’s game engine will be a leap forward, Bethesda says, Polygon: <https://www.polygon.com/2020/11/3/21547709/starfield-bethesda-todd-howard-release-date-creation-engine-the-elder-scrolls-6-microsoft-xbox/>

---
Text from Wikipedia, "Creation Engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388566957), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
