---
type: engine
words: 234
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1388548912"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Bullet (software)"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/49/Bullet_Wall.png/500px-Bullet_Wall.png"
---

# Bullet (software)

![Bullet (software)|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/49/Bullet_Wall.png/500px-Bullet_Wall.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bullet_Wall.png)*

**Bullet** is a [[Physics engine|physics engine]] which simulates [[Collision detection|collision detection]] as well as soft and rigid body dynamics. It has been used in video games and for visual effects in movies. Erwin Coumans, its main author, won an Academy Scientific and Technical Award (Technical Achievement Award) for his work on Bullet. He worked for Sony Computer Entertainment US R&D from 2003 until 2010, for AMD until 2014, for Google until 2022 and he now works for Nvidia.

The Bullet physics library is free and open-source software subject to the terms of the zlib License. The source code is hosted on GitHub; before 2014 it was hosted on Google Code.

## Features

- Rigid body and soft body simulation with discrete and continuous collision detection
- Collision shapes include: sphere, box, cylinder, cone, convex hull using GJK, non-convex and triangle mesh
- [[Soft-body dynamics|Soft body]] support: cloth, rope and deformable objects
- A rich set of rigid body and soft body constraints with constraint limits and motors
- Plugins for Maya, Softimage, integrated into Houdini, Cinema 4D, LightWave 3D, Blender, [[Godot (game engine)|Godot]], and Poser
- Import of COLLADA 1.4 physics content
- Optional optimizations for PlayStation 3 Cell SPU, CUDA and OpenCL

The Bullet website also hosts a Physics Forum for general discussion around physics simulation for games and animation.

At AMD Developer Summit (APU) in November 2013 Erwin Coumans presented the Bullet 3 OpenCL Rigid Body Simulation.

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

- GitHub: Bullet Physics, GitHub: <https://github.com/bulletphysics/bullet3>
- Google Code: Bullet Physics: <https://code.google.com/p/bullet/>
- GitHub: bulletphysics/bullet3 releases, GitHub: <https://github.com/bulletphysics/bullet3/releases>
- GPU physics: OpenCL separate branch: <http://www.bulletphysics.com/Bullet/phpBB3/viewtopic.php?f=18&t=4067>
- Real-Time Physics Simulation Forum, pybullet.org: <https://pybullet.org/Bullet/phpBB3/index.php>
- Bullet 3 OpenCL Rigid Body Simulation: <http://www.slideshare.net/DevCentralAMD/gs4150-erwincoumans>
- bullet3 on GitHub, GitHub: <https://github.com/erwincoumans/bullet3>

---
Text from Wikipedia, "Bullet (software)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388548912), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
