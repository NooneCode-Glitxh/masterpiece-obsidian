---
type: engine
words: 694
sources: 45
source: "https://en.wikipedia.org/w/index.php?oldid=1388987763"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-01
made: build.py
aliases:
  - "JMonkeyEngine"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e8/Jmonkey-logo-head-tilted.png/500px-Jmonkey-logo-head-tilted.png"
---

# JMonkeyEngine

![JMonkeyEngine|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e8/Jmonkey-logo-head-tilted.png/500px-Jmonkey-logo-head-tilted.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Jmonkey-logo-head-tilted.png)*

**jMonkeyEngine** (abbreviated **JME** or **jME**) is an open-source and cross-platform [[Game engine|game engine]] for developing 3D games written in Java. It can be used to write games for Windows, Linux, macOS, Raspberry Pi, Android, and iOS (currently in alpha testing). It uses Lightweight Java Game Library as its default renderer, and also supports another renderer based on Java OpenGL.

jMonkeyEngine is community-centric and open-source. It is released under the New BSD license. It is used by several commercial game studios and educational institutions. The default jMonkeyEngine 3 comes integrated with a software development kit (SDK).

## jMonkeyEngine 3 SDK

By itself, jMonkeyEngine is a collection of computing libraries, making it a low-level [[Game development tool|game development tool]]. Coupled with an integrated development environment like the official jMonkeyEngine 3 SDK, it becomes a higher-level game development environment with multiple graphical components.

The SDK is based on the NetBeans Platform, enabling graphical editors and plugin capabilities. Alongside the default NetBeans update centers, the SDK has its own plugin repository and a selection between stable point releases or nightly updates.

Since March 5, 2016, the SDK is no longer officially supported by the core team. It is still being actively maintained by the community. The term "jMonkeyPlatform" is also used interchangeably with "jMonkeyEngine 3 SDK."

## History

jMonkeyEngine helps to improve the lack of full featured graphics engines written in Java. The project has evolved over time.

### jMonkeyEngine 0.1 – 2.0

Version 0.1 to 2.0 of jMonkeyEngine marks the time from when the project was first established in 2003, until the last 2.0 version was released in 2008. When the original core developers gradually discontinued work on the project throughout the end of 2007 and the beginning of 2008, Version 2.0 had not yet been made officially stable. The code-base became adopted for commercial use and was most popular with the engine's community at the time.

### jMonkeyEngine 3.0

Since the departure of jME's core developers in late 2008, the codebase remained practically stagnant for several months. The community continued to commit patches, but the project was not moving in any clear direction. Development on Version 3.0 started as an experiment.

The first preview release of jME3 in early 2009 drew positive attention from many members in the community, and the majority agreed that this new branch would be the official successor to jME 2.0. From there on, all the formalities were sorted out between the previous core developers and the new.

## Projects powered by jMonkeyEngine

- *[[Nord (video game)|Nord]]*, a browser-based [[Massively multiplayer online game|massively multiplayer online game]] (MMO) on Facebook, created by [[Skygoblin]]
- *[[Grappling Hook (video game)|Grappling Hook]]*, a [[First-person (video games)|first-person]] [[Action game|action]] and [[Puzzle video game|puzzle game]], created by an independent developer
- *Drohtin*, a real-time strategy game (RTS)
- *Chaos*, a 3D fantasy [[Cooperative video game|cooperative]] [[Role-playing video game|role-playing game]] (RPG) by 4Realms
- *Skullstone*, a 3D retro-styled [[Single-player video game|single player]] [[Dungeon crawl|dungeon crawl]]er game, created by Black Torch Games
- *Spoxel*, a 2D [[Action-adventure game|action-adventure]] [[Sandbox game|sandbox video game]], created by Epaga Games
- *Lightspeed Frontier*, a space sandbox game with RPG, building, and exploration elements, created by Crowdwork Studios
- *Subspace Infinity*, a 2D [[Shoot 'em up|top-down]] space fighter MMO
- *3079* and *3089*, [[Procedural generation|randomly generated]] and [[Open world|open-world]] RPGs by Phr00t's Software
- *[[New Star Soccer]]*, a mobile [[Sports video game|football video game]], created by [[New Star Games]].

## Reception

- JavaOne 2008 Presentation
- Finalist in PacktPub Open Source Graphics Software Award 2010

## Ardor3D fork

Ardor3D began life on September 23, 2008, as a fork from jMonkeyEngine by Joshua Slack and Rikard Herlitz due to what they perceived as irreconcilable issues with naming, provenance, licensing, and community structure in that engine, as well as a desire to back a powerful open-source Java engine with organized corporate support.

The first public release came January 2, 2009, with new releases following every few months thereafter. In 2011, Ardor3D was used in the Mars Curiosity mission both by NASA Ames and NASA JPL for visualizing terrain and rover movement.

On March 11, 2014, Joshua Slack announced that the project would be abandoned, although the software itself would remain under zlib license and continue to be freely available. However, a subset of Ardor3D called "JogAmp's Ardor3D Continuation" was still actively maintained by Julien Gouesse as of 2014.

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

- v3.9.0-stable, github.com: <https://github.com/jMonkeyEngine/jmonkeyengine/releases/tag/v3.9.0-stable>
- JMONKEYENGINE, jMonkeyEngine: <https://jmonkeyengine.org/>
- Nord, a jME-powered MMOG developed by SLX Games.: <http://www.nordgame.com/>
- bbgsite.coms review of Poisonville, a browser-based MMOFPS powered by jME.: <http://games.bbgsite.com/content/poisonville/index.shtml>
- Southern Illinois University Game Development Class: <http://www2.cs.siu.edu/~wainer/GameDevF13/GameDevF13.html>
- Press Coverage of Georgia Tech Student Projects: <http://gaygamer.net/2007/12/winter_2007_demo_day_at_georgi.html>
- Betaville Project at BxmC: <http://bxmc.poly.edu/betaville>
- a break, jMonkeyEngine forum: <http://jmonkeyengine.org/groups/development-discussion-jme2/forum/topic/a-break>
- At the end of the tour...: <http://blog.renanse.com/2008/08/at-end-of-tour.html>
- jME3 project, jMonkeyEngine forum: <http://jmonkeyengine.org/forum/topic/jme%D0%B7-project/>
- New Branch and Management, jMonkeyEngine GoogleCode Project: <http://code.google.com/p/jmonkeyengine/source/detail?r=4225>
- New Branch and Management, jMonkeyEngine Blog: <http://jmonkeyengine.com/blog/blog/2009/06/24/new-branch-and-management/>

---
Text from Wikipedia, "JMonkeyEngine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388987763), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
