---
type: engine
words: 664
sources: 48
source: "https://en.wikipedia.org/w/index.php?oldid=1388793393"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-30
made: build.py
aliases:
  - "RE Engine"
---

# RE Engine

**RE Engine**, also known as **Reach for the Moon Engine**, is a proprietary video game engine created by [[Capcom]]. It was designed as a successor to [[MT Framework]] in the mid-2010s during the development of *[[Resident Evil 7 - Biohazard|Resident Evil 7: Biohazard]]*. The engine would subsequently be used to develop its sequels *[[Resident Evil Village]]* and *[[Resident Evil Requiem|Requiem]]*, in addition to the remakes of *[[Resident Evil 2 (2019 video game)|Resident Evil 2]]*, *[[Resident Evil 3 (2020 video game)|Resident Evil 3]]*, *[[Resident Evil 4 (2023 video game)|Resident Evil 4]]* and the upcoming *[[Resident Evil Veronica]]*. It has also been used in Capcom's *[[Devil May Cry 5]]*, *[[Monster Hunter Rise]]*, *[[Street Fighter 6]]*, *[[Dragon's Dogma 2]]*, *[[Monster Hunter Wilds]], and [[Pragmata]]*.

## History

Capcom originally intended to follow up MT Framework with the engine Panta Rhei, with development starting in 2011; it was abandoned due to [[Development hell|development hell]] of the unreleased PlayStation 4 game *[[Deep Down (video game)|Deep Down]]*, for which it was to serve as a showcase.

RE Engine was created in 2014, during the beginning of the development of *Resident Evil 7*. The engine was originally designed with the game's linear nature in mind and was created to make game development more efficient. The reason the team did not choose a third-party engine was that "a highly generic engine developed by another company would not be appropriate" for a game like *Resident Evil 7*. MT Framework was not used for the project due to its slower development tools. Jun Takeuchi, the head of Capcom's Division 1 stated "we had to rethink the way we make games. In order to carry out asset-based (graphic and 3D model elements) development, which is globally the mainstream, we began developing our new RE Engine".

Since its introduction, RE Engine has been used as the primary game engine across all Capcom titles. No single game or franchise drives the direction of the engine, according to *Monster Hunter* producer Ryozo Tsujimoto, and instead all studios contribute towards its improvement. This approach has avoided the pitfalls that other developers have had dealing with the demand to use a singular engine tuned for a specific game to be used across all games, such as at [[Electronic Arts]].

When discussing *Monster Hunter Rise*, Yasunori Ichinose, the game's director, discussed porting RE Engine to the Nintendo Switch, and said "a lot of background technical engineering work need[ed] to be done just to achieve targeting a new hardware platform", and mentioned the challenge of creating the large maps the team wanted while trying to maintain the game's graphical quality. Capcom personally requested that Nintendo would increase the Switch's on-board RAM from the previously planned 2GB to the finalized 4GB capacity, so it would be potent for developing games on the platform using RE Engine such as *Rise*.

In October 2023, Capcom unveiled "Codename REX" (RE neXt ENGINE), their next-generation game engine, during a 22-minute developer-focused presentation. Acknowledging limitations in the current RE Engine, the new engine upgrade will involve incrementally integrating RE+X technology into the existing RE Engine, elevating it to next-generation capabilities. At an October 2026 presentation, Capcom programmer Satoshi Ishida said they were working to incorporate AI into the workflow process of REX, as they had found "successfully integrating AI technology into development workflows has become an essential condition for streamlining future development". Capcom previously stated that they will only use AI for such development workflow, and will not use AI-generated assets within games.

## Features

RE Engine features various improvements over [[MT Framework]], including new anti-aliasing and [[Volumetric lighting|volumetric lighting]] features. The engine also allows developers to use photogrammetry to create higher quality assets. It also includes improved VR support over its predecessor, allowing it to hit high framerates necessary to avoid motion sickness. It also includes tools to make animation faster, such as modular rigging, motion matching, procedural animation and motion retargeting. RE Engine also has various new physics simulation options which allow for more realistic debris.

The RE Engine uses C# for game logic and scripting, which runs on a proprietary process virtual machine (PVM) developed by Capcom known as REVM.

## Games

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

- Capcoms RE Engine Doesnt Stand For "Resident Evil", Its "Reach For The Moon Engine", TheGamer: <https://www.thegamer.com/capcoms-re-engine-reach-for-the-moon/>
- Capcom Says RE Engine Will Power Its Next-Gen Game Development, Numerous Titles Already in the Works, USgamer: <https://www.usgamer.net/articles/re-engine-capcom-next-gen-development-resident-evil-devil-may-cry>
- CAPCOM, CAPCOM IR: <http://www.capcom.co.jp/ir/english/interview/2016/vol03/>
- Yes, Monster Hunter Rise Is Running On Capcoms RE Engine, Nintendo Life: <https://www.nintendolife.com/news/2020/09/yes_monster_hunter_rise_is_running_on_capcoms_re_engine>
- Capcom Will Continue To Use The Same Engine That Powered Devil May Cry 5 And Resident Evil 2, Game Informer: <https://www.gameinformer.com/2019/05/20/capcom-will-continue-to-use-the-same-engine-that-powered-devil-may-cry-5-and-resident>
- Foundation for game creation at Capcom: "Panta Rhei" development engine for next-gen consoles and the potential it holds, Developer Interviews 2013 (Capcom): <http://www.capcom.co.jp/ir/english/interview/2013/vol03/>
- Capcom reveals Deep Down, built in engine designed for PS4, Polygon (website): <http://www.polygon.com/2013/2/20/4011046/deep-down-ps4-capcom>
- How Is Capcoms RE Engine So Versatile?, Game Informer: <https://www.gameinformer.com/2023/07/03/how-is-capcoms-re-engine-so-versatile>
- CAPCOM INTEGRATED REPORT 2016: <https://www.capcom.co.jp/ir/english/data/pdf/annual/2016/annual_2016_01.pdf>
- Capcoms close communication culture is key to sustainability, say Monster Hunter Wilds devs, www.gamedeveloper.com: <https://www.gamedeveloper.com/production/capcom-s-close-communication-is-key-to-its-sustainability-say-monster-hunter-wilds-devs>
- Monster Hunter Rise looks like itll be the best of both worlds, Eurogamer: <https://www.eurogamer.net/articles/2020-10-06-monster-hunter-rise-looks-like-itll-be-the-best-of-both-worlds>
- More talk of Nintendo improving Switchs memory and Capcom targeting RE Engine for Switch, Nintendo Everything: <https://nintendoeverything.com/more-talk-of-nintendo-improving-switchs-memory-and-capcom-targeting-re-engine-for-switch/>

---
Text from Wikipedia, "RE Engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388793393), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
