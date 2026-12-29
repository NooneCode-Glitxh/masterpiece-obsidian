---
type: engine
words: 558
sources: 36
source: "https://en.wikipedia.org/w/index.php?oldid=1388579334"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Amazon Lumberyard"
---

# Amazon Lumberyard

**Amazon Lumberyard** is a now-superseded freeware cross-platform [[Game engine|game engine]] developed by Amazon and based on [[CryEngine]] (initially released in 2002), which was licensed from [[Crytek]] in 2015.

In July 2021, Amazon and the Linux Foundation announced that parts of the engine would be used to create a new open source game engine called [[Open 3D Engine]], which would replace it. A new Open 3D Foundation, run by the Linux Foundation, will manage the new engine, which will be licensed under the open source Apache 2.0 license. The new engine is reportedly partially based on Lumberyard but with many parts rewritten, and is considered a new engine.

## Features

The Lumberyard engine features integration with Amazon Web Services to allow developers to build or host their games on Amazon's servers, as well as support for livestreaming via [[Twitch (service)|Twitch]]. Additionally, the engine includes Twitch ChatPlay, allowing viewers of the Twitch stream to influence the game through the associated chat, a method of play inspired by the *Twitch Plays Pokémon* phenomenon.

The source code is available to end users with limitations: Users may not publicly release the Lumberyard engine source code or use it to release their own game engine.

## History

Lumberyard launched on February 9, 2016, alongside GameLift, a fee-based managed service for deploying and hosting multiplayer games, intended to allow developers the easy development of games that attract "large and vibrant communities of fans."

, the software is currently in beta status and can be used to build games for Microsoft Windows, PlayStation 4, and Xbox One, with limited support for iOS and Android and support for macOS being planned for future releases. Virtual reality integration was added in Beta 1.3, allowing developers to build games supporting devices like Oculus Rift and HTC Vive.

The audio solution Audiokinetic Wwise, which is used in many popular games, was added in Beta 1.0, released in February 2016.

On March 14, 2016, Lumberyard received its first update, which included support for mobile devices such as A8-powered iOS devices and Nvidia Shield, an FBX importer, and integration with Allegorithmic's texturing software Substance.

On August 16, 2017, the engine's source code was released under a source-available arrangement on GitHub, but remained under a proprietary license.

On July 6, 2021, Amazon announced it was partnering with the Linux Foundation to form the Open 3D Foundation and would be releasing a new version of Lumberyard, rebranded as [[Open 3D Engine]] (O3DE), under the Apache-2.0 open source license.

## Adoption

Despite being based on the architecture of Crytek's CryEngine, the engine has been developed to use many of its own custom-developed systems, some of which are in a preview mode. A few of these systems include the Component Entity System, Fur [[Shader]], Modular Gems (which allows developers to either create their own assets or add existing assets to their games), and the Script Canvas.

A heavily modified version of Lumberyard called StarEngine is used for the development of *[[Star Citizen]]* and its single player spin-off *[[Star Citizen|Squadron 42]]*. The game was originally developed on [[CryEngine|CryEngine 3]] before switching to Lumberyard in December 2016. According to creative director Chris Roberts, the decision to switch to Lumberyard was based on its online services such as deep back-end cloud integration on Amazon Web Services and its social component with live-streaming platform [[Twitch (service)|Twitch]].

## See also

- Amazon Games
- [[CryEngine]]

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

- Announcing Amazon Lumberyard 1.28, Amazon.com: <https://aws.amazon.com/blogs/gametech/announcing-lumberyard-beta-1-28/>
- Lumberyard Details, Amazon.com: <https://aws.amazon.com/lumberyard/details/>
- Lua Scripting - Lumberyard, Amazon: <http://docs.aws.amazon.com/lumberyard/latest/developerguide/lua-scripting-intro.html>
- Amazon launches free triple-A Lumberyard engine, PC Gamer: <http://www.pcgamer.com/amazon-launches-free-triple-a-lumberyard-engine/>
- Amazon and Crytek Agree to Licensing Deal Worth $50-$70 Million - Report, GameSpot: <http://www.gamespot.com/articles/amazon-and-crytek-agree-to-licensing-deal-worth-50/1100-6426438/>
- Inside Amazons decision to make a video game engine, VentureBeat: <https://gamesbeat.com/inside-amazons-decision-to-make-a-video-game-engine/>
- Linux Foundation to Form New Open 3D Foundation, Linux Foundation: <https://linuxfoundation.org/press-release/linux-foundation-to-form-new-open-3d-foundation/>
- Built for Builders: The Story of AWS and Open 3D Engine – Developer Preview, Amazon Web Services: <https://aws.amazon.com/blogs/gametech/open-3d-engine/>
- Amazon rolls out Lumberyard, an entirely free game development engine, Polygon (website): <http://www.polygon.com/2016/2/9/10949002/amazon-lumberyard-free-games-engine/>
- Amazon rolls out Lumberyard, an entirely free game development engine, Polygon (website): <http://www.polygon.com/2016/2/9/10949002/amazon-lumberyard-free-games-engine>
- Amazon Lumberyard FAQ, Amazon Web Services, Inc.: <https://aws.amazon.com/lumberyard/faq/>
- Amazon launches new, free, high-quality game engine: Lumberyard, Gamasutra: <https://www.gamedeveloper.com/business/amazon-launches-new-free-high-quality-game-engine-lumberyard>

---
Text from Wikipedia, "Amazon Lumberyard", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388579334), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
