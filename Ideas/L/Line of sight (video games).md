---
type: idea
words: 425
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1387414471"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-23
made: build.py
aliases:
  - "Line of sight (video games)"
---

# Line of sight (video games)

**Line of sight**, sometimes written **line-of-sight** or abbreviated to **LoS**, is the visibility (that is, who can see what) on the playing field in wargames and some role-playing games (RPGs). Many abilities can only be used on entities within a character's line of sight.

In some games, miniature figures are used to determine line of sight. Many wargames use counters to represent units and determine line of sight. A common technique is to hold a length of thread between two counters. If the thread, held straight, doesn't encounter any obstacles, the line of sight is valid.

The first computer game to implement line of sight graphics was *[[Dungeon (video game)|Dungeon]]*, which was played on a PDP-10 mainframe computer (1975).

## Examples

A tank behind a tall hill would not be able to see an enemy tank on the other side of the hill. Therefore, the first tank does not have a line of sight to the enemy tank. Conversely, a squad of soldiers atop the hill may be able to see both tanks, though the tanks may not be able to see them (since the tank's upward line of sight is limited).

In an RPG, players may not see doors, objects or monsters located around the corner in a [[Dungeon crawl|dungeon]].

Line of sight is crucial to many types of video games, including, but not limited to, [[First-person shooter|first-person shooter]]s, strategy games, [[Stealth game|stealth game]]s, and [[Role-playing video game|role-playing video game]]s. In simplistic games with a top-down perspective, such as [[Roguelike|roguelike]]s, Bresenham's line algorithm can be used to determine line of sight. In first person games such as battlefield and flight simulators an implicit min/max kd-tree may be used to efficiently evaluate terrain line of sight queries.

In some live action role-playing games, such as NERO International, the line of sight is used as the duration for some spells and abilities. For example, a *paralyze* spell only lasts as long as the target remains within line of sight of the spell's caster.

On the other hand, line of sight can be used offensively, like luring a player behind a pillar in order to set a trap - his teammate, being out of line of sight, won't be able to help out until he gets in LoS, which in turn takes time. This time is usually the key moment to strike and go for a kill, if said player falls in said trap.

A 2D visibility algorithm can be found within the open source StraightEdge library. It analyses 2D occluding bodies and determines the visible areas from a given point using ray tracing.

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

- StraightEdge, a 2D polygon library for games: <https://code.google.com/p/straightedge/wiki/HowItWorks_FieldOfVision>

---
Text from Wikipedia, "Line of sight (video games)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1387414471), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
