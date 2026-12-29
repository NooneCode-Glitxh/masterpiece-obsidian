---
type: engine
words: 212
sources: 9
source: "https://en.wikipedia.org/w/index.php?oldid=1388549808"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Vassal (game engine)"
---

# Vassal (game engine)

The **Vassal Engine** is a [[Game engine|game engine]] for building and playing online adaptations of board games, tabletop games and card games. It allows users to play in real time over a live Internet connection, and also by email (PbeM). It runs on all platforms, and is free, open-source software. For example, there is a Star Wars Miniatures module, where players can play with up to three others in a digital replica of the table-top game.

It is written in Java and the source code is available from GitHub under the LGPL open source license.

## History

Vassal began as an application for playing *Advanced Squad Leader*. This program was named VASL, an acronym for "Virtual Advanced Squad Leader." In 2002, this was expanded into a generic board game engine now called Vassal, with VASL being changed into just one out of many modules for Vassal.

## Available modules

Vassal modules exist for over 3400 games.

## Copyright and licensing

In September 2008, Games Workshop issued a cease-and-desist order regarding the Vassal module for Warhammer 40K to Tim Davis, its maintainer at that time. The module is still played.

Games Workshop has also issued a cease-and-desist order regarding *Space Hulk*.

## Similar projects

Similar engines for making board games include ZunTzu and Boardgame.io.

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

- Line of Attack: Your monthly guide to hard-core wargaming, Ziff Davis Media: <https://archive.org/details/games-for-windows-2-jan.-2007/Games%20for%20Windows%20August%202007/page/92/mode/2up>
- Exploring the Vassal Engine for Online Boardgaming and Wargaming: <https://www.youtube.com/watch?v=GwQX1IKNQ-A>
- Official Vassal Website: <https://vassalengine.org/>
- The Master and His Vassal: <http://iltredicesimocavaliere.wordpress.com/info/the-master-and-his-vassal-in-english/>
- About Vassal, Vassalengine.org: <https://vassalengine.org/about.html>
- Module Library - Vassal, Vassalengine.org: <https://vassalengine.org/library/projects>
- GW V40k Legal Action: <http://i250.photobucket.com/albums/gg246/Dezartfox/scan0001copy-1.jpg>
- ZunTzu - the Online Boardgaming Platform: <http://www.zuntzu.com/>
- Boardgame.io - Open-Source Game Engine for Turn-Based Games: <http://boardgame.io/>

---
Text from Wikipedia, "Vassal (game engine)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388549808), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
