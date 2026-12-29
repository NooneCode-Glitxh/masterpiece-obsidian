---
type: engine
words: 572
sources: 48
source: "https://en.wikipedia.org/w/index.php?oldid=1388541294"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Quake II engine"
---

# Quake II engine

**id Tech 2**, originally known as the ***Quake II* engine**, is a [[Game engine|game engine]] developed by [[Id Software|id Software]] for use in their 1997 [[First-person shooter|first-person shooter]] *[[Quake II]]*. Like its predecessor, the [[Quake engine|*Quake* engine]], the *Quake II* engine was also licensed to other developers, appearing in several other games of the era, before being made freely available under the terms of the GNU General Public License on December 22, 2001.

## Engine features

One of the engine's most notable features was out-of-the-box support for hardware-accelerated graphics, specifically OpenGL, along with the traditional software renderer. Another feature was the subdivision of some of the components into shared libraries. This allowed both software and OpenGL renderers, which were selected by loading and unloading separate libraries. Libraries were also used for the game logic, with consequences including:
- Since they were compiled for specific platforms, instead of an interpreter, they could run faster than *Quake*'s solution, which was to run the game logic (QuakeC) in a limited interpreter.
- id could release the source code to allow modifications while keeping the remainder of the engine proprietary.

As with previous id Software engines, level geometry used binary space partitioning, and would be authored using constructive solid geometry like in the *Quake* engine. The level environments were lit using [[Lightmap|lightmap]]s, a method in which light data for each surface is precalculated (this time, via a [[Radiosity (computer graphics)|radiosity]] method) and stored as an image, which is then overlaid onto the level geometry and used to determine the light intensity each 3D model should receive, but not its direction.

## Games using the *Quake II* engine

### Games using a proprietary license

## Ports

- **Jake2** – a Java port of the *Quake II* engine's GPL release. It has since been used by Sun as an example of Java Web Start capabilities for games distribution over the Internet. In 2006, it was used to experiment playing 3D games with eye tracking. The performance of Jake2 is on par with the original C version.
- **Quake2Forge** – one of the earliest community produced source ports.
- **Quake2xp** – a port of *Quake II* to modern operating systems.
- **KMQuake2** – an upgraded engine for *Quake II*.
- **Quake2maX** – OpenGL focused source port.
- **Quake 2 Evolved** – early graphically enhanced game engine.
- **Quetoo** (formerly **Quake2World**) – multiplayer focused port derived from Quake2Forge.
- **Berserker@Quake2** – graphically enhanced *Quake II* port.
- **Yamagi Quake II** – a port of *Quake II* to modern systems which aims to preserve the original gameplay.
- **vkQuake2** – the original *Quake II* engine with additional Vulkan renderer created by Krzysztof Kondrak, a programmer from Poland. It was originally released in December 2018 under the GPLv2.
- **CRX Engine** – custom version for *CodeRED: Alien Arena*.
- **Qfusion** – a modification of the GPL version of the engine. The engine was used in the 2012 game *[[Warsow (video game)|Warsow]]*.
- **Q2Pro** – a mutliplayer oriented port, which was also used as the basis for Quake II [[Ray tracing (graphics)|RTX]].
- **R1Q2** – another multiplayer focused port.
- **DirectQII** – DirectX oriented source port.
- **Fruitz of Dojo** – a source port aimed at Mac OS X.
- **Q2DOS** – a backport of the game to MS-DOS.

## See also

- List of game engines
- [[Quake engine|*Quake* engine]]
- [[Id Tech 3]]
- [[Id Tech 4]]
- [[Id Tech 5]]
- [[Id Tech 6]]
- First-person shooter engine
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

- id Software looking to shorten dev cycles, stop building new engines for every game, Joystiq: <https://www.engadget.com/2011-08-09-id-software-looking-to-shorten-dev-cycles-stop-building-new-eng.html>
- Technology Licensing: id Tech 2: <http://www.idsoftware.com/business/idtech2/>
- Quake 2 Source Code Released Under the GPL, Slashdot: <https://games.slashdot.org/story/01/12/22/053211/quake-2-source-code-released-under-the-gpl>
- Quake 2 Sources Released, Computerworld: <https://www.computerworld.com/article/1390050/quake-2-sources-released.html>
- Quake 2 Source Code Review 2/4, fabiensanglard.net: <https://fabiensanglard.net/quake2/quake2Polymorphism.php>
- The making of Quake 2, pcgamer.com: <https://www.pcgamer.com/the-making-of-quake-2/>
- Quake 2 Source Code Review 3/4, fabiensanglard.net: <https://fabiensanglard.net/quake2/quake2_software_renderer.php>
- Building a Retro Linux Gaming Computer Part 35: The New Stories, GamingOnLinux: <https://www.gamingonlinux.com/2023/11/building-a-retro-linux-gaming-computer-part-35-the-new-stories/>
- D-Day: Normandy: Un Juego FPS para Linux basados en Quake2, Ubunlog: <https://ubunlog.com/d-day-normandy-fps-linux/>
- D-Day: Normandy: Un Juego FPS para Linux basados en Quake2, Laboratorio Linux: <https://laboratoriolinux.es/index.php/-noticias-mundo-linux-/juegos/35066-d-day-normandy-un-juego-fps-para-linux-basados-en-quake2.html>
- Открытые бета-тесты декабря, Gameland: <https://archive.org/details/Game_Land_2008-01-250/page/n143/mode/2up>
- Warsow: <https://archive.org/details/Level_127_Apr-2008/page/n5/mode/2up>

---
Text from Wikipedia, "Quake II engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388541294), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
