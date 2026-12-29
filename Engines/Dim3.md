---
type: engine
words: 324
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1388555479"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Dim3"
image: "https://upload.wikimedia.org/wikipedia/en/6/65/Dim3_Engine_Logo_For_Software_Info.png"
---

# Dim3

![Dim3|360](https://upload.wikimedia.org/wikipedia/en/6/65/Dim3_Engine_Logo_For_Software_Info.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Dim3_Engine_Logo_For_Software_Info.png)*

**Dim3**, also known as **Dimension 3**, is a free and open-source 3D [[Game engine|game engine]] created by Brian Barnes. It has been chosen as a staff pick for OS X development software by Apple. and featured as one of their "hot game building tools." dim3 has an entry in DevMaster's 3D engines database.

dim3 uses OpenGL for rendering, JavaScript for scripting, XML for data and Simple DirectMedia Layer for resolution switching, input, and sound.

## Components

dim3 includes four applications: Engine, Editor, Animator, and Setup.

The Engine is the deployment application that runs games created in dim3. The games (or "projects") are cross-platform and only require the proper engine to run on the proper platform. The engine runs on Mac OS X, Microsoft Windows, iOS, and can be compiled on Linux. All versions can play network games with each other.

The Editor is used to create levels by importing various 3D models into it. The Editor is capable of per-pixel lighting, bump and specular mapping, real-time lighting and/or baked lighting, particles and other special effects, skeletal animation, and customization through javascript.

The Animator is used to add loop animations and effects to models used with dim3. The Animator is used to add bones, setup poses for the bones, and to combine those poses into animations. The Animator uses a [[Skeletal animation|skeletal animation]] system. This makes character movement simplistic yet very realistic.

Setup is a utility that is used to change all other settings in the project, for example, the HUD, network, or particle settings.

A data folder, representing the game, contains all the maps, models, artwork, sounds, and scripts required to create a game in dim3. Each game is self-contained in up to 3 data folders, though only one is actually needed. All non-editor data is in standard formats: PNG, WAV, and mp3. A demonstration "game" is added to dim3, though it is not really a game in itself but shows most of the engine's capabilities.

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

- OS Downloads: <http://www.klinksoftware.com/>
- Google Code: <https://code.google.com/p/dim3/>
- Dim3: The making of a game engine, InsideMacGames: <http://www.insidemacgames.com/features/view.php?ID=312>
- dim3 Download: <https://www.apple.com/downloads/macosx/development_tools/dim3.html>
- Game Building Tools, Inside Mac Games: <https://www.apple.com/games/articles/2005/08/gamebuildingtools/>
- dim3, DevMaster: <http://www.devmaster.net/engines/engine_details.php?id=292>

---
Text from Wikipedia, "Dim3", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388555479), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
