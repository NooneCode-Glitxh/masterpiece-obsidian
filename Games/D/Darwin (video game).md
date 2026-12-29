---
type: game
year: 1961
genre:
  - "[[Programming game|programming game]]"
developer:
  - "Bell Labs"
platform:
  - "IBM 7090"
mode:
  - "multiplayer video game"
complete: 40
words: 500
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1378648532"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-05
made: build.py
aliases:
  - "Darwin (video game)"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/94/IBM_7090_computer.jpg/500px-IBM_7090_computer.jpg"
---

# Darwin (video game)

![Darwin (video game)|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/9/94/IBM_7090_computer.jpg/500px-IBM_7090_computer.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM_7090_computer.jpg)*

***Darwin*** was a 1961 [[Programming game|programming game]] created by Victor A. Vyssotsky, Robert Morris, and Douglas McIlroy. The game was developed at Bell Labs and played on an IBM 7090 mainframe there. It was only played for a few weeks before Morris developed an "ultimate" program that eventually brought the game to an end, as no one managed to produce anything that could defeat it. It was the first programming game.

## Description

The game consisted of a program called the *umpire* and a designated section of the computer's memory called the *arena*, into which two or more small programs, written by the players, were loaded. The programs were written in 7090 machine code and could call a number of functions provided by the umpire in order to probe other locations within the arena, kill opposing programs, and claim vacant memory for copies of themselves.

The game ended after a set amount of time or when copies of only one program remained alive. The player who wrote the last surviving program was declared winner.

Up to 20 memory locations within each program (fewer in later versions of the game) could be designated as *protected*. If one of these protected locations was probed by another program, the umpire would immediately transfer control to the program that was probed. This program would then continue to execute until it, in turn, probed a protected location of some other program, and so forth.

While the programs were responsible for copying and relocating themselves, they were forbidden from altering memory locations outside themselves without permission from the umpire. As the programs were executed directly by the computer, there was no physical mechanism in place to prevent cheating. Instead, the source code for the programs was made available for study after each game, allowing players to learn from each other and to verify that their opponents hadn't cheated.

The smallest program that could reproduce and locate and kill enemies consisted of about 30 instructions. McIlroy developed a 15-instruction program that could locate and kill enemies but not reproduce; while not very lethal, it was effectively unkillable, as it was shorter than the limit of 20 protected instructions. In later games, the limit on protected instructions was lowered because of this.

The "ultimate" program developed by Morris had 44 instructions and employed an adaptive strategy. Once it had successfully located the start of an enemy program, it would probe some small distance ahead of this location. If it succeeded in killing the enemy, it would remember the distance and use it on subsequent encounters. If it instead hit a protected location, it would choose a different distance at the very moment it gained control again. Any new copies were initialized with a successful value. In this way, Morris's program evolved into multiple subspecies, each specifically adapted to kill a particular enemy.

## See also

- *Tron*, a 1982 film based on a similar concept
- *[[Core War]]*, a similar 1984 programming game
- Digital organism
- Human-based computation

## Where the facts come from

- Platform for massive multiplayer programming games, Polytechnic University of Catalonia: <https://hdl.handle.net/2117/82314>

---
Text from Wikipedia, "Darwin (video game)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1378648532), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
