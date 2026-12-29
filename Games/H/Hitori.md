---
type: game
genre:
  - "[[Puzzle video game|puzzle video game]]"
platform:
  - "Nintendo DS"
complete: 30
words: 591
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1360780677"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-23
made: build.py
aliases:
  - "Hitori"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2a/Hitori.svg/500px-Hitori.svg.png"
---

# Hitori

![Hitori|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2a/Hitori.svg/500px-Hitori.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hitori.svg)*

**Hitori** (Japanese: "Alone" or "one person"; ひとりにしてくれ *Hitori ni shite kure*; literally "leave me alone") is a type of logic puzzle published by Nikoli.

Hitori is NP complete.

## Rules

Hitori is played with a grid of squares or cells, with each cell initially containing a number. The game is played by eliminating squares/numbers and this is done by blacking them out. The objective is to transform the grid to a state wherein all three following rules are true:
- no row or column can have more than one occurrence of any given number
- black cells cannot be horizontally or vertically adjacent, although they can be diagonal to one another.
- the remaining numbered cells must be all connected to each other, horizontally or vertically.

## Solving techniques

- Once it is determined that a cell cannot be black, some players find it useful to circle the number, as it makes the puzzle easier to read as the solution progresses. Below we assume that this convention is followed.
- When it is determined that a cell must be black, all orthogonally adjacent cells cannot be black and so can be circled.
- If a cell has been circled to show that it cannot be black, any cells containing the same number in that row and column must be black.
- If blacking out a cell would cause a connected non-black area to become separated into several unconnected components, the cell cannot be black and so can be circled.
- In a sequence of three identical, adjacent numbers, the centre number cannot be black and the cells on either side must be black. The reason is that if one of the end numbers remains non-black this would result in either two adjacent black cells or two cells with the same number in the same row or column, neither of which are allowed. (This is a special case of the next item.)
- In case of two identical, adjacent numbers, if another cell occurs in the same row or column containing the same number, the latter cell must be black. Otherwise, if it remains non-black, this would result in either two cells with the same number in the same row or column, or two adjacent black cells, neither of which are allowed.
- Any number that has two identical numbers on opposite sides of itself cannot be black, because one of the two identical numbers must be black, and it cannot be adjacent to another black cell.
- When two pairs of identical numbers are in a two by two square on the grid, two of them must be black along a diagonal. There are only two possible combinations, and it is sometimes possible to decide which is correct by determining if one variation will cut non-black squares off from the remainder of the grid.
- When two pairs of identical numbers form a square in the corner of a grid, the corner square and the one diagonally opposite must be black. The alternative would leave the corner square isolated from the other non-black numbers.
- When a number in a corner is the same as both of its adjacent numbers, it must be black. If not, the number would be isolated.

## History

Hitori is an original puzzle of Nikoli; it first appeared in *Puzzle Communication Nikoli* in issue #29 (March 1990).

## In media

- Episode 11 of *xxxHolic: Kei* is titled "Hitori" in reference to this.

## See also

- List of Nikoli puzzle types
- Kakuro
- Sudoku

---
Text from Wikipedia, "Hitori", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1360780677), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
