---
type: engine
words: 627
sources: 10
source: "https://en.wikipedia.org/w/index.php?oldid=1388568743"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Marmalade (software)"
---

# Marmalade (software)

**Marmalade SDK** was a cross-platform software development kit and [[Game engine|game engine]] from Marmalade Technologies Limited (previously known as [[Ideaworks Game Studio|Ideaworks3D Limited]]) that contains library files, samples, documentation and tools required to develop, test and deploy applications for mobile devices.

## Overview

The underlying concept of the Marmalade SDK is write once, run anywhere so that a single codebase can be compiled and executed on all supported platforms rather than needing to be written in different programming languages using a different API for each platform. This is achieved by providing a C/C++ based API which acts as an abstraction layer for the core API of each platform.

Depending on the license purchased, Marmalade SDK supports deployment of applications to the following platforms: Android, BlackBerry 10, iOS, LG Smart TV, Tizen, Mac OS X, Windows Desktop, Roku 2, Roku 3, and Windows Phone 8, but not Linux.

The main Marmalade SDK consists of two main layers. A low level C API called Marmalade System provides an abstraction layer that allows a programmer access to device functionality such as memory management, file access, timers, networking, input methods (e.g. accelerometer, keyboard, touch screen) and sound and video output. Marmalade SDK is a C++ API that provides higher level functionality mostly focused on support for 2D (e.g. bitmap handling, fonts) and 3D graphics rendering (e.g. 3D mesh rendering, boned animation). It includes an extensible resource management system and HTTP networking. Marmalade SDK supports Objective C.

Marmalade SDK allows access to the graphics rendering capabilities of mobile devices either by using the OpenGL ES API directly (both OpenGL ES 1.x and 2.x are supported) or by using the functionality provided by the Marmalade SDK layer. Marmalade SDK provides support for loading and rendering graphics resources such as bitmap images and 3D model data which would need to be implemented by the user if using OpenGL ES directly. Marmalade SDK provides exporter plug-ins for use with Autodesk 3DS Max and Autodesk Maya to allow 3D models and animations to be used in applications. For supporting older devices with no dedicated rendering hardware, a legacy software based rendering option is provided. On 9 October 2015, Marmalade introduced its own 2D and 3D authoring tools.

Marmalade Technologies Limited formerly Ideaworks Ltd, the maker of the 2D/3D Marmalade SDK announced in September 2016 the ceasing of production and support of its Marmalade Game Platform, choosing instead to focus on the output of its own game studio known as Marmalade Game Studio Ltd. The company announced that after the final iteration in March 2017 the licence server will be turned off and support will cease.

In January 2017 GMO Cloud– based in Japan obtains the exclusive rights to use the Marmalade SDK which supports both native and hybrid browser-based apps, accelerating the development of new features and supporting game and app development.

In May 2018, GMO Cloud announced the discontinuation of Marmalade.

## Reception

On November 12, 2015, the Marmalade Platform won at The Independent Game Developers' Association Awards 2015 in the category of "Best Engines & Middleware, Tools & Tech".

## Games

This is a list of notable games which had been built using the Marmalade SDK.

- *Angry Birds POP!*
- *[[Backbreaker (video game)|Backbreaker]]*
- *[[Call of Duty - World at War – Zombies|Call of Duty: World at War: Zombies]]*
- *[[Doodle Jump]]*
- *Draw Something*
- *[[Godus]]*
- *[[Lara Croft and the Guardian of Light]]*
- *[[Metal Gear Solid Mobile]]*
- *Need for Speed: Shift*
- *[[Peggle]]*
- *[[Plants vs. Zombies]]*
- *[[Pro Evolution Soccer]]* games
- *[[SimCity|SimCity Build It]]*
- *[[Tetris]]*
- *[[Worms (series)|Worms]]*
- *Eternium*
- *Creature Quest*
- *Expendable:Rearmed*
- *Blur Overdrive*

Marmalade's in house game development is through Marmalade Game Studio Ltd. and publish the following games:

- *Cluedo*
- *The Game of Life*
- *Spinguins*
- *RIZE: Zombies*
- Sudoku 4Two Multiplayer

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

- Marmalade adds native support for QNX OS and BlackBerry PlayBook, Pocket Gamer: <http://www.pocketgamer.biz/r/PG.Biz/Marmalade+SDK/news.asp?c=32974>
- Marmalade 6.4 is here: <http://www.madewithmarmalade.com/blog/marmalade-64-here>
- The Two Sides of Marmalade, Marmalade SDK documentation: <http://docs.madewithmarmalade.com/native/overview/thetwosides.html>
- Marmalade |, Madewithmarmalade.com: <https://www.madewithmarmalade.com/blog/marmalade-gdc-usa>
- Floating your boat - Marmalades newly-optimised graphics pipeline, Marmalade SDK blog: <https://www.madewithmarmalade.com/blog/floating-your-boat-%E2%80%93-marmalade%E2%80%99s-newly-optimised-graphics-pipeline>
- Introducing 2D Kit and 3D Kit: <https://www.madewithmarmalade.com/blog/introducing-2d-kit-and-3d-kit>
- Marmalade ceasing SDK support, focusing on game making: <http://www.gamesindustry.biz/articles/2016-09-13-marmalade-ceasing-sdk-support-focusing-on-game-making>
- GMO Cloud Obtains Exclusive Rights to Use the Marmalade SDK, Which Supports Both Native and Hybrid Browser-Based Apps, Accelerating the Deve: <https://ir.gmocloud.com/english/news/170104_2682.html>
- Marmalade Wins Big at TIGA Awards: <https://www.madewithmarmalade.com/press-release/marmalade-wins-big-tiga-awards>
- Archived copy, awards.tiga.org: <http://awards.tiga.org/>

---
Text from Wikipedia, "Marmalade (software)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388568743), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
