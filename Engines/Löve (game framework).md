---
type: engine
words: 519
sources: 42
source: "https://en.wikipedia.org/w/index.php?oldid=1388590685"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Löve (game framework)"
---

# Löve (game framework)

**Löve** (stylized in all caps) is a free, open-source, cross-platform framework released under the zlib license for developing video games. The framework is written in C++ and uses Lua as its scripting language, is still maintained by its original developers, and supports Microsoft Windows, macOS, Linux, Android, and iOS.

The framework's API accesses the host machine's video and sound functions through the libraries SDL and OpenGL, or since version 0.10 also OpenGL ES 2 and 3. Fonts render via the FreeType engine. A port called piLöve targets the Raspberry Pi.

The framework is frequently used in video game development competitions such as Ludum Dare. In July 2018, it was the 10th most popular game development software used by independent game developers on the site Itch.io, holding a 1.97% share.

The 2024 roguelike deck-building game *Balatro*, built with LÖVE, became a commercial hit without a mainstream engine such as [[Unity (game engine)|Unity]], [[Unreal Engine]], or [[Godot (game engine)|Godot]].

## Features

Features include:
- OpenGL pixel shaders GLSL.
- Touchscreen for mobile devices.
- Joysticks by providing interface for connected joysticks.
- UTF-8.
- Image formats: PNG, JPEG, GIF, TGA and BMP.
- Audio formats: WAV, OGG, and MP3.
- Video formats: OGV.
- The [[Physics engine|physics engine]] Box2D, which can be disabled to lighten the library.
- LuaSocket library for network communications TCP/UDP.
- Lua-enet library, implementing the reliable Enet protocol over UDP.

## Notable games

Games made with LÖVE include:

- *[[Kingdom Rush]]* (2011)
- *[[Mari0]]* (2012)
- *Oh My Giraffe* (2014)
- *Blue Revolver* (2016)
- *[[Move or Die]]* (2016)
- *Warlock's Tower* (2017)
- *Aeon of Sands - The Trail* (2018)
- *BYTEPATH* (2018)
- *Metanet Hunter G4* (2020)
- *Intravenous* series (2021-2024)
- *Gravity Circuit* (2023)
- *[[Moonring]]* (2023)
- *Balatro* (2024)
- *[[Arco (video game)|Arco]]* (2024)

## Libraries and implementations

There are various libraries and forks of LÖVE that add OOP with inheritance and overloading, interpolations, cameras, gamestates, and more. Notable examples include:

- The Simple Tiled Implementation library lets users load levels as tiles, edit them using Tiled and display them in games, working with Box2D for collision management.
- The anim8 library loads animations, such as for characters, from an image grid into a PNG or JPEG bitmap file.
- LIKO-12 is a free platform inspired by the PICO-8 *fantasy console* and uses LÖVE. It lets users develop applications in a limited resolution, save and load them in a modified PNG format, and export them to HTML5 or to systems supported by LÖVE.
- Lutro is a Lua game framework for libretro, a partial port of the LÖVE API. ChaiLove offers a similar implementation in ChaiScript, an embedded, cross-platform scripting language for C++ (C++14).
- love.js is a port that lets LÖVE games run on the web via HTML5, WebGL, and Emscripten.
- g3d is a 3D engine for LÖVE, providing 3D model rendering, .obj file loading, first person movement and camera controls, perspective and orthographic projections, and 3D collisions.

## Educational use

LÖVE is used in Harvard University's *CS50's Introduction to 2D Game Development* course and is the subject of Packt Publishing's 2013 book *LÖVE for Lua Game Programming*.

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

- LÖVE version history: <https://love2d.org/wiki/Version_History>
- LÖVE 11.5: <https://love2d.org/wiki/11.5>
- 0.10.0, love2d.org: <https://love2d.org/wiki/0.10.0>
- The power of Löve !, Korben.info: <http://korben.info/love-framework.html>
- PiLove - LÖVE on RaspberryPI, mitako.eu: <http://pilove.mitako.eu/>
- Posts Taggedlove2d, Ludum Dare: <http://ludumdare.com/compo/tag/love2d/>
- The most popular engines for indie games, Boingboing: <https://boingboing.net/2018/07/17/the-most-popular-engines-for-i.html>
- Balatro Made with Love... Love2D That is, GameFromScratch.com: <https://gamefromscratch.com/balatro-made-with-love-love2d-that-is/>
- Release of Löve 0.4.0, a free 2D game engine, LinuxFr: <https://linuxfr.org/news/sortie-de-love-040-moteur-libre-de-jeu-en-2d>
- New version of free LÖVE 2D game framework adds mobile support, Gamasutra: <http://www.gamasutra.com/view/news/262568/New_version_of_free_LVE_2D_game_framework_adds_mobile_support.php>
- love.touch, love2d.org: <https://love2d.org/wiki/love.touch>
- love.joystick, love2d.org: <https://love2d.org/wiki/love.joystick>

---
Text from Wikipedia, "Löve (game framework)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388590685), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
