---
type: engine
words: 379
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1388554905"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "OpenSimulator"
image: "https://upload.wikimedia.org/wikipedia/commons/5/50/Opensimulator_logo200x160.png"
---

# OpenSimulator

![OpenSimulator|360](https://upload.wikimedia.org/wikipedia/commons/5/50/Opensimulator_logo200x160.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Opensimulator_logo200x160.png)*

**OpenSimulator** is an open-source server platform originally launched in 2007 for hosting [[Virtual world|virtual world]]s and metaverse environments. It is largely compatible with the virtual world *[[Second Life]]* but full compatibility is not a design goal.

## Features

OpenSimulator is written in C# and is designed to be easily expanded through the use of plugin modules. OpenSimulator can operate in one of two modes: standalone or grid mode. In standalone mode, a single process handles the entire simulation. In grid mode, various aspects of the simulation are separated among multiple processes, which can exist on different machines.

OpenSimulator uses loadable modules for most of its functionality. These loadable modules can be independently developed to add functionality to the server.

OpenSimulator currently uses a modified Second Life protocol for client to server communication, and requires retrofitting to a suitable virtual world viewer (client) in order to connect. Interoperability with Second Life protocols was initially a design goal. During the OpenSimulator Community Conference 2018, the core developers announced they may not always seek to maintain compatibility with Linden Lab's Second Life Protocols, and may change or add facilities in line with differing aims.

OpenSim has a number of features not available in Second Life. These include virtual world content (OAR) and avatar inventory (IAR) save and load capabilities, extensions to the scripting language that enable saving and retrieval of text data to avatar inventory in notecard format and the creation and management of non-player characters (NPCs).

OpenSim also uses an architecture known as "Hypergrid", which allows users to teleport between multiple OpenSim-based virtual worlds by providing a hyperlinked map which indexes public grids. This allows for public grids to retain teleportation links to each other without having to be on the same grid. The number of hypergrid-enabled OpenSimulator grids fluctuates. As of February 2023, there were just over 400 active hypergrid-enabled services.

## See also

- [[Open Wonderland]] – A Java-based open source 3D toolkit for creating collaborative virtual worlds.
- IBM Virtual Universe Community – One of the largest contributors to the OpenSim project.
- Open Cobalt – A decentralized open source virtual world architecture.
- High Fidelity Inc - A "next-generation" social virtual reality platform.
- JanusVR - Immersive web browsing software support VR and loading worlds via web content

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

- Download - Current release, OpenSimulator: <http://opensimulator.org/wiki/Download#Current_release>
- Configuration, OpenSimulator: <http://opensimulator.org/index.php?title=Configuration&oldid=50879>
- A Bridge between Virtual Worlds: Second Lifes new program links virtual environments, Technology Review: <https://www.technologyreview.com/2008/08/11/219365/a-bridge-between-virtual-worlds/>
- Getting Started with Region Modules, OpenSimulator: <http://opensimulator.org/index.php?title=Getting_Started_with_Region_Modules&oldid=28743>
- Hypergrid, OpenSimulator: <http://opensimulator.org/index.php?title=Hypergrid&oldid=51853>

---
Text from Wikipedia, "OpenSimulator", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388554905), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
