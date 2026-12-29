---
type: engine
words: 807
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1388543943"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Dark Engine"
---

# Dark Engine

The **Dark Engine** is a [[Game engine|game engine]] for Microsoft Windows developed by [[Looking Glass Studios]]. It was used in *[[Thief - The Dark Project|Thief: The Dark Project]]* (1998), *[[System Shock 2]]* (1999), and *[[Thief II]]* (2000).

## Features

The Dark Engine's renderer, originally created by Sean Barrett in 1995, supports graphics similar to that of the original *[[Quake (video game)|Quake]]*, with *[[Unreal (1998 video game)|Unreal]]*-like [[Skybox (video games)|skybox]] effects and colored lighting introduced in *Thief II*. Due to the limited hardware of the time, the Dark Engine was not designed with scalability in mind, and can therefore only display 1024 terrain polygons onscreen at once, as well as various other limits on objects and lights. In terms of textures, the game supports palletized PCX and TGA textures, in powers of two up to 256x256. Textures are grouped in "families" which share the same palette. There is a maximum of 216 textures and independent palettes, excluding 8 animated water textures.

The engine does not natively support advanced game scripting, with AI and object behavior being controlled by "Object Script Module" (.OSM) files, which are DLLs that are loaded at runtime. As such, new modules can be written and plugged into the level editor, DromEd, but are limited due to the scope of the functions made available by the core engine. In order to overcome this, editors must resort to complicated Rube Goldberg machine-like effects using a combination of its other systems.

For its time, the Dark Engine offered advanced AI and sound features, as well as a powerful object-oriented object system.

The designer has full control of sound propagation within the level, and the "artificial intelligence" of the [[Non-player character|non-player character]]s (NPCs) allows for three levels of awareness: vague acknowledgement caused by mild visual or auditive disturbances, which only prompts a startled bit of dialogue; definite acknowledgement caused by significant visual or auditive disturbances, which causes the NPC to enter "search mode", and definite acquisition (triggered by visual on the fully lit player, or face-first contact with a player regardless of the light level), prompting a direct attack.

## Source code

In 2009, a complete copy of the Dark Engine source code was discovered in the possession of an ex-Looking Glass Studios employee who was at the time continuing his work for [[Eidos Interactive]]. The code was a complete set of the engine's resources, and included the libraries needed to compile the code. Fans of the *Thief* and *System Shock* series subsequently petitioned the publisher to consider releasing the code.

In late April 2010, a user on the *Dreamcast Talk* forum disassembled the contents of a Dreamcast development kit he had purchased. The contents of the kit included, among other things, items pertaining to ports of *Thief II* and *System Shock 2* to that system. By December 2010, it had been discovered by the user and subsequently the greater Looking Glass Studios fan community that a compact disc included with the kit - the contents of which had been uploaded to the Internet - included a second copy of the Dark Engine source, minus the libraries needed to compile the code.

In September 2012, a significant [[Unofficial patch|unofficial update]] to the Dark Engine was published anonymously in a French forum, most probably based on the leaked Dreamcast source code. This [[Unofficial patch|unofficial patch]] extended the limits of the engine, introduced support for recent graphics and sound hardware, as well as better support for newer versions of Windows.

## DromEd

DromEd is the [[Level editor|level editor]] for the Dark Engine. It was originally used in the design of *Thief: The Dark Project*, but after a petition from the fan community it was released to the public, as were later versions.

There are four different versions of DromEd: for *Thief: The Dark Project*, for *Thief Gold*, for *Thief II*, and lastly for *System Shock 2*, commonly called "ShockEd." DromEd for *Thief: The Dark Project* and *Thief Gold* use the same version of the Dark Engine and therefore can open levels created for each game, although *Thief Gold* levels may refer to in-game objects that are not found in *Thief*. *Thief II* uses a revised version of the Dark Engine, and therefore it is difficult to open levels created for *Thief* with DromEd for *Thief II*. ShockEd is not compatible with any Dark Engine games aside from *System Shock 2*. However, basic level geometry can be moved between editors using a geometry export feature called "multibrush". *System Shock 2* levels can be loaded by DromEd 2 with some work.

The name of the level editor, DromEd, is a reference to the original project it was designed for — a game based on the Arthurian legend of Camelot — the Camel becoming Dromedary and thence Dromed. DromEd has been used by fans to create hundreds of fan missions for *Thief* and *Thief II*, and several missions for *System Shock 2*.

## See also

- *System Shock Infinite*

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

- Dark Engine Source Code Found In A Bag, Rock Paper Shotgun: <http://www.rockpapershotgun.com/2010/12/14/shipping-receiving-dark-engine-source/>
- Game engine used for Thief/System Shock 2 found with Dreamcast dev kitGames, Rock Paper Shotgun: <http://www.geek.com/games/game-engine-used-for-thiefsystem-shock-2-found-with-dreamcast-dev-kit-1300148/>
- System Shock 2 - System Shock 2 und Dark Project 2: Neue Fan-Patches machen die Looking Glass-Klassiker fit für moderne Hardware, PC Games: <http://www.pcgames.de/System-Shock-2-Spiel-36362/News/Dark-Project-2-und-System-Shock-2-Neue-Fan-Patches-veroeffentlicht-1026836/>
- Thief 2 V1.19 & System Shock 2 V2.4, www.ttlg.com: <http://www.ttlg.com/forums/showthread.php?t=140085>
- Thief 2 Is Now On Good Old Games, Rock Paper Shotgun: <http://www.rockpapershotgun.com/2012/02/07/thief-2-is-now-on-good-old-games/>
- Tafferpatcher: unofficial complete patch for Thief 2, www.ttlg.com: <http://www.ttlg.com/forums/showthread.php?t=131106>
- Thief: The Dark Project - Postmortem, Gamasutra.com: <http://www.gamasutra.com/features/19990709/thief_01.htm>

---
Text from Wikipedia, "Dark Engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388543943), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
