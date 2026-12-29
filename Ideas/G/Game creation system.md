---
type: idea
words: 630
sources: 14
source: "https://en.wikipedia.org/w/index.php?oldid=1392918439"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-23
made: build.py
aliases:
  - "Game creation system"
---

# Game creation system

A **game creation system** (**GCS**) is a [[Game engine|game engine]] that is targeted towards the consumer, for the purpose of creating a [[User-generated content|user-derived]] video game. It contains a set of specialized design tools to make a video game, and sometimes also a light scripting language.

Unlike developer-oriented game engines, game creation systems allow an easy entry point for novice or hobbyist game designers, with often little to no coding required for simple behaviors. Although initially stigmatized, all-in-one game creation systems have gained some legitimacy with the role of [[Unity (game engine)|Unity]], [[Pixel Game Maker MV]], and [[Engines/GameMaker|GameMaker]] in the growth of the indie game development community. Currently the Independent Games Festival recognizes games produced with similar platforms.

Early game creation systems such as [[Broderbund]]'s *[[The Arcade Machine]]* (1982), *[[Pinball Construction Set]]* (1983), ASCII's *War Game Construction Kit* (1983), *Thunder Force Construction* (1984), *[[Adventure Construction Set]]* (1984), *[[Garry Kitchen's GameMaker]]* (1985), *[[Wargame Construction Set]]* (1986), *Shoot-'Em-Up Construction Kit* (1987), *[[RPG Maker|Mamirin / Dungeon Manjirou]]* (1988), and *[[Arcade Game Construction Kit]]* (1988) appeared in the 1980s on home computers. *[[3D Construction Kit]]* was released on the ZX Spectrum in 1991, and contained a full polygon-based world creation tool. Most of these early design frameworks are specific to one or another genre.

In the 1990s, game creation systems for the IBM PC expanded to the more general and the more specific. Whereas frameworks like RSD [[Game-Maker]] and Klik & Play attempted to accommodate any genre, communities grew around games like *[[ZZT]]* (later *MegaZeux*) that permitted extensive user modification that they essentially became de facto game creation systems. Pie in the Sky Software created a full on [[2.5D]] [[First-person shooter|first-person shooter]] creator out of [[Pie in the Sky (game engine)|an engine]] they previously used internally, which sold in three total versions until 2003; [[3D GameStudio]] and products by [[The Game Creators]] have targeted similar creators.

In the mid-2000s, with the growth of the World Wide Web and social networking, programs like BlitzBasic and Multimedia Fusion supports the rise of interest both in indie games and in canned game design software. Whereas earlier game creation systems tend to be on the side of user friendly interfaces, 21st-century systems often have extensive scripting languages that can account for higher-skilled users. Other general purpose game creation systems include Construct, Clickteam, Buildbox, Game Editor, [[GameSalad]], [[GDevelop]] and Stencyl.

## Features

### Tools

Several game creation systems include some of the following tools:
- Integrated development environment: for managing projects and resources
- Command-line interface: for compiling and debugging games
- Sprite editor: for the editing of animated images commonly referred to as [[Sprite (computer graphics)|sprites]]
- Model editor: for [[3D modeling]] purposes
- Map/Scene editor: generally used for object and tile placement

### Scripting

The rise of game creation systems also saw a need for free form scripting languages with general purpose use. Some packages, such as Conitec's [[3D GameStudio|Gamestudio]], include a more comprehensive scripting language under the surface to allow users more leeway in defining their games' behavior.

## Usage

While most of the mainstream and popular game creation systems may be general-purpose, several exist solely for specific genres.

- **Adventure games:** *[[Adventure Master]]*, World Builder, [[Adventure Game Studio]], [[Twine (software)|Twine]], [[Wintermute Engine]], *SLUDGE*
- **First-person shooters:** [[Pie in the Sky (game engine)|3D Game Creation System]], [[The Game Creators|FPS Creator]], *Silent Walk FPS Creator*, *Raycasting Game Maker*, *Easy FPS Editor*
- **Fighting games**: *[[Fighter Maker]]*, [[Mugen (game engine)|Mugen]], *IKEMEN Go*
- **Role-playing games**: [[RPG Maker]], Official Hamster Republic Role Playing Game Construction Engine, *EasyRPG*, *Solarus*, *Sphere*
- **Dungeon crawlers**: *[[Forgotten Realms - Unlimited Adventures|Forgotten Realms: Unlimited Adventures]]*, *[[The Bard's Tale Construction Set]]*
- **Space combat game**: *[[Wing Commander Academy (video game)|Wing Commander Academy]]*
- **Visual novels**: [[Ren'Py]]
- **Massively multiplayer online games**: [[Roblox]], *[[Core (video game)|Core]]*, [[Rec Room (video game)|*Rec Room*]]
- **Platform games**: *[[LittleBigPlanet]]*, *[[Super Mario Maker]]*, *PlataGO!*, *[[Geometry Dash]]*
- **General-purpose**: [[Dreams (video game)|*Dreams*]], [[Nintendo Labo|*Nintendo Labo Toy-Con 04: VR Kit*]], *[[Game Builder Garage]]*, *[[Fancade]]*

## See also

- [[Game engine]]
- [[Level editor]]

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

- War Game Construction Kit, :ja:Oh!FM: <http://retropc.net/fm-7/museum/softhouse/ascii/000701300.html>
- Thunder Force Construction, :jp:Oh!FM: <http://retropc.net/fm-7/museum/softhouse/tecnosoft/330602301.html>
- Succeeding MegaZeux, fuzzy notepad: <https://eev.ee/blog/2016/10/06/succeeding-megazeux/>
- The Rise of Indie Games: Opportunities for Game Designers, Strate School of Design: <https://strate.in/the-rise-of-indie-games-opportunities-for-game-designers/>
- Ambrosines Game Creation Resources & Classic Game Links, Ambrosines Game Page: <https://www.ambrosine.com/resource.php>
- Cheese talks to himself (about the SLUDGE engine), Cheese Talks: <https://cheesetalks.net/sludge.php>
- Silent Walk FPS Creator, Softpedia: <https://www.softpedia.com/get/Authoring-tools/Authoring-Related/Silent-Walk-FPS-Creator.shtml>
- Raycasting Game Maker v5.31, JSAs GameDev Page: <https://themess.com/game-maker-creator-software/raycasting-game-maker-v5-31/>
- Easy FPS Editor Lite, Softpedia: <https://www.softpedia.com/get/Gaming-Related/EasyFPSEditorLite.shtml>
- IKEMEN Go Rollback Open Alpha Launches Today, DashFight: <https://dashfight.com/news/ikemen-go-rollback-open-alpha-launches-today-2332>
- EasyRPG - An RPG Maker 2000 and 2003 engine, ODROID Magazine: <https://books.google.com/books?id=e-mqDAAAQBAJ&pg=PA18>
- Zeldas most dedicated fan game developers built an engine anyone can use, PC Gamer: <https://www.pcgamer.com/zeldas-most-dedicated-fan-game-developers-built-an-engine-anyone-can-use/>

---
Text from Wikipedia, "Game creation system", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392918439), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
