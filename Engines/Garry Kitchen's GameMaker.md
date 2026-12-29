---
type: engine
words: 398
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1388555321"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Garry Kitchen's GameMaker"
---

# Garry Kitchen's GameMaker

***Garry Kitchen's GameMaker*** is an integrated development environment for the Commodore 64, Apple II, and IBM PC compatibles, created by Garry Kitchen and released by [[Activision]] in 1985. It is one of the earliest all-in-one game design products aimed at the general consumer, preceded by [[Broderbund]]'s *[[The Arcade Machine]]* in 1982. Several sample files are included: a demo sequence featuring animated [[Sprite (computer graphics)|sprites]] and music, a recreation of *[[Pitfall!]]*, and a birthday greeting.

Two add-on disks are available for the Commodore 64 version: **Sports**, and **Science Fiction**. These include sprites, music, and background elements for loading into GameMaker.

## Construction

GameMaker is divided into five tools, each of which consists of a graphical interface controlled with the joystick:

- **SceneMaker** - for creating background graphics
- **SpriteMaker** - for creating movable objects (i.e., [[Sprite (computer graphics)|sprites]])
- **MusicMaker** - for composing musical scores
- **SoundMaker** - for creating sound effects
- **The Editor** - for programming the actual game

The programming language used by GameMaker is reminiscent of other early programming languages like BASIC, but with several proprietary and tightly integrated graphics and sound facilities.

Rather than enter the language via keyboard, GameMaker uses a novel contextual menu-based system. The user selects possible instructions, and then customizes the active objects of the instruction, such as variable names or numbers.

## Limitations

Some limitations of Gamemaker are imposed by the Commodore 64 architecture, and some by the software itself:

- Only eight sprites may be displayed at once (a C64 limit)
- Each sprite and background may have a maximum of four colors, out of a palette of sixteen (a C64 limit)
- Only two stationary background screens may be employed per game (a GameMaker limit)
- Only 3553 total bytes are available for game resources — including sounds, music, sprites, and code (a GameMaker limit)
- The games themselves may not access the disk (a GameMaker limit)

## Reception

Arnie Katz in *Ahoy!* stated that with *GameMaker* "a professional designer could use *Gamemaker* to produce a commercial-quality game, and even amateurs will be surprised and gratified". *Computer Gaming World* called *GameMaker* "excellent". *Compute's! Gazette* called it "a thorough, complete package that makes it relatively easy to design arcade games that actually work."

## See also

- *[[The Arcade Machine]]* (1982)
- *[[Pinball Construction Set]]* (1983)
- *[[Adventure Construction Set]]* (1985)
- *Shoot'Em-Up Construction Kit* (1987)
- *[[Arcade Game Construction Kit]]* (1988)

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

- Gamemaker, Ahoy!: <https://archive.org/details/ahoy-magazine-28/page/n49/mode/1up?view=theater>
- The Commodore Key, Computer Gaming World: <http://www.cgwmuseum.org/galleries/issues/cgw_30.pdf>
- Garry Kitchens GameMaker, Compute! Gazette: <https://archive.org/details/1986-08-computegazette/page/46/mode/2up?view=theater>

---
Text from Wikipedia, "Garry Kitchen's GameMaker", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388555321), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
