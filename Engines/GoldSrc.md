---
type: engine
words: 766
sources: 30
source: "https://en.wikipedia.org/w/index.php?oldid=1388970252"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-01
made: build.py
aliases:
  - "GoldSrc"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/46/Half-Life_Lambda.svg/500px-Half-Life_Lambda.svg.png"
---

# GoldSrc

![GoldSrc|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/46/Half-Life_Lambda.svg/500px-Half-Life_Lambda.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Half-Life_Lambda.svg)*

**GoldSrc** (pronounced "gold source", formerly the ***Half-Life* Engine**) is a proprietary [[Game engine|game engine]] developed by [[Valve Corporation|Valve]]. At its core, GoldSrc is a heavily modified version of [[Id Software|id Software]]'s [[Quake engine|*Quake* engine]]. It made its debut in 1998 with *[[Half-Life (video game)|Half-Life]]* and powered future games developed by or with oversight from Valve, including *Half-Life* [[Expansion pack|expansions]], *[[Day of Defeat]]* and games in the *Counter-Strike* series. GoldSrc was succeeded by the [[Source (game engine)|Source engine]] with the releases of *[[Half-Life - Source|Half-Life: Source]]*, *[[Half-Life 2]]*, and *[[Counter-Strike - Source|Counter-Strike: Source]]* in 2004.

## Development

The basis of GoldSrc is the engine used in the video game *[[Quake (video game)|Quake]]*, albeit with heavy modification by Valve. While the engine served as the basis for GoldSrc, Gabe Newell said that a majority of the code used in the engine was created by Valve. GoldSrc's artificial intelligence systems, for example, were essentially made from scratch. The engine also uses some code from other games in the [[Quake (series)|*Quake* series]], including *[[QuakeWorld]]* and *[[Quake II]].*

In 1997, Valve hired Ben Morris and acquired Worldcraft, a tool for creating custom *Quake* maps. The tool was renamed Valve Hammer Editor and became the official mapping tool for GoldSrc. The engine supports [[Skeletal animation|skeletal animation]], which allowed for more realistic body kinematics and facial expression animations than most other engines at the time of release.

The GoldSrc engine initially had no real name and was simply called the *Half-Life* engine. When the need arose for Valve to work on the engine without risking introducing bugs into *Half-Life*'s codebase, Valve forked the code, creating two main engine branches: one gold master branch, "GoldSrc", and the other "Src". Internally, any games using the original branch were referred to as "Goldsource" to differentiate it from the second branch, while the "Src" branch evolved into the [[Source (game engine)|Source]] engine.

Valve released versions of the GoldSrc engine for OS X and Linux in 2013, eventually porting all of their first-party games using the engine to the platforms by the end of the year.

## History

### *Half-Life* series

*[[Half-Life (video game)|Half-Life]]* was Valve's debut title and the first to use GoldSrc. It received critical acclaim, winning over fifty PC Game of the Year awards. The game was followed up with two expansions, *[[Half-Life - Opposing Force|Half-Life: Opposing Force]]* and *[[Half-Life - Blue Shift|Half-Life: Blue Shift]]*, both of which ran GoldSrc and were developed by [[Gearbox Software]]. *[[Half-Life - Decay|Half-Life: Decay]]*, an expansion pack for *Half-Life* only released on PlayStation 2, was released in 2001 alongside *Half-Life* debut on the platform. Unlike other games in the series, it never received an official version for Windows, however an unofficial version of the game was released by independent developers in 2008. *Half-Life: Decay* was the final iteration in the *Half-Life* series to run on GoldSrc, with all future entries in the series using the [[Source (game engine)|Source]] and [[Source 2]] engines.

### Other Valve games

Valve developed several games using the GoldSrc engine, many of which were based on original user-made modifications. Valve's *[[Team Fortress Classic]]*, released in 1999, was developed primarily by two of the developers of the *[[Quake (video game)|Quake]]* mod *[[Team Fortress]]*. *[[Counter-Strike]]* and *[[Day of Defeat]]* were also originally *Half-Life* modifications that Valve purchased the rights to and re-released as standalone titles. *Counter-Strike* evolved into its own series with the debut of the Japanese arcade game *[[Counter-Strike Neo]]* in 2003 and Valve's own follow-up in 2004, *[[Counter-Strike - Condition Zero|Counter-Strike: Condition Zero]]*, both of which run on the GoldSrc engine. Although Valve's further installments in the series starting with *[[Counter-Strike - Source|Counter-Strike: Source]]* use the newer Source engine instead, *[[Counter-Strike Online]]* and *[[Counter-Strike Nexon - Zombies|Counter-Strike Nexon]]*, two spinoff titles released by [[Nexon]] in 2008 and 2014 respectively, use GoldSrc as their basis.

### Third-party games and modifications

The GoldSrc engine was also used for a variety of third-party games and modifications not directly developed by Valve. [[Rewolf Software]] used the engine for the game *[[Gunman Chronicles]]* in 2000, and the PC version of *[[James Bond 007 - Nightfire|James Bond 007: Nightfire]]* was developed by Gearbox Software using a modified version of GoldSrc in 2002.

Unofficial, community-made modifications of GoldSrc have also been produced. Notable games include *Natural Selection*, *[[Cry of Fear]]* and *[[Sven Co-op]]*, with Valve's *Team Fortress Classic*, *Counter-Strike*, and *Day of Defeat* all being based on GoldSrc mods of the same names. *Sven Co-op* have since been released for free as a standalone game on [[Steam (service)|Steam]], which use a licensed derivative of the engine with their own customizations.

The Xash3D project and forks use [[Quake engine]] source code in part, as well as the *Half-Life* SDK, to recreate GoldSrc and run its various mods on different platforms. The FreeHL and FreeCS ports also utilize *[[QuakeWorld]]* code as well as clean-room reverse engineering.

## Games using GoldSrc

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

- Half-Lifes Code Basis, Valve Editing Resource Collective: <http://collective.valve-erc.com/index.php?go=q1_or_q2>
- Half Life: Interview With Gabe Newell, GameSpot UK: <http://extra.gamespot.co.uk/pc.gamespot/features/halflife_uk/02.html>
- Valve Press Release, Valve: <http://www.bluesnews.com/pressreleases/WC16release.doc>
- Modeling and Animating for Half-Life (Interactive Graphics Lecture 22 notes, Professor Denis Zorn), NYU Math Dept: <https://mrl.nyu.edu/~dzorin/ig04/lecture22/modeling.pdf>
- Talk:Erik Johnson, Valve Developer Community: <http://developer.valvesoftware.com/w/index.php?title=User_talk:Erik_Johnson&oldid=10088#GoldSource>
- Counter-Strike 1.6 Beta released, Valve Corporation: <http://steamcommunity.com/games/10/announcements/detail/1010199179645672708>
- Valve releases original Half-Life for Mac and Linux, Polygon (website): <http://www.polygon.com/2013/1/25/3915810/valve-releases-original-half-life-for-mac-and-linux>
- Awards and Honors, Valve Corporation: <http://www.valvesoftware.com/awards.html>
- Half-Life Expands, IGN: <http://pc.ign.com/articles/067/067720p1.html>
- DC Half-Life Includes Blue Shift, GameSpot: <http://www.gamespot.com/dreamcast/action/halflife/news.html?sid=2621501>
- Half-Life Preview, IGN: <http://ps2.ign.com/articles/135/135631p1.html>
- Half-Life: Decay - Valve Developer Community, Valve Software: <https://developer.valvesoftware.com/wiki/Decay>

---
Text from Wikipedia, "GoldSrc", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388970252), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
