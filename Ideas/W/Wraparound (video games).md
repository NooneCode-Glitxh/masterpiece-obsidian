---
type: idea
words: 386
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1371860351"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-28
made: build.py
aliases:
  - "Wraparound (video games)"
---

# Wraparound (video games)

**Wraparound**, in video games, is when an object moves off of one side of the screen and reappears on the other side. In *[[Asteroids (video game)|Asteroids]]*, for example, the player's ship flies off of the right side of the screen, then continues on the left side with the same velocity. This is referred to as , since the top and bottom of the screen wrap around to meet, as do the left and right sides (topologically equivalent to a Euclidean 2-torus).

Some games wrap around in certain directions but not others, such as *[[Joust (video game)|Joust]]* (1982), which wraps left to right but not top to bottom (that is, the game world is topologically equivalent to a cylinder). Some games such as *Asteroids* have no boundary and objects can travel over any part of the screen edge and reappear on the other side. Others such as *[[Pac-Man]]*, *[[Wizard of Wor]]*, and some games in the *[[Bomberman]]* series, have a boundary surrounding most of the playing area, but have a few paths connecting the left side to the right, or the top to the bottom, that characters can travel on.

In contrast, some games such as *Defender* (1981) do not allow objects to leave one edge of the screen and reenter by the other, but do have a toroidal game world, in the sense that flying far enough in one direction will lead the player back where they started. *[[Manifold Garden]]* (2019) applies the same "world-wrapping" in three dimensions.

## History

1962's *[[Spacewar!]]* has a wraparound playfield, as does the first commercial arcade video game, *[[Computer Space]]* (1971). Wraparound was common in games throughout the 1970s and early 1980s, including *[[Space Race (video game)|Space Race]]* (1973), *[[Combat (video game)|Combat]]* (1977), *[[Asteroids (video game)|Asteroids]]* (1979), and *[[Star Castle]]* (1980). *[[Surround (video game)|Surround]]* (1977) for the Atari 2600 has a gameplay option called "wraparound" in the manual.

## Examples

Notable examples of video games that employed wraparound mechanics:

- *Pac-Man* (1980): When Pac-Man reaches the edge of the screen, he reappears on the opposite side, enabling continuous movement through the maze.
- *Asteroids* (1979): In this arcade shooter, the game space wraps around. Many *Asteroids*-inspired games, such as *[[Geometry Wars]]*, also do this.
- *[[Super Mario]] Bros.* series (1985-present): Many entries in the Super Mario Bros. franchise utilize wraparound, particularly in platforming levels.

## See also

- Flip-screen
- [[Warp (video games)]]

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

- Rules of Play: Game Design Fundamentals, MIT Press: <https://books.google.com/books?id=UM-xyczrZuQC&q=wraparound+video+games>
- An Architectural Approach to Level Design, CRC Press: <https://books.google.com/books?id=CSbcBQAAQBAJ&q=spacewar%21+wraparound+game&pg=PA31>
- Surround Atari 2600 Manual, Atari Age: <https://atariage.com/manual_html_page.php?SoftwareLabelID=943>

---
Text from Wikipedia, "Wraparound (video games)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1371860351), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
