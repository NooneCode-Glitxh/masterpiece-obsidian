---
type: game
year: 2004
genre:
  - "[[First-person shooter|first-person shooter]]"
developer:
  - "Wouter van Oortmerssen"
  - "Lee Salzman"
  - "Mike Dysart"
platform:
  - "Linux"
  - "Microsoft Windows"
  - "macOS"
engine:
  - "Sauerbraten Game Engine"
designer:
  - "Wouter van Oortmerssen"
composer:
  - "Marc A. \"Fanatic\" Pullen"
mode:
  - "single-player video game"
  - "multiplayer video game"
complete: 90
words: 1103
sources: 33
source: "https://en.wikipedia.org/w/index.php?oldid=1361885722"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-30
made: build.py
aliases:
  - "Cube 2: Sauerbraten"
---

# Cube 2: Sauerbraten

***Cube 2: Sauerbraten*** (German for "sour roast", also known as *Sauer*) is a [[First-person shooter|first-person shooter]] released for Microsoft Windows, Linux, FreeBSD, OpenBSD, and Mac OS X using OpenGL and SDL.

In the style of *[[Quake (video game)|Quake]]*, the game features [[Single-player video game|single-player]] and [[Multiplayer video game|multiplayer]] game modes and contains an in-game [[Level editor|level editor]]. The [[Game engine|game engine]] is free and open-source software under the zlib License with commercial support available from the developer's business counterpart, Dot3 Labs.

The game media is released under various non-free licenses. The aim of the project is not to produce the most features and highest-quality graphics possible but rather to provide real-time, in-game map editing while keeping the engine source code small and elegant.

## Gameplay

*Cube 2* features singleplayer and multiplayer, the latter offering LAN, local, and online play. The game features multiple modes, such as [[Deathmatch (video games)|deathmatch]], Capture the Flag, and variations thereof. Players can also engage in online cooperative map editing. Single-player modes feature both episodic gameplay and deathmatches on multiplayer maps with AI bots instead of human opponents.

## History

### Development

*Cube 2: Sauerbraten* started as a redesign of the original *[[Cube (video game)|Cube]]* [[Game engine|game engine]]. The engine is written in C++ and OpenGL. The game shares most of its design goals and philosophy with its predecessor, but uses a new 6-directional heightfield (or octree) world model. The game was ported to iOS by developer FernLightning.

### Derivatives and forks

Since the engine code is open-source, a number of forks and derivatives have been based on it, most notably:

- *[[Platinum Arts Sandbox]]* forks the *Cube 2* engine to create a standalone [[Game creation system|game creation system]].
- *[[Red Eclipse]]*, a fork of *Cube 2* with improvements to the engine featuring a different style of gameplay. With version 2.0, it has been ported to the engine of *Tesseract*.
- *Tesseract*, which features an improved version of the *Cube 2* game engine. It offers better graphics, but has higher system requirements.
- *OctaForge* is a fork of Tesseract.
- *Tomatenquark* is a fork of *Cube 2* that was available from [[Steam (service)|Steam]].
- *Cardboard* is a fork created for the shooter game *Carmine Impact* available on [[Steam (service)|Steam]].
- *Syntensity* was a fork of *Cube 2* focused on creating online content using the *Intensity* engine.
- In 2012, Mozilla researcher Alon Zakai created a browser based demo called *BananaBread* by using Emscripten to port the C++ code to JavaScript and WebGL.

## Features

### Rendering engine

*Cube 2*'s [[Rendering (computer graphics)|rendering engine]] is designed around modern graphics processing units, which perform best with huge batches of geometry already stored in video memory. Lighting is precomputed into [[Lightmap|lightmap]]s—image files that correspond to geometry as textures—for efficient batching, with an additional stored directional component, that allows for efficient shader-based lighting effects. The original *[[Cube (video game)|Cube]]* engine's rendering engine assumed that overdraw (where polygons that do not appear in the final scene are occluded via the [[Z-buffering|z-buffer]]) was more processor-intensive than sending new streams of triangles to the graphics processing every frame, which vastly limited its performance on more modern hardware where memory bandwidth is a greater limiting factor. The most recent releases (starting with "CTF Edition") support a precomputed visibility system (PVS) for graphics cards that do not support hardware occlusion.

### Real-time editing

*Cube 2: Sauerbraten* uses a 6-directional heightfield (or octree) world model. An octree, in Sauerbraten, is a cube that can be split into eight smaller cubes; those smaller cubes are also octrees, and can be subdivided further. This allows much more complex level geometry and easier editing.

Each cube-shaped node in the octree represents a renderable volume, or a type of Marching cube, which are referred to as a *cube*, where each edge of this cube can be lengthened or shortened to deform the cube into a variety of other shapes. Corners of cubes can also be "pushed" or "pulled" to create crude curves. The what you see is what you get realtime editing has enabled level designers to add a lot of detail to maps, while reducing the time spent on actual creation. This is in contrast to traditional modern polygon soup 3D engines which take a model generated as an essentially random batch of triangles from an external modelling program and attempt to spatially subdivide the model's triangles after the fact by splitting them to fit into tree structures, such as a BSP tree or even an octree, that require costly pre-processing to build. *Cube 2*'s novelty thus lies in that the world representation is the octree, or Marching cubes, structure itself, from which efficient triangle batches are generated for the graphics processing unit to render, without need for expensive and time-consuming pre-processing.

## Reception

The game has been shown in a Burger King television commercial. It also received four out of five stars in a MacWorld UK review and was mentioned in issue 3 of *Games for Windows: The Official Magazine* (as well as their "101 Free Games" article), where it was described as being "perfect for both stingy and creative gamers alike".

The "CTF Edition" was reviewed positively by Phoronix, a Linux-focused hardware and software review website, as well as Linux.com, a website providing news related to free and open-source software. PC World recommended the in-game editor for amateur game design.

In May 2016, the Dutch film production company Rinkel Film posted on a [[Unity (game engine)|Unity]] forum seeking a video game to feature in their upcoming movie. The announcement stated: "*The two main characters in our movie, two teenagers, are very good with computers and play a shooting-game against each other from home in several scenes. Therefore, we are looking for a game we can use. If you have ever wanted your game to be in a movie, then this is your chance!*" Among the various suggestions, one from user Darkhog recommended *Cube 2: Sauerbraten* as a suitable candidate. The game was ultimately featured in the 2017 psychological thriller *Silk Road*, directed by Mark de Cloe. In several scenes, the protagonists are shown playing *Cube 2: Sauerbraten*, although it is referred to onscreen simply as "*The Cube*".

In 2015, as part of the Horizon series, the BBC aired the 1-hour long documentary: "*Are Video Games Really That Bad?*" (Season 2015, Episode 12), which examined both the potential negative and positive effects of video games on individuals. *Cube 2: Sauerbraten* was featured prominently in the documentary, appearing in several scenes and being used as an example in various research studies discussed throughout the program, although it was not named explicitly.

## See also

- *[[Cube (video game)|Cube]]*
- List of free first-person shooters
- List of open source games
- Platinum Arts Sandbox Free 3D Game Maker

## Where the facts come from

- Sauerbraten Credits/Authors, sauerbraten.org: <http://sauerbraten.org/README.html#credits_slash_authors>
- Cube 2: Sauerbraten, GameSpot: <https://www.gamespot.com/games/cube-2-sauerbraten>
- CVS log for ports/Games/Sauerbraten/Makefile: <https://cvsweb.openbsd.org/ports/games/sauerbraten/Makefile>
- Sauerbraten License, sauerbraten.org: <http://sauerbraten.org/README.html#license>
- Dot3 Labs - Sauerbraten Technology, dot3labs.com: <http://dot3labs.com/sauerbraten.php4>
- Sauerbraten FPS Updated, insidemacgames.com: <http://www.insidemacgames.com/news/story.php?ArticleID=14975>
- Sauerbraten 2008_06_20, macupdate.com: <http://www.macupdate.com/info.php/id/21106/sauerbraten>
- Cube, Open Source FPS, Comes to iPhone, Wired (magazine): <https://www.wired.com/2008/10/fps-on-iphone-c/>
- A list of every cube and sauerbraten mod ever, Cube Engine Games: <http://cubeengine.com/forum.php?action=display_thread&thread_id=2536&start=0>
- Red Eclipse: A free arena shooter featuring parkour, www.redeclipse.net: <https://www.redeclipse.net/>
- Red Eclipse: Documentation - Information for v2, www.redeclipse.net: <https://www.redeclipse.net/docs/Information-for-v2>
- Announcing Tesseract...: <http://cubeengine.com/forum.php4?action=display_thread&thread_id=2534>

---
Text from Wikipedia, "Cube 2: Sauerbraten", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1361885722), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
