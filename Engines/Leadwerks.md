---
type: engine
words: 503
sources: 15
source: "https://en.wikipedia.org/w/index.php?oldid=1388583683"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Leadwerks"
---

# Leadwerks

**Leadwerks** is a cross-platform game engine developed by Leadwerks Software that focuses on ease of use and learning. The software supports Windows and Linux, with OS X support in development. Leadwerks is currently on its fourth major version and is sold through the [[Steam (service)|Steam]] digital distribution platform.

## Overview

Leadwerks is written in the C++ programming language and makes use of the OpenGL 4.0 graphics API. Newton Dynamics is used for physics. Scripting is provided by the Lua programming language, with LuaJIT employed for just-in-time compilation of scripts to machine code. An AI navigation system is included, based on the Recast library. OpenAL is used for audio.

Leadwerks Game Engine is marketed as an easy to learn game development system, with three layers of development intended to ease the learning curve. The flowgraph system and visual editor allow simple games to be created without programming. Lua script allows more advanced game mechanics and custom behavior, while C++ can be used for low-level programming and importing external libraries.

## Licenses

The standard version of Leadwerks Game supports Lua programming. The C++ SDK DLC adds support for C++ programming, with project templates for Visual Studio and the Code::Blocks IDE for Linux. Several model pack DLCs are also available, as well as a store for user-created 3D models, textures, scripts, and sounds, built on the Steam Workshop system. The end user license agreement allows any licensee to publish royalty-free commercial games. A splash screen is not required to be shown.

## History

Leadwerks Game Engine began as a free companion to the BSP map editor 3D World Studio. Version 1.0 of Leadwerks Game Engine was released in 2007. The engine utilized OpenGL 2.1 and used a combination of texture-based lightmaps and per-vertex lighting.

Version 2 was released in May 2008 and utilized [[Shadow mapping|shadow maps]] in a forward renderer. In version 2.1 the renderer was switched to a [[Deferred shading|deferred renderer]], making Leadwerks the second commercial game engine in the world to utilize this now-common technique (the first being the X-Ray Engine that powers the [[S.T.A.L.K.E.R. - Shadow of Chernobyl|S.T.A.L.K.E.R.]] series of games by [[GSC Game World]]).

Version 3 was released in April 2013 at the Game Developer's Conference. This was the first multiplatform version, with support for Windows, Mac, iOS, and Android provided on day one. Support for mobile graphics hindered the capabilities of the renderer on PC, and the changes were poorly received by the existing user base. In June of the same year, the company launched a Kickstarter campaign for Linux support, raising $42,000 in six weeks.

In January 2014, version 3.1 was launched on Steam with support for Windows and Linux, a new deferred renderer, and mobile support removed. During the 2014 Steam Winter Sale, Leadwerks Game Engine won the Community Choice Award and was featured on the front page of Steam.

Version 4 was released in December 2015 with a new vegetation system for displaying large amounts of foliage with minimal memory usage. Around this time, it was announced that the software had attracted over 10,000 users.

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

- The Game Creators Newsletter - Issue 38: <http://www.thegamecreators.com/pages/newsletters/newsletter_issue_38.html>
- Leadwerks Game Engine 5.0.2 Released, Leadwerks: <https://www.leadwerks.com/community/blogs/entry/2893-leadwerks-game-engine-502-released/>
- Introducing Leadwerks IDE - Live Developer Chat, Leadwerks Software: <https://www.youtube.com/watch?v=z4yYtAieQ6E>
- Gamers Turn Into Developers As Leadwerks Game Engine Arrives on Steam, Hardcore Gamer: <https://hardcoregamer.com/features/articles/gamers-turn-into-developers-as-leadwerks-game-engine-arrives-on-steam/68774/>
- Leadwerks Game Engine, IndieDB: <https://www.indiedb.com/engines/leadwerks-engine>
- Migrating to Leadwerks Game Engine 5, Steam Community: <https://steamcommunity.com/app/444570/allnews/>
- Engine Overview, Leadwerks: <https://www.leadwerks.com/engine>
- Leadwerks Game Engine 5 Released, Leadwerks Community: <https://www.leadwerks.com/community/blogs/entry/2891-leadwerks-game-engine-5-released/>
- Leadwerks Game Engine on Steam, store.steampowered.com: <https://store.steampowered.com/app/251810/Leadwerks_Game_Engine/>
- The Game Creators Newsletter - Issue 64: <https://www.thegamecreators.com/pages/newsletters/newsletter_issue_64.html>
- Deferred Rendering in Leadwerks Engine, Leadwerks: <http://www.leadwerks.com/files/Deferred_Rendering_in_Leadwerks_Engine.pdf>
- Native coding dev platform Leadwerks 3 goes live, MCV: <http://www.develop-online.net/news/native-coding-dev-platform-leadwerks-3-goes-live/0114602>

---
Text from Wikipedia, "Leadwerks", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388583683), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
