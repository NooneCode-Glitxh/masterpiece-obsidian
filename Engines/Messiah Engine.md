---
type: engine
words: 237
sources: 11
source: "https://en.wikipedia.org/w/index.php?oldid=1388603120"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-29
made: build.py
aliases:
  - "Messiah Engine"
---

# Messiah Engine

**Messiah Engine** is an in-house [[Game engine|game engine]] developed by NetEase. It supports multiple platforms including iOS, Android, and PC, with a focus on mobile games.

## History

Development of Messiah Engine began in 2007. It was first introduced in 2010, with its first game released in 2013. Zhao Yukun, head of the engine's development, said he was inspired by Edwin Catmull, who developed the Stochastic Sampling algorithm initially used by Pixar RenderMan. The first demo was shown to NetEase founder Ding Lei on an iPad mini 2. The engine now supports multiple platforms: iOS, macOS, Android, PC, PS4/PS5, Switch, and Xbox. NetEase demonstrated the engine at E3 2016 along with its game *Tianxia*. It has received more than 20 patents.

As of July 2021, the engine has been used to develop 10 games, including *[[Diablo Immortal]]* and *[[Where Winds Meet]]*, as well as many mobile games such as *Knives Out*, *Eternal Arena*, *A Dream of Jianghu*, *The Legend of Glory*, *[[Ace Racer]]*, and *Tank Company*.

## Features

A major focus of Messiah Engine is efficiently taking advantage of multiple processors. Besides general rendering, physics, and UI threads, Messiah Engine attempts to break down jobs even further into "execution slices," with a queue to manage task dependencies. To support multiple platforms, Messiah Engine uses a hardware abstraction layer composed of three layers: algorithm, translation, and device driver.

The engine supports physically based rendering and real time [[Global illumination|global illumination]].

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

- Tank Company Official Website, www.tankcompany.game: <https://www.tankcompany.game/news/en/official/20211208/35538_990783.html>
- Tank Company Official Website, www.tankcompany.game: <https://www.tankcompany.game/news/en/official/20220303/35538_1005142.html>
- Tian Xia: The Next Generation 3D MMORPG Mobile Game, IGN: <https://www.ign.com/articles/2016/06/24/tian-xia-the-next-generation-3d-mmorpg-mobile-game>
- Diablo Immortal Detailed by Developer NetEase, GameRevolution: <https://www.gamerevolution.com/news/453207-diablo-immortal-detail-netease>
- 网易自研引擎首席专家：每半年一次系统重构，这8年我们是怎么过的？, 小米游戏中心: <https://game.xiaomi.com/viewpoint/1401739964_1652427139950_100>
- 网易游戏：深耕156年研发引擎 自主打造国产技术“底座”, tech.chinadaily.com.cn: <https://tech.chinadaily.com.cn/a/202211/01/WS6360d847a310817f312f3fa6.html>
- Interview: Diablo Immortal lead designer Wyatt Cheng details whats next for the hotly-anticipated MMO, Android Police: <https://www.androidpolice.com/2021/02/24/interview-diablo-immortal-lead-designer-wyatt-cheng-details-whats-next-for-the-hotly-anticipated-mmo/>
- 《燕云十六声》PC公测开启：4K高清画面欣赏 _ 游民星空 GamerSky.com, gamersky.com: <https://www.gamersky.com/news/202412/1864718.shtml>
- 《格罗里亚传奇》制作人：Messiah引擎业内顶尖_九游iOS专区, ios.9game.cn: <https://ios.9game.cn/news/1045757.html>
- Tianxia - NetEase looking to mobile MMORPG for global expansion, MMO Culture: <https://mmoculture.com/2016/06/tianxia-netease-looking-to-mobile-mmorpg-for-global-expansion/>
- 网易自研游戏引擎Messiah开发，《天下》手游将参展美国E3, sohu.com: <https://www.sohu.com/a/82632082_204728>

---
Text from Wikipedia, "Messiah Engine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388603120), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
