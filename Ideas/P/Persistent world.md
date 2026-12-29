---
type: idea
words: 745
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1393321845"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-26
made: build.py
aliases:
  - "Persistent world"
---

# Persistent world

A **persistent world**, or **persistent-state world** (**PSW**), is a [[Virtual world|virtual world]] which, by the definition given by Richard Bartle, "continues to exist and develop internally even when there are no people interacting with it". The first virtual worlds were text-based and often called [[Multi-user dungeon|MUD]]s, but the term is frequently used in relation to [[Massively multiplayer online role-playing game|massively multiplayer online role-playing game]]s (MMORPGs) and pervasive games. Examples of persistent worlds that exist in video games include *Battle Dawn*, *EVE Online*, and *Realms of Trinity*.

A persistent world can be achieved by developing and maintaining a single or dynamic instance state of the game world that is shared and viewed by all players around the clock. The persistence of a world can be subdivided into "game persistence", "world persistence" and "data persistence". Data persistence ensures that any world data is not lost in the event of computer system failure. World persistence means the world continues to exist and is available to players when they want to access it. Game persistence refers to the persistence of game events within the world (a *Groundhog Day* [[Multi-user dungeon|MUD]] is a virtual world where the entire (game) world is reset periodically). When referring to a "persistent world", world and game persistence are sometimes used interchangeably. The persistence criterion is the trait that separates virtual worlds from other types of video games.

## Pervasive games

The real world is persistent. The game world of a pervasive game takes place in the real world and so pervasive games are also persistent. In other words, pervasive games share the persistence trait with virtual worlds. An example of a pervasive game that makes heavy use of a virtual world is *Can You See Me Now?*, where street runners exist in a virtual world while simultaneously running around the real physical world; the game was persistent during play, as well as the virtual world.

## Simulated persistence

To give the illusion that the game world is always available, persistence can be simulated. This can be achieved by scheduling when players are allowed to play, around times when the world is offline, or as in the *Animal Crossing* series, having the game generate events that could have happened during the period of inactivity. Aside from virtual worlds, the simulation of a persistent world is also possible in single player games. In *[[Noctis (video game)|Noctis]]*, players are advised to turn off the game while refueling because it takes so long. In addition, if a player who has landed on a planet stops playing and then after a while resumes, he or she can see visible changes in the sea level or the daytime/nighttime cycle.

A form of simulated persistence referred to as "pseudo-persistence" has been used in both video games and pervasive games. Pseudo-persistence means making relevant world data available when the relevant players reconnect to the world instance. In a [[Mobile game|mobile game]], a virtual world might exist on a distributed collection of mobile devices. If a player reconnects to a device they previously connected to, they find that their relevant world data is still present. In the video game *[[Destiny (video game)|Destiny]]*, a World Server provides the persistent world data for the game instances (called "bubbles"), which are created on demand as a number of players are matched to play the game together.. The term 'persistent world' is frequently used by players of *[[Neverwinter Nights (2002 video game)|Neverwinter Nights]]* (2002) and *[[Neverwinter Nights 2]]* (2006) to refer to MMORPG-like online environments created using the toolkit.

## First virtual worlds

The first multi-player game to demonstrate on-line persistence was the text-based [[MUD1]] written in 1978 by Rob Trubshaw and Richard Bartle. Initially only available for a few hours in off-peak time at Essex University, UK, it featured a world reset every 105 minutes. Nevertheless, it persisted independent of players logging in for the time it was running. The subsequent decade saw many [[Virtual world|on-line worlds]] clone this template, but all featured variations on timed resets and reboots or did not allow players to retain objects within the game other than running point totals such as treasure or experience points as a marker of progress.

*[[Avalon - The Legend Lives|Avalon: The Legend Lives]]* can be considered the first game to introduce a **true persistent state** world in 1989. Avalon pioneered the ability for items to be retained by the player whilst offline while the Avalon realm at large continued 24/7 with only a morning backup to mark the world pausing briefly. It is currently the longest running online virtual world.

## See also

- Instance dungeon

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

- The Game Archaeologist: The persistent worlds of Neverwinter Nights 1 & 2, Engadget: <https://www.engadget.com/2014-05-24-the-game-archaeologist-the-persistent-worlds-of-neverwinter-nig.html>
- Toward a Definition of "Virtual Worlds": <https://journals.tdl.org/jvwr/article/view/283>
- Legacy Reviews of MUA and MUDS: <http://mud.co.uk/richard/imucg4.htm>

---
Text from Wikipedia, "Persistent world", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1393321845), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
