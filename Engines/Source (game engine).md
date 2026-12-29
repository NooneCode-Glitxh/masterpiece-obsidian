---
type: engine
words: 1851
sources: 42
source: "https://en.wikipedia.org/w/index.php?oldid=1388535288"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Source (game engine)"
---

# Source (game engine)

**Source** (also referred to as **Source 1**) is a 3D [[Game engine|game engine]] developed by [[Valve Corporation|Valve]]. It debuted as the successor to [[GoldSrc]] in 2004 with the releases of *[[Half-Life - Source|Half-Life: Source]]*, *[[Counter-Strike - Source|Counter-Strike: Source]]*, and *[[Half-Life 2]]*. Valve used Source in many of their games in the following years, including *[[Team Fortress 2]]*, *[[Counter-Strike - Global Offensive|Counter-Strike: Global Offensive]]*, *[[Dota 2]]*, and the *[[Portal (series)|Portal]]* and *[[Left 4 Dead (franchise)|Left 4 Dead]]* franchises. Other notable third-party games using Source include most games in the *[[Titanfall]]* franchise, *[[Vampire - The Masquerade – Bloodlines|Vampire: The Masquerade – Bloodlines]]*, *[[Dear Esther]]*, *[[The Stanley Parable]]* and *Garry’s Mod*. Valve continues to support several Source games into the present day, and would incrementally release new branches of the engine until it was succeeded by [[Source 2]] in 2015.

## History

Source distantly originates from the [[GoldSrc]] engine, itself a heavily modified version of John Carmack's [[Quake engine]] with some code from the [[Quake II engine]]. Carmack commented on his blog in 2004 that "there are still bits of early *Quake* code in *Half-Life 2*". Valve employee Erik Johnson explained the engine's nomenclature on the Valve Developer Community:

> When we were getting very close to releasing ''[[Half-Life (video game)

Source was developed part-by-part from this fork onwards, slowly replacing GoldSrc in Valve's internal projects and, in part, explaining the reasons behind its unusually modular nature. Valve's development of Source since has been a mixture of licensed middleware and in-house-developed code. Older versions of Source use Bink Video for video playback, however more recent releases of the Source engine use WebM videos for menu backgrounds, [[Full-motion video|Full Motion Videos]], and splash screens.

.

### Modularity and notable updates

Source was created to evolve incrementally with new technology, as opposed to the backward compatibility-breaking "version jumps" of its competitors. Different systems within Source are represented by separate modules which can be updated independently. With [[Steam (service)|Steam]], Valve can distribute these updates automatically among its many users. In practice, however, there have been occasional breaks in this chain of compatibility. The release of *[[Half-Life 2 - Episode One|Half-Life 2: Episode One]]* and *The Orange Box* both introduced new versions of the engine that could not be used to run older games or mods without the developers performing upgrades to code and, in some cases, content. Both cases required markedly less work to update its version than competing engines.

#### Source 2006

The Source 2006 branch was the term used for Valve's games using technology that culminated with the release of *Half-Life 2: Episode One*. [[High-dynamic-range rendering|HDR rendering]] and color correction were first implemented in 2005 using *[[Day of Defeat - Source|Day of Defeat: Source]]*, which required the engine's shaders to be rewritten. The former, along with developer commentary tracks, were showcased in *[[Half-Life 2 - Lost Coast|Half-Life 2: Lost Coast]]*. *Episode One* introduced [[Phong shading]] and other smaller features. Image-based rendering technology had been in development for *[[Half-Life 2]]*, but was cut from the engine before its release and mentioned again by Gabe Newell in 2006 as a piece of technology he would like to add to Source to implement support for much larger scenes that are impossible with strictly polygonal objects.

#### Source 2007

The Source 2007 branch represented a full upgrade of the Source engine for the release of *The Orange Box*. An artist-driven, threaded particle system replaced previously hard-coded effects for all of the games within. An in-process tools framework was created to support it, which also supported the initial builds of Source Filmmaker. In addition, the facial animation system was made hardware-accelerated on modern video cards for "feature film and broadcast television" quality. The release of *The Orange Box* on multiple platforms allowed for a large code refactoring, which let the Source engine take advantage of multiple CPU cores. However, support on the PC was experimental and unstable until the release of *Left 4 Dead*. Multiprocessor support was later backported to *[[Team Fortress 2]]* and *[[Day of Defeat - Source|Day of Defeat: Source]]*. Valve created the Xbox 360 release of *The Orange Box* in-house, and support for the console is fully integrated into the main engine codeline. It includes asset converters, cross-platform play and Xbox Live integration. The PlayStation 3 release was outsourced to [[Electronic Arts]], and was plagued with issues throughout the process. Gabe Newell cited these issues when criticizing the console during the release of *The Orange Box*.

#### *Left 4 Dead* branch

The Left 4 Dead branch is an overhaul of many aspects of the Source engine through the development of the *Left 4 Dead* series. Multiprocessor support was further expanded, allowing for features like split screen multiplayer, additional post-processing effects, event scripting with Squirrel, and the highly-dynamic [[Left 4 Dead|AI Director]]. The menu interface was re-implemented with a new layout designed to be more console-oriented. This branch later fueled the releases of *[[Alien Swarm]]* and *[[Portal 2]]*, the former released with source code outlining many of the changes made since the branch began. *Portal 2*, in addition, served as the result of Valve taking the problem of porting to PlayStation 3 in-house, and in combination with [[Steam (service)|Steamworks]] integration creating what they called "the best console version of the game".

#### OS X, Linux, and Android support

In April 2010, Valve released all of their major Source games on OS X, coinciding with the release of the Steam client on the same platform. Valve announced that all their future games would be released simultaneously for Windows and Mac. The first of Valve's games to support Linux was *[[Team Fortress 2]]*, the port released in October 2012 along with the closed beta of the Linux version of Steam. Both the OS X and Linux ports of the engine take advantage of OpenGL and are powered by Simple DirectMedia Layer. During the process of porting, Valve rearranged most of the games released up to *The Orange Box* into separate, but parallel "singleplayer" and "multiplayer" branches. The game code to these branches was made public to mod developers in 2013, and they serve as the current stable release of Source designated for mods. Support for Valve's internal Steam Pipe distribution system as well as the Oculus Rift are included. In May 2014, Nvidia released ports of *Portal* and *Half-Life 2* to their Tegra 4-based Android [[Handheld game console|handheld game console]] Nvidia Shield.

### Source 2

Source 2 was announced by Valve as the successor to Source at the Game Developers Conference in March 2015. There, Valve stated that it would be free to use for developers, with support for the Vulkan graphical API, as well as using a new in-house [[Physics engine|physics engine]] called Rubikon. In June 2015, Valve announced that *[[Dota 2]]*, originally developed with Source, would be ported over to Source 2 in an update called *Dota 2 Reborn*. *Reborn* was first released to the public as an opt-in beta update that same month before officially replacing the original client in September 2015, making it the first game to use the engine. The engine had succeeded Source by the late 2010s.

## Tools and resources

### Source SDK

**Source SDK** is the software development kit for the Source engine, and contains many of the tools used by Valve to develop assets for their games. It comes with several command-line programs designed for special functions within the asset pipeline, as well as a few GUI-based programs designed for handling more complex functions. Source SDK was launched as a free standalone toolset through Steam, and required a Source game to be purchased on the same account. Since the release of *Left 4 Dead* in late 2008, Valve began releasing "Authoring Tools" for individual games, which constitute the same programs adapted for each game's engine build. After *[[Team Fortress 2]]* became free-to-play, Source SDK was effectively made open to all Steam users. When some Source games were updated to Source 2013, the older Source SDKs were phased out. The three applications mentioned below are now included in the install of each game.

There are three applications packaged in the Source SDK: Hammer Editor, Model Viewer, and Face Poser. The Model Viewer is a program that allows users to view models and can be used for a variety of different purposes, including development. Developers may use the program to view models and their corresponding animations, attachment points, bones, and so on. Face Poser is the tool used to access facial animations and choreography systems. This tool allows one to edit [[Computer facial animation|facial expressions]], gestures and movements for characters, lip sync speech, and sequence expressions and other acting cues and preview what the scene will look like in the game engine.

#### Hammer Editor

The Hammer Editor, the engine's official [[Level editor|level editor]], uses rendering and compiling tools included in the SDK to create maps using the binary space partitioning (BSP) method. Level geometry is created with 3D polygons called [[Brush (video games)|brushes]]; each face can be assigned a texture which also defines the properties of the surface such as the sounds used for footsteps. Faces can also be converted into a displacement allowing for more natural shapes such as hills to be created.

Scenery objects or complex geometry can be imported as separate 3D models from the game directory. These models can also be used as physics objects or interactive props. The editor also features an in-depth logic I/O system that can be used to create complex interactive elements. Signals to trigger different responses or change the state of an entity can be sent between entities such as buttons, [[Non-player character|NPCs]], intangible trigger brushes, and map props.

### Source Dedicated Server

The **Source Dedicated Server** (SRCDS) is a standalone launcher for the Source engine that runs multiplayer game sessions without requiring a client. It can be launched through Windows or Linux and can allow for custom levels and assets. Most third-party servers additionally run Metamod:Source and SourceMod, which together provide a framework on top of SRCDS for custom modification of gameplay on existing titles.

## Source Filmmaker

Source Filmmaker (SFM) is a 3D animation application that was built from within the Source engine. Developed by Valve, the tool was originally used to create movies for *Day of Defeat: Source* and *Team Fortress 2*. It was also used to create some trailers for Source Engine games. SFM was released to the public in 2012.

### Destinations Workshop Tools

In June 2016, Valve released the Destinations Workshop Tools, a set of free virtual reality (VR) creation tools running using the Source 2 SDK.

### Valve Developer Community

In June 2005, Valve opened the Valve Developer Community wiki. It replaced Valve's static Source SDK documentation with a full MediaWiki-powered community site.

### Academic papers

Valve staff have occasionally produced professional and/or academic papers for various events and publications, including SIGGRAPH, *Game Developer* magazine and Game Developers Conference, explaining various aspects of Source engine's development.

## Glitches

The Source engine is mostly known for its glitches and bugs, the most popular of which being **Bunnyhop**.

### Bunnyhop

Bunnyhopping (otherwise known as Bhopping) is a movement exploit that stems from Quake engine, which has made its way into the Source 1 engine. It is performed via timing a jump the exact moment you land on the ground, doing so makes the engine preserve your current velocity. This exploit can also be paired with [[Strafing (video games)|Air-Strafing]] to gain speed while in mid-air.

## Notable games using Source

In addition to the games listed above, *[[Titanfall (video game)|Titanfall]]*, *[[Titanfall 2]]*, and *[[Apex Legends]]* use a custom engine derived from Source. It has been significantly modified to the point where *Titanfall 2*'s lead engineer claimed of this engine that "there's not a lot of Source left".

## See also

- First-person shooter engine
- List of Source engine mods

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

- GitHub - ValveSoftware/Source-1-Games: Source 1 based games such as TF2 and Counter-Strike: Source, GitHub: <https://github.com/ValveSoftware/Source-1-Games>
- Welcome, Q3 source, Graphics, John Carmacks Blog: <http://www.armadilloaerospace.com/n.x/johnc/recent%20updates/archive?news_id=290>
- Talk:Erik Johnson, Valve Developer Community: <https://developer.valvesoftware.com/w/index.php?title=User_talk:Erik_Johnson&oldid=10088#GoldSource>
- Counter-Strike: Source - Full-Screen E3 2004 Presentation, GameSpy: <http://pc.gamespy.com/pc/counter-strike-remake-source-engine-powered/531716p1.html>
- CS:GO Update 7/24/2018: <https://www.gameconnect.net/content/70655/csgo-update-7-24-2018/>
- New Update Breaking New and Old Mods?, PlanetPhillip: <http://www.planetphillip.com/posts/new-update-breaking-new-and-old-mods/>
- Interview with Gabe Newell, DriverHeaven.net: <http://www.driverheaven.net/dhinterviews/gabenewell/>
- Valve Week, 1UP.com: <http://valve.1up.com/>
- Face-to-Face with TF2s Heavy, Steam news: <http://store.steampowered.com/news/1039/>
- Interview: Gabe Newell, PC Zone: <http://www.computerandvideogames.com/article.php?id=145846>
- Dual Core Performance: <http://forums.steampowered.com/forums/showpost.php?p=8413873&postcount=92>
- PCGH interview about Left 4 Dead, part 2: <http://www.pcgameshardware.de/aid,643448/Interview/PCGH_interview_about_Left_4_Dead_part_2/?page=2>

---
Text from Wikipedia, "Source (game engine)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388535288), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
