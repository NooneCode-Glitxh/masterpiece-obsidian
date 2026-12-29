---
type: engine
words: 412
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1388557958"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "HeroEngine"
---

# HeroEngine

**HeroEngine** is a [[Game engine|3D game engine]] and server technology platform originally developed by Simutronics Corporation specifically for building [[Massively multiplayer online game|MMO]]-style games. At first developed for the company's own game *Hero's Journey*, the engine won multiple awards at tradeshows, and has since been licensed by other companies such as [[BioWare|BioWare Austin]] (which used it for *[[Star Wars - The Old Republic|Star Wars: The Old Republic]]*).

On 12 June 2010, Idea Fabrik announced that it had purchased the HeroEngine, as well as hired staff that was associated with its development and support.

## Features

The engine has online creation. For example, one developer can be creating a house and the entities inside, while another works on the landscaping and terrain around it. Each sees the other's work in real time.

The simulation and rendering processes of the engine are currently run on a single-thread. However, it is planned for there to be a multi-threaded release, but the publish date has not yet been determined.

Development times vary between games. *Faxion Online* took 18 months to complete, and *Star Wars: The Old Republic* took over five years.

### Integration with other technologies

HeroBlade contains integrated features such as custom scripting and collaborative project management, which allow developers to make notes directly onto the in-game levels for others to see. These notes can be attached to tasks to signal other developers that something specific needs to be worked on. HeroEngine also works with technology from third-party vendors, such as [[FMOD]], PhysX, SpeedTree, Wwise, Scaleform, and Vivox, as well as having plugins for 3D Studio Max and Maya.

## HeroCloud

HeroCloud was a version of HeroEngine that was available for $99 per year, under the license that they received 30% the money sales of any game made with it. It included everything that a license to the HeroEngine had, except for access to the source code.

## Awards

- Finalist for "Best Engine" from *Game Developer magazine* in 2006.

## Funding Issues

The company chairman of Idea Fabrik announced on 6 November 2015 that they were having funding issues related to an unnamed 3rd party, which could cause downtime on their HeroEngine and HeroCloud services. He stated that they were attempting to resolve and were "currently in negotiations to secure [their] funding for the present and the future."

## Games developed using HeroEngine

- *[[Star Wars - The Old Republic|Star Wars: The Old Republic]]* (2011–present) - [[BioWare|BioWare Austin]](2011–2023), Broadsword Online Games (2023–present)
- *[[The Elder Scrolls Online]]* (used for development)
- *Magic To Master* (used for closed beta)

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

- Star Wars: The Old Republic: Updates from Around the Web: <http://www.mmorpg.com/gamelist.cfm/game/367/feature/2355/Updates-from-Around-the-Web>
- Idea Fabrik PLC press release, Idea Fabrik PLC: <http://ideafabrik.com/2010/06/idea-fabrik-plc-purchases-heroengine-technologies/>
- Preview: Heros Journey & HeroEngine, WarCry Network: <http://www.warcry.com/articles/view/previews/3403-Preview-Hero-s-Journey-HeroEngine>
- In the current release, simulation and rendering run on a single shared core, Official forum: <http://community.heroengine.com/forums/index.php?topic=889.msg4155#msg4155>
- HE-Cooper Administrator, Official forum: <http://community.heroengine.com/forums/index.php/topic,454.0.html>
- The official HeroEngine webpages feature page: <http://www.heroengine.com/features.asp>
- The official HeroEngine webpages management tools page.: <http://www.heroengine.com/management.asp>
- Licensing Options, www.heroengine.com: <http://www.heroengine.com/heroengine/licensing-options/>
- Front Line Awards, Game Developer (magazine): <http://www.gdmag.com/frontlineawards/fla_2006.htm>
- Login, community.heroengine.com: <https://community.heroengine.com/forums/index.php?topic=6050.0>
- Simutronics HeroEngine Gets Three Licensees, Gamasutra: <http://www.gamasutra.com/php-bin/news_index.php?story=13088>
- Why The Elder Scrolls Online Isnt Using HeroEngine, Game Informer: <https://www.gameinformer.com/b/features/archive/2012/05/25/why-the-elder-scrolls-online-isn-39-t-using-heroengine.aspx>

---
Text from Wikipedia, "HeroEngine", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388557958), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
