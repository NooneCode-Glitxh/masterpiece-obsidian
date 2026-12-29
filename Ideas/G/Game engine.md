---
type: idea
words: 2222
sources: 21
source: "https://en.wikipedia.org/w/index.php?oldid=1389261839"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-02
made: build.py
aliases:
  - "Game engine"
---

# Game engine

A **game engine** is a software framework primarily designed for the development of video games, and generally includes relevant libraries and support programs. The "engine" terminology is similar to the term "software engine" used in the software industry.

Furthermore, *game engine* may also refer to the integrated development environment as an interface behind the given framework, typically a suite of visual development tools and features for developing video games.

[[Video game developer|Game developers]] can use game engines to create and publish video games across platforms, such as desktops, mobile devices, [[Video game console|video game console]]s, and other types of computers. The core functionalities commonly covered by a game engine are a 2D or 3D [[Rendering (computer graphics)|renderer]], [[Physics engine|physics engine]], audio engine, scripting, [[Computer animation|animation]], artificial intelligence, networking, streaming, memory management, threads, localization support, scene graph, and cinematics. Game engine developers often economize game development through reuse or adaptation of abstractions built into game engines for production of various games, or through porting of videogames from a single to other target platforms.

## Purpose

In many cases, game engines provide a suite of visual [[Game development tool|development tools]] in addition to reusable software components. These tools are generally provided in an integrated development environment to enable simplified, rapid development of games in a data-driven manner. Game-engine developers often attempt to preempt implementer needs by developing robust software suites, which include many elements a game developer may need to build a game. Most game-engine suites provide facilities that ease development, such as graphics, sound, physics and artificial intelligence (AI) functions. These game engines are sometimes called "middleware" because, as with the business sense of the term, they provide a flexible and reusable software platform which provides all the core functionality needed, right out of the box, to develop a game application while reducing costs, complexities, and time-to-market—all critical factors in the highly competitive video game industry.

Like other types of middleware, game engines usually provide platform abstraction, allowing the same game to run on various platforms (including [[Video game console|game consoles]] and personal computers) with few, if any, changes made to the game source code. Often, programmers design game engines with a component-based architecture that allows specific systems in the engine to be replaced or extended with more specialized (and often more expensive) game-middleware components. Some game engines comprise a series of loosely-connected game middleware components that can be selectively combined to create a custom engine, instead of the more common approach of extending or customizing a flexible integrated product. However achieved, extensibility remains a high priority for game engines due to the wide variety of uses for which they are applied. Despite the specificity of the name "game engine", end users often re-purpose game engines for other kinds of interactive applications with real-time graphical requirements—such as marketing demos, architectural visualizations, training simulations, and modeling environments.

## Capabilities and Limitations

Some game engines only provide real-time 3D rendering capabilities instead of the wide range of functionality needed by games. These engines rely upon the game developer to implement the rest of this functionality or to assemble it from other game-middleware components. These types of engines are generally referred to as a "graphics engine", "rendering engine", or "3D engine" instead of the all-encompassing term "game engine". This terminology is inconsistently used, as many full-featured 3D game engines are simply referred to as "3D engines". Examples of graphics engines include: [[Crystal Space]], [[Genesis3D]], Irrlicht, [[OGRE]], RealmForge, Truevision3D, and Vision Engine. Modern game- or graphics-engines generally provide a scene graph—an object-oriented representation of the 3D game-world which often simplifies game design and can be used for more efficient rendering of vast virtual worlds. Most game engines or graphics engines use a Graphics API, which eases communication with the GPU. But older games did not have hardware acceleration or GPUs and had to build their own software renderer.

As technology ages, the components of an engine may become obsolete or insufficient for the requirements of a given project. Since the complexity of programming an entirely new engine may result in unwanted delays (or necessitate that a project restart from the beginning), an engine-development team may elect to update their existing engine with newer functionality or components.

Game engines are not limited to use in the video game field, and have found uses in other scientific fields. Part of this is due to game engines being optimized for consumer-grade computing equipment rather than high-performance computing, allowing researchers to develop programs for their use on lower cost machines. Game engines also simplify many of the computing operations needed for scientific software, including graphics, networking, and interactivity, reducing the need to develop these features themselves.

## History

Before game engines, games were typically written as singular entities: a game for the Atari 2600, for example, had to be designed from the bottom up to make optimal use of the display hardware—this core display routine is now called the kernel by developers of games for older systems. Other platforms had more leeway, but even when display was not a concern, memory constraints usually sabotaged attempts to create the data-heavy design that an engine needs. Even on more accommodating platforms, very little could be reused between games. The rapid advance of arcade hardware—which was the leading edge of the market at the time—meant that most of the code would have to be thrown out afterwards anyway, as later generations of games would use completely different game designs that took advantage of extra resources. Thus, most game designs through the 1980s were designed through a hard-coded rule set with a small number of levels and graphics data. Since the [[Golden age of arcade video games|golden age of arcade video games]], it became common for video game companies to develop in-house game engines for use with first-party software.

A notable example of an in-house game engine on home consoles in the mid-1980s was the smooth side-scrolling engine developed by Shigeru Miyamoto's team at [[Nintendo]] for the Nintendo Entertainment System (NES). The engine they had developed for the side-scrolling [[Racing video game|racing game]] *[[Excitebike]]* (1984) was later employed for the scrolling [[Platformer|platformer]] *[[Super Mario Bros|Super Mario Bros.]]* (1985). This allowed [[Mario]] to smoothly accelerate from a walk to a run, rather than move at a constant speed like in earlier platformers.

While third-party game engines were not common until the rise of 3D computer graphics in the 1990s, several 2D [[Game creation system|game creation system]]s were produced in the 1980s for independent video game development. These include *[[Pinball Construction Set]]* (1983), ASCII's *War Game Construction Kit* (1983), *Thunder Force Construction* (1984), *[[Adventure Construction Set]]* (1984), *[[Garry Kitchen's GameMaker]]* (1985), *[[Wargame Construction Set]]* (1986), *Shoot-'Em-Up Construction Kit* (1987), *[[Arcade Game Construction Kit]]* (1988), and, most popularly, ASCII's *[[RPG Maker]]* engines from 1998 onward. Klik & Play (1994) is another legacy offering that is still available.

Although the term was first used in the 1990s, a few earlier systems in 1980s were retroactively considered game engines, such as Sierra's [[Adventure Game Interpreter]] (AGI) and SCI systems, LucasArts' [[SCUMM]] system and [[Incentive Software]]'s Freescape engine (in 1986). Unlike most modern game engines, these game engines were never used in any third-party products (except for the SCUMM system, which was licensed to and used by [[Humongous Entertainment]]).

The term *game engine* emerged in the mid-1990s, particularly with the rise of 3D games like [[First-person shooter|first-person shooter]]s, which often featured a dedicated first-person shooter engine. For instance, Epic Games, founded by Tim Sweeney, debuted its Unreal Engine in 1998.

The popularity of [[Id Software]]'s *[[Doom (1993 video game)|Doom]]* and *[[Quake (series)|Quake]]* games are usually attributed to the rise of the game engine. Rather than building from scratch, its developers licensed the core portions of the software and designed their own graphics, characters, weapons, and levels—they were the "game content" or "game assets". Separation of game-specific rules and data from basic concepts like [[Collision detection|collision detection]] and game entity meant that teams could grow and specialize.

Later games, such as [[Id Software|id Software]]'s *[[Quake III Arena]]* and [[Epic Games]]' *[[Unreal (1998 video game)|Unreal]]* (1998), were designed with this approach in mind, with the engine and content developed separately. The practice of licensing such technology proved to be a useful auxiliary revenue stream for some game developers, as a single license for a high-end commercial game engine can range from $10,000 to millions of dollars, and the number of licensees can reach several dozen companies, as seen with the [[Unreal Engine]]. At the very least, reusable engines make developing game sequels faster and easier, which was a valuable advantage in the competitive video game industry. While a strong rivalry existed between Epic Games and id Software around 2000, Epic Game's Unreal Engine has since become far more popular than [[Id Tech 4|id Tech 4]] and its successor, [[Id Tech 5|id Tech 5]].

## Modern Game Engines

Modern game engines are considered some of the most complex applications written, often featuring dozens of finely-tuned systems interacting to ensure a precisely-controlled user experience. The continued evolution of game engines has created a strong separation between rendering, scripting, artwork, and level design. As such, it is now common, for example, for a typical game development team to have several times as many artists as actual programmers.

While third-party game engines are predominantly used in the development of first-person shooter games, they are also being used across other genres. For example, [[Gamebryo]] is used in *[[The Elder Scrolls III - Morrowind|The Elder Scrolls III: Morrowind]]* and *[[Dark Age of Camelot]]*, whereas Unreal Engine 2 is used in *[[Lineage II]]*. Game engines are also used for games originally developed for home consoles, with [[RenderWare]] for the *[[Grand Theft Auto]]* and *Burnout* franchises as an example.

Due to modern multi-core systems and growing demands in realism, exploiting threads has become more important for modern game engines. Separate threads of execution within a game engine manage intensive operations, including [[Rendering (computer graphics)|rendering]], asset streaming, audio playback, and physics simulation. Racing games have typically been at the forefront of threading with the physics engine running in a separate thread long before other core subsystems were moved, partly because rendering and related tasks need updating at only 30–60 Hz. For example, on PlayStation 3, physics ran in *Need For Speed* at 100 Hz, versus *[[Forza Motorsport 2]]* at 360 Hz.

As game engine technology matures and becomes more user friendly, the application of game engines has widened in scope. They are now used for [[Serious game|serious game]]s: visualization, training, medical, and military simulation applications, with the [[CryEngine]] being one example. To improve accessibility, new hardware platforms are also now targeted by game engines, including mobile phones (e.g. Android, iPhone) and web browsers. (e.g. WebGL, Shockwave, Flash, Trinigy's WebVision, Silverlight, Unity Web Player, O3D and pure DHTML.)

Additionally, more game engines are being built upon higher-level languages, such as Java, C# and .NET (e.g., TorqueX, and Visual3D.NET), Python ([[Panda3D]]), or Lua Script (Leadwerks). As most 3D-rich games are now mostly limited by the power of a graphics card, the potential slowdown due to translation overheads of higher-level languages becomes negligible, while productivity gains offered by these languages serve the game engine developers' benefit. These recent trends are being propelled by companies such as Microsoft to support indie game development. Microsoft developed XNA as the primary Software Development Kit (SDK) for all video games released on Xbox and their related products. This includes the Xbox Live Indie Games channel designed specifically for smaller developers who do not have the extensive resources necessary to box games for sale on retail shelves. It is becoming easier and cheaper than ever to develop game engines for platforms that support managed frameworks.

## Game Engines as an Industry

Producers of game engines decide how they allow users to use their products. Just as gaming is an industry, so are the engines they are built off. The major game engines come at varying prices, whether it be in the form of subscription fees or license payments.

Free and open-source engines such as [[Godot (game engine)|Godot]], have seen a rise in popularity, particularly following the 2023 Unity pricing controversy which drove game developers and studios to seek engines with a permissive license.

## Gaming Middleware

Applied more broadly, game engines themselves can be described as middleware. In video games, however, *middleware* is often used to refer to subsystems of functionality within a game engine. Some game middleware does only one thing yet does it more convincingly or more efficiently than general purpose middleware.

The four most-widely used middleware packages that provide subsystems of functionality include RAD Game Tools' Bink, Firelight [[FMOD]], Havok, and Scaleform GFx. RAD Game Tools develops Bink for basic video rendering, along with Miles audio, and Granny 3D rendering. Firelight FMOD is a low cost robust audio library and toolset. Havok provides a robust physics simulation system, along with a suite of animation and behavior applications. Scaleform provides GFx for high performance Flash UI and high-quality video playback, and an Input Method Editor (IME) addon for in-game Asian chat support.

Other middleware is used for performance optimization—for example Simplygon helps to optimize and generate [[Level of detail (computer graphics)|level of detail]] meshes, and Umbra adds occlusion culling optimizations to 3D graphics.

Some middleware contains full source code, or is provided an API reference for a compiled binary library. Some middleware programs can be licensed either way, usually for a higher fee for full source code.

## See also

- 3D computer graphics
- Authoring system
- [[Game physics]]
- List of first-person shooter engines
- List of game engines
- List of game middleware
- Virtual studio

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

- Technologies and Innovation: Second International Conference, CITI 2016, Guayaquil, Ecuador, November 23-25, 2016, Proceedings, Springer: <https://books.google.com/books?id=bZZyDQAAQBAJ&pg=PA146>
- Common game development terms and definitions | Game design vocabulary | Unity, Unity: <https://unity.com/how-to/beginner/game-development-terms>
- Introduction - Unreal Engine (Canterbury Software Summit 2013 slides), Unreal Engine: <https://cdn2.unrealengine.com/Resources/files/Build_1.x_Not_1.0_JamesTan-1535398852.pdf>
- What is a Game Engine?, GameCareerGuide.com: <http://www.gamecareerguide.com/features/529/what_is_a_game_.php>
- My Turn: The Real Cost of Middleware, Gamedaily.com: <http://www.gamedaily.com/articles/features/my-turn-the-real-cost-of-middleware/71334/?biz=1>
- Scene Graph in Unreal Editor for Fortnite, Epic Games Developer: <https://dev.epicgames.com/documentation/en-us/fortnite/scene-graph-in-unreal-editor-for-fortnite>
- Game Engines in Scientific Research: <https://cacm.acm.org/research/introduction-64/>
- War Game Construction Kit, :ja:Oh!FM: <http://retropc.net/fm-7/museum/softhouse/ascii/000701300.html>
- Thunder Force Construction, :jp:Oh!FM: <http://retropc.net/fm-7/museum/softhouse/tecnosoft/330602301.html>
- Freescape Engine, Universal Videogame List: <https://www.uvlist.net/groups/info/freescapeengine>
- The CEO behind Fortnite says its evolving beyond being a game and explains the companys ambitious vision, Business Insider: <https://www.businessinsider.com/epic-games-ceo-tim-sweeney-fortnite-unreal-engine-2019-3>
- id Tech 5 Interview • Page 1 • Interviews •, Eurogamer.net: <http://www.eurogamer.net/articles/id-tech-5-interview>

---
Text from Wikipedia, "Game engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1389261839), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
