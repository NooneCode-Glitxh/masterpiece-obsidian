---
type: game
year: 1983
genre:
  - "maze video game"
developer:
  - "Western Technologies"
publisher:
  - "US Games"
platform:
  - "Atari 2600"
designer:
  - "Tom Sloper"
mode:
  - "single-player video game"
  - "multiplayer video game"
complete: 60
words: 421
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1381715918"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-24
made: build.py
aliases:
  - "Entombed (1983 video game)"
---

# Entombed (1983 video game)

***Entombed*** is an Atari 2600 game designed by Tom Sloper and programmed by Steven Sidley. It was released in 1983 by [[U.S. Games]]. It involves a player moving through a maze and avoiding enemies. The game's perplexing maze generation algorithm has attracted academic study.

## Gameplay

The player moves downward through a continuously vertically scrolling maze with vertical symmetry, trying to get as far as possible while avoiding enemies that move across the screen; if the player contacts a monster, they die and the game is over. The maze will continually scroll upwards on the screen, and while the player can move in any direction, this scrolling action may leave the player stuck in a dead-end; if the player's position scrolls off-screen, then the game is also over. The player can collect a "make-break" item, represented by a large dot, that can remove a wall space and allow the player to proceed out of a dead-end. In two-player mode, both players are in the maze at once.

## Legacy

The mechanics of how *Entombed* generated its mazes have been the subject of academic research and some legend, as the maze data itself, if stored directly, was too large to fit within the hardware limitations of the console, even with the left/right symmetry of the mazes. Researchers evaluated the game's ROM and discovered that the mazes were generated on-the-fly by the game using the state of five adjacent squares of the maze (wall or open) already generated to determine the next part of the maze through a lookup table, including potentially a random state. Sometimes the table generates mazes that would be unsolvable without the "make-break" item. The researchers spoke to Sidley, who said the algorithm came from another unnamed programmer, but Sidley himself could not decipher why it worked. Sidley said to the researchers of this programmer, "He told me it came upon him when he was drunk and whacked out of his brain." Later research, however, suggests that although the original programmer and his mathematical collaborator did devise the algorithm at a bar, they may have suggested or encouraged the drunken blackout story merely to avoid having to explain or assign intellectual property rights for the algorithm. A 2021 paper described the algorithm for generating this lookup table and a generalization to three-dimensional mazes. A 2022 publication co-authored by Paul Allen Newell, a first-hand participant in the game development, has come closer to settling the debate about the mysteries of the maze algorithm.

## See also

- Maze generation algorithm

## Where the facts come from

- DP Interviews Paul Allen Newell, Digital Press: <http://www.digitpress.com/library/interviews/interview_paul_allen_newell.html>
- Atari VCS game release dates, Atari Archive: <https://www.atariarchive.org/atari-vcs-game-release-dates/>
- The Mysterious Origins of an Uncrackable Video Game, BBC: <http://www.bbc.com/future/story/20190919-the-maze-puzzle-hidden-within-an-early-video-game>
- Unearthing Entombed: <https://www.wnycstudios.org/podcasts/tnyradiohour/segments/unearthing-entombed>
- Entombed Manual, U.S. Games: <http://www.gamesdatabase.org/Media/SYSTEM/Atari_2600/Manual/formated/Entombed_-_1982_-_U.S._Games.pdf>
- The Giant List of Classic Game Programmers: <https://dadgum.com/giantlist/>

---
Text from Wikipedia, "Entombed (1983 video game)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1381715918), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
