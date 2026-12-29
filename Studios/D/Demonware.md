---
type: studio
words: 164
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1359676495"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-16
made: build.py
aliases:
  - "Demonware"
---

# Demonware

**Demonware, Inc.** is an Irish software development company and a subsidiary of [[Activision]], a video game division of Activision Blizzard. Demonware's products enable games publishers to outsource their networking requirements, allowing them to concentrate on playability. The organisation has its headquarters in Dublin, Ireland; and offices in Vancouver, Canada; Los Angeles, US; and Shanghai, China.

## History

Demonware was founded in 2003 by Dylan Collins and Sean Blanchfield. In May 2007, the organisation was purchased by [[Activision]]. During the acquisition, Activision offered long-term contracts to the management team and employees of Demonware.

## Products

Primary products developed by Demonware include the "Demonware State Engine" and "Matchmaking+". The State Engine is a high-performance state synchronization C++ programming framework that eliminates the need to reinvent [[Ideas/N/Netcode|netcode]] in multiplayer games. Matchmaking+ provides services for multiplayer games such as matchmaking, user profiling, and gaming statistics. Demonware's main product, which is used for multiplayer in the *Call of Duty* franchise (among other games) is programmed in Erlang and Python.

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

- Game Developers Ireland – Irish Game Development Community, Gamedevelopers.ie: <http://www.gamedevelopers.ie/features/viewfeature.php?article=130>
- Activision confirms Demonware acquisition | GamesIndustry International, Gamesindustry.biz: <http://www.gamesindustry.biz/articles/activision-confirms-demonware-acquisition>
- Activision buys DemonWare, claims Irish paper, Engadget: <https://www.engadget.com/2007-02-20-activision-buys-demonware-claims-irish-paper.html?guccounter=1&guce_referrer=aHR0cHM6Ly90aGVtYXRoZXJncm91cGxsYy5jb20v&guce_referrer_sig=AQAAADqp58VmPIIraZ_Ydwz0A5ACnYkQ7fhgHpgtKkYkhvHMlGm8bUpRjyTP8fFXxCHDGmRWFdq8TBh1iMULofgFgQnf0KIQQCcM35hnBaEbsI7NnnxQ7ZUd4tLWsXl2WiUysMIVfs1SZ2pUp0WVm8Fxr7cAUAA4Hu_D1rWQI5gN5EFN>
- Erlang and First-Person Shooters, erlang-factory.com: <http://www.erlang-factory.com/upload/presentations/395/ErlangandFirst-PersonShooters.pdf>
- Python at Demonware, python.ie: <http://vimeo.com/31781454>

---
Text from Wikipedia, "Demonware", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1359676495), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
