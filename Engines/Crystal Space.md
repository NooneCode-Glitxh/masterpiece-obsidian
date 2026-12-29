---
type: engine
words: 281
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1388533033"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Crystal Space"
---

# Crystal Space

**Crystal Space** is an unmaintained framework for developing 3D applications written in C++ by Jorrit Tyberghein and others. The first public release was on August 26, 1997. It is typically used as a [[Game engine|game engine]] but the framework is more general and can be used for any kind of 3D visualization. It is very portable and runs on Microsoft Windows, Linux, UNIX, and Mac OS X. It is also free and open-source software, licensed under the GNU LGPL-2.0-or-later, and was SourceForge.net's Project of the Month for February 2003. In 2019, one of the project's main developers described it as "effectively dead and has been for a good number of years".

## Engine design

Crystal Space is programmed in object oriented C++. It is very modularly built with a number of more or less independent plugins. The client programs use the plugins, such as the OpenGL 3D renderer, by registering them via Crystal Space's Shared Class Facility (SCF).

## Features

Crystal Space has modules for 2D and 3D graphics, sound, collision detection and physics through ODE and [[Bullet (software)|Bullet]].
- Graphics:

 - OpenGL rendering

 - Supports hardware acceleration from all major card vendors

 - Allows use of [[Shader|shader]]s

 - Library of common shaders like normal mapping, parallax mapping and hardware skinning

 - Supports [[Software rendering|software rendering]] with limited features
- Mesh objects:

 - Plugin-based mesh system

 - Triangle-based meshes with frame and bone animation support
- Collision detection and dynamics:

 - ODE and [[Bullet (software)|Bullet]] dynamics

 - Simplified collision detection when full dynamic simulation is not needed

## Reception and usage

The engine was, for instance, used for the Open[[Outcast (video game)|Outcast]] and *[[PlaneShift (video game)|PlaneShift]]* projects. It was the Project of the Month on SourceForge in February 2003.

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

- History, gothapedia.com: <http://gothapedia.com/manual/root/home/user/development/cs-SVN/trunk-old/docs/history.old>
- Project of the Month, February 2003, SourceForge.net: <https://sourceforge.net/potm/potm-2003-02.php>
- Crystal Space 3D SDK / Discussion, SourceForge: <https://sourceforge.net/p/crystal/discussion/2007/thread/c699124e08/#c552>
- SourceForge highlights Crystal Space 3D game engine, Macworld: <https://www.macworld.com/article/157821/crystal.html>

---
Text from Wikipedia, "Crystal Space", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388533033), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
