---
type: engine
words: 677
sources: 54
source: "https://en.wikipedia.org/w/index.php?oldid=1388537949"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Quake engine"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/62/Nexuiz_%28screenshot_04%29.jpg/500px-Nexuiz_%28screenshot_04%29.jpg"
---

# Quake engine

![Quake engine|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/62/Nexuiz_%28screenshot_04%29.jpg/500px-Nexuiz_%28screenshot_04%29.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nexuiz_%28screenshot_04%29.jpg)*

The ***Quake* engine** is the [[Game engine|game engine]] developed by [[Id Software|id Software]] to power their 1996 video game *[[Quake (video game)|Quake]]*. It featured true 3D real-time rendering. Since 1999, it has been licensed under the terms of GNU General Public License v2.0 or later.

After release, the *Quake* engine was immediately forked. Much of the engine remained in *[[Quake II]]* and *[[Quake III Arena]]*. The *Quake* engine, like the [[Doom engine|*Doom* engine]], uses binary space partitioning (BSP) to optimize the world rendering. The *Quake* engine also uses [[Gouraud shading]] for moving objects, and a static [[Lightmap|lightmap]] for non-moving objects.

## History

The *Quake* engine was developed from 1995 for the video game *Quake*, released on June 22, 1996. John Carmack did most of the programming of the engine, with help from Michael Abrash in algorithms and assembly optimization.

John Romero initially conceived of *Quake* as an [[Action game|action game]] taking place in a fully 3D polygon world, inspired by [[Sega AM2]]'s 3D [[Fighting game|fighting game]] *[[Virtua Fighter]]*. *Quake* was also intended to feature *Virtua Fighter*-influenced third-person [[Beat 'em up|melee combat]]. However, id Software considered it to be risky, and it would have taken longer to develop the engine. Because the project was taking too long, the third-person melee was eventually dropped.

## Derivative engines

On December 21, 1999, John Carmack of id Software released the *Quake* engine source code on the Internet under the terms of GPL-2.0-or-later, allowing programmers to edit the engine and add new features. Programmers were soon releasing new versions of the engine on the net. Some of the best-known engines are:
- **[[GoldSrc]]** – The first engine to be created by [[Valve Corporation|Valve]]. It was used in the *Half-Life* series, and gave rise to the Source and [[Source 2|Source 2 engines]]. The Xash3D projects, as well as the FreeHL and FreeCS ports, use *Quake* source code in part to recreate this engine, even with a wrapper for running the game.
- **DarkPlaces** – A significantly modified engine used in several standalone games and *Quake* mods. Although the last stable release was on May 13, 2014, it has received numerous updates through its SVN repository since then. Its home page was hosted on Icculus.org until 2021, when the engine switched to a Git repository hosted on GitHub. The developers of *[[Games/X/Xonotic|Xonotic]]* provide mirrors of DarkPlaces source code on various social coding platforms since the game is built on and distributed with the development version of the engine.
- **QuakeForge** - One of the earlier major community ports.
- **NPRQuake** - Fork of *Quake* featuring non-photorealistic rendering giving it a pencil drawn look.
- **Tenebrae** - Custom *Quake* engine with real time lighting and bumpmapping among other features.
- **TyrQuake** - A conservative focused source port.
- **Fisheye Quake** - Custom *Quake* engine with fisheye distortion by the author of PanQuake.

 - **Blinky** - Fork of the fisheye view along with the TyrQuake software renderer.
- **WinQuake**

 - **Engoo** (Derivative of WinQuake) - Graphically enhanced software renderer based port.
- **Fruitz of Dojo** - Source port aimed at Mac OS X.
- **NehQuake** - Custom engine for the *Nehara* mod.
- **GLQuake**

 - **FitzQuake** (Derivative of GLQuake) - Seminal port whose SDL version was later forked into numerous others.

 - **MarkV** (Derivative of FitzQuake, successor to DirectQ) - Came in both GLQuake and WinQuake derived versions.

 - **Quakespasm** (Derivative of FitzQuake) – Commonly used source port.

 - **Quakespasm-Spiked** (Derivative of Quakespasm) - Limit-removing fork.

 - **vkQuake** – (Derivative of Quakespasm) – Uses Vulkan API for rendering programmed by id Software employee Axel Gneiting, released under the GPLv2.

 - **Ironwail** - (Derivative of Quakespasm) – An engine aiming at maximum performance.
- **FTEQW** (Derivative of [[QuakeWorld]]) - A modern client for online multiplayer.
- **FuhQuake**

 - **ezQuake** (Derivative of FuhQuake) - Multiplayer focused port often paired with the nQuake launcher.

 - **JoeQuake** (Derivative of FuhQuake) - A port popular with speedrunners.

## Games using the *Quake* engine

### Games using a proprietary license

## See also

- List of game engines
- First person shooter engine
- id Tech
- [[Quake II engine]]
- Quake modding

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

- Does John Romero Still Enjoy Shooting People?, Next Generation (magazine): <https://archive.org/stream/NextGeneration30Jun1997/Next_Generation_30_Jun_1997#page/n9/mode/2up>
- FreeCS: Aiming For An Open-Source Counter-Strike Implementation, Phoronix: <https://www.phoronix.com/news/FreeCS-Open-Counter-Strike>
- Half-Life: Absolute Zero mimics Half-Lifes original vibe, run on Linux with Xash3D FWGS, GamingOnLinux: <https://www.gamingonlinux.com/2020/08/half-life-absolute-zero-mimics-half-lifes-original-vibe-run-it-on-linux-with-xash3d-fwg/>
- Play the original Half-Life in the browser, Boing Boing: <https://boingboing.net/2022/03/09/play-the-original-half-life-in-the-browser.html>
- DarkPlaces – Quake modification, LinuxLinks: <https://www.linuxlinks.com/darkplaces/>
- DarkPlaces Homepage, icculus.org: <https://icculus.org/twilight/darkplaces/>
- Darkplaces subversion repository, svn.icculus.org: <http://svn.icculus.org/twilight/trunk/>
- darkplacesengine/darkplaces, DarkPlaces Engine: <https://github.com/darkplacesengine/darkplaces>
- DarkPlaces Quake Engine on Xonotic GitLab: <https://gitlab.com/xonotic/darkplaces>
- DarkPlaces Quake Engine on Xonotic GitHub, GitHub: <https://github.com/xonotic/darkplaces>
- Game Engines, Linux Quake HOWTO: <https://tldp.org/HOWTO/Quake-HOWTO-3.html#ss3.1>
- Quake on me: classic shooter rendered with pencil sketch filter, Boing Boing: <https://boingboing.net/2018/07/30/quake-but-every-frame-rendered.html>

---
Text from Wikipedia, "Quake engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388537949), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
