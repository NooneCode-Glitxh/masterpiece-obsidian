---
type: game
year: 1987
genre:
  - "[[4X]]"
  - "turn-based strategy video game"
developer:
  - "Stan Shebs"
  - "Greg Fisher"
  - "Robert Forsman"
  - "Alain Brossard"
  - "Michael Peters"
  - "etc."
platform:
  - "Classic Mac OS"
  - "personal computer"
mode:
  - "single-player video game"
  - "multiplayer video game"
complete: 60
words: 386
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1388550308"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Xconq"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d4/Xconq.jpg/500px-Xconq.jpg"
---

# Xconq

![Xconq|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d4/Xconq.jpg/500px-Xconq.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Xconq.jpg)*

***Xconq*** is an open-source computer strategy game. This [[Multiplayer video game|multiplayer video game]] was first posted to comp.sources.games, on 9 July 1987.

*Xconq* is released as free and open-source software, under the terms of the GNU GPL-2.0-or-later.

## Gameplay

Originally a straightforward [[Video game clone|clone]] of *[[Empire (1977 video game)|Empire]]*, later versions included the ability to define rulesets for different kinds of games, first using a Forth-like syntax, then a more powerful version based on Lisp syntax. It was also ported to other computer systems, including Macintosh, Amiga, and Windows.

*Xconq* is designed to be portable and re-definable. The default ruleset is similar to *Empire*, but the ruleset, graphics, and maps can be altered to represent different time periods and strategic scales. Example rulesets provided with the game include Napoleonic strategy, Beirut guerilla fighting, World War II grand strategy, and Godzilla destroying Tokyo. It can be played by multiple human or AI-controlled players over a network or via [[Hotseat (multiplayer mode)|hot seat]] play.

## History

Stan Shebs started working on a simple *Empire* clone in 1986, initially using curses for its interface, then adding an X10 interface. He posted this version to comp.sources.games in July 1987. It used a map based on squares rather than hexes, and supported multiple players by exploiting X's capability for a single program to open windows on multiple displays, although it accepted input from only the player whose turn it was; other players could not even scroll their map display. Even this first version included support for three rulesets (the "standard" Empire-like game, a Napoleonic-era game, and ancient Greeks), but they were defined by C structures and had to be compiled in.

Shebs switched the game to use hex-based maps, added a postfix language to define the ruleset to be used when a game started, and changed the X interface to allow all players to interact simultaneously; these versions were numbered 2, 3, and 4, but were not released widely. After the addition of an X11 interface written by Chris Peterson, version 5.0 was posted to comp.sources.games (as "xconq5") in June 1988.

1989 saw the first attempt at a client/server version, *uconq*.

The Macintosh port was developed in 1993.

Although work had started on version 7.5, there has been little development since 2004, with the last CVS commit made in 2007.

## See also

- List of open source games

## Where the facts come from

- UNIX: The Complete Reference, McGraw-Hill Professional: <https://books.google.com/books?id=2Et--84HIkwC&q=xconq&pg=PP1>
- Re: Family tree of xconq, by Stan Shebs, on the xconq7 mailing list, Mon, 02 Oct 2006 09:38:57 -0700: <http://sources.redhat.com/ml/xconq7/2006/msg00008.html>
- xconq - multiplayer strategy game for X-windows, Part02/07: <https://groups.google.com/group/comp.sources.games/msg/ca34838c40c26911?dmode=source&output=gplain&noredirect>

---
Text from Wikipedia, "Xconq", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388550308), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
