---
type: engine
words: 802
sources: 35
source: "https://en.wikipedia.org/w/index.php?oldid=1388599144"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-29
made: build.py
aliases:
  - "Defold"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6d/%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF_Defold.svg/500px-%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF_Defold.svg.png"
---

# Defold

![Defold|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6d/%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF_Defold.svg/500px-%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF_Defold.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF_Defold.svg)*

**Defold** is a cross-platform, free, and source-available [[Game engine|game engine]] developed by [[King (company)|King]], and later the Defold Foundation. It is used to create mostly two-dimensional (2D) games, but is fully capable of three-dimensional (3D) as well.

Defold is a downloadable desktop app, and ships with its own embedded IDE. Defold targets desktop, mobile, and [[Browser game|web]] platforms. Defold is free-to-use and is source-available. Defold has over 30,000 users, and has been used to publish over 100 games. Exported games with Defold can use less than 100kB RAM and very small bundle sizes, less than 2 MB, due to the Engine's modularization and efficient core.

## Features

Defold uses Lua for scripting, but also allows native extensions, written in C, C++, and target-specific native languages. Defold projects are organized as collections, which consist of a hierarchy of game objects containing in-game entities. Scripting between game objects is handled using the message-passing paradigm, which allows scripts to intercommunicate in call-response and event-based models. Defold's IDE natively supports in-editor Git tracking.

### Supported platforms

The Defold editor can be run on three platforms and natively supports targeting six major platforms. Defold supports exports for:
- Windows (32-bit and 64-bit)
- macOS (x86_64 and Apple Silicon)
- Linux
- HTML (HTML5 and WebAssembly)
- Android (32-bit and 64-bit)
- iOS

The editor is currently supported on:
- Windows (Vista or newer; 64-bit)
- macOS (11 Big Sur or newer)
- Ubuntu (18.04 or newer; 64-bit)

### Scripting and editor

Users communicate with the engine via a Lua API. LuaJIT is used on all platforms except HTML and just-in-time compilation is enabled on permitted platforms. Users can extend the engine using C, C++, Java, Objective-C, and JavaScript for platform-specific or more performant code. In addition, the community maintains TypeScript and Haxe bindings. Scripts are platform-agnostic.

The editor includes a visual scene editor, debugger, asset management, tilemap editor, and all templates required for bundling the game. Newer versions support hot-reloading, to make changes to assets and scripts without rebuilding the project.

### Rendering

The render pipeline can be customized via a render script API, which can be translated into OpenGL, OpenGL ES, Vulkan, or Metal (via MoltenVK) depending on the user's needs. Shaders can be written in GLSL for various post-processing effects.

### Engine extensions

Defold has support for extensions, which are plugins that extend the engine, where users can integrate auxiliary solutions into their projects. There are libraries for simplifying game systems, interacting with hardware, and integration with third-party software. Both the Defold Foundation and the community host their extensions on the Defold Asset Portal.

## History

Defold was created in 2008 by Christian Murray and Ragnar Svensson As a side-project while they were working at Avalanche Studios, and later as a full time business before being acquired by [[King (company)|King]] in 2014. Defold was developed and used internally at King for a few years before the decision was made to make Defold available to developers outside of King. The announcement and release of Defold as a free to use game engine was made at the Game Developers Conference in San Francisco in March 2016. Some mobile developers expressed concern about King's long term intentions for the engine, as well as the lack of a clear business goal. Development has continued with bi-weekly incremental releases of the engine and editor, with a major milestone being the release of the new editor in 2017. Defold was nominated for best engine in the 2018 Develop Awards, the 2018 and 2019 Mobile Games Awards.

In 2020, the Defold Foundation was established to oversee the development and stewardship of the engine, ensuring its independence from any single entity. In the process, the source code for the engine was made public. King released the source on GitHub as open source game engine, but community of developers questioned the choice of license, as it was initially unclear. Many assumed it was released under an Apache 2.0 - popular open source license. However, King had used a custom license that prevented commercialization of the Defold editor, so that Defold would always remain free for developers to use, calling into question whether it could be considered open source as defined by the Free Software Foundation and the Open Source Initiative.

## Licensing

Defold is released under the "Defold License" which is derived from the permissive Apache License, Version 2.0. The engine is "source available" and developers can access the engine's source code on GitHub.

The "Defold License" permits any use of the code except for the sale of the Defold engine itself. However, games made with the Defold Engine are unaffected and can be distributed freely without restriction or royalties.

## Funding

The Defold Foundation is funded entirely by community donations and corporate partnerships. The Defold engine is maintained by both the Defold foundation and open source developers.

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

- The Defold License, Defold.com: <https://defold.com/license/>
- King has opened up and relinquished control of the Defold game engine, Game Developer: <https://www.gamedeveloper.com/business/king-has-opened-up-and-relinquished-control-of-the-defold-game-engine>
- Candy Crush studio King releases Defold game development engine for free, Wired.co.uk: <https://www.wired.co.uk/article/king-game-engine-defold-free>
- King is making its Defold game engine open source, Pocketgamer.biz: <https://www.pocketgamer.biz/news/73390/king-defold-open-source/>
- Defold: A Grant for the Web Awardee, Grantfortheweb.org: <https://www.grantfortheweb.org/blog/defold>
- Kings Defold game engine is now available for free, Game Developer: <https://www.gamedeveloper.com/production/king-s-defold-game-engine-is-now-available-for-free>
- Heres why King gave away its 2D mobile game engine Defold, VentureBeat: <https://venturebeat.com/business/heres-why-king-gave-away-its-2d-mobile-game-engine-defold/>
- Vi kollar in spelmotorn Defold, Gamereactor Sverige: <https://www.gamereactor.se/vi-kollar-in-spelmotorn-defold-479963/>
- Is It Time to Leave Open Source Behind?, Builtin.com: <https://builtin.com/software-engineering-perspectives/ethical-source>
- 【特別企画】Kingがゲームエンジン「DEFOLD」を無償公開するワケ 2Dにフォーカスしたゲームエンジンを開発者向けにブリーフィング, GAME Watch: <http://game.watch.impress.co.jp/docs/news/1055032.html>
- ［GDC 2016］「キャンディークラッシュ」のKingが公開した完全無料のゲームエンジン「Defold」とは？, 4Gamer.net: <https://www.4gamer.net/games/032/G003263/20160317081/>
- 『キャンディークラッシュ』のKingが提供する2D開発特化ゲームエンジン"Defold"とは？, ファミ通App: <https://app.famitsu.com/20170411_1019185/>

---
Text from Wikipedia, "Defold", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388599144), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
