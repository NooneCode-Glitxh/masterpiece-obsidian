---
type: game
year: 2003
developer:
  - "GNU Project"
platform:
  - "Linux"
complete: 50
words: 658
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1388531686"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "XBoard"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/56/Xboard_4.2.7_on_KDE_4.2.2_and_Fedora_10.png/500px-Xboard_4.2.7_on_KDE_4.2.2_and_Fedora_10.png"
---

# XBoard

![XBoard|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/5/56/Xboard_4.2.7_on_KDE_4.2.2_and_Fedora_10.png/500px-Xboard_4.2.7_on_KDE_4.2.2_and_Fedora_10.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Xboard_4.2.7_on_KDE_4.2.2_and_Fedora_10.png)*

**XBoard** is a graphical user interface chessboard for chess engines under the X Window System. It is developed and maintained as free software by the GNU project. WinBoard is a port of XBoard to run natively on Microsoft Windows.

## Overview

Originally developed by Tim Mann as a front end for the GNU Chess engine, XBoard eventually came to be described as a graphical user interface for XBoard engines. It also acts as a client for Internet Chess Servers, and e-mail chess, and can allow the user to play through saved games.

XBoard/WinBoard remain updated, and the Chess Engine Communication Protocol has been extended to meet the needs of modern engines (which have features such as hash tables, multi-processing and end-game tables, which could not be controlled through the old protocol).

XBoard/WinBoard also fully support engines that play chess variants, such as [[Fairy-Max]]. This means the GUI is able to display a wide range of variants such as xiangqi (Chinese chess), shogi (Japanese chess), makruk (Thai chess), Crazyhouse, Capablanca Chess and many other Western variants on boards of various sizes. It offers a Westernized representation for these games, but the almost limitless configurability of XBoard/WinBoard also allows a high-quality representation of non-Western style games.

Another computer chess protocol is the Universal Chess Interface (UCI). XBoard/WinBoard supports this protocol (and its dialects USI and UCCI, which are in common use for shogi and Chinese chess) through adapter programs such as Polyglot and UCI2WB.

Since 2014 there exists a special version of XBoard that better integrates with Apple's OS X. It is distributed from WinBoard forum as an OS X App, including several engines (for chess and many chess variants), and adapters for running engines in non-natively supported protocols. It also contains supporting software for connecting with the popular Internet Chess Servers FICS and ICC for on-line play. XBoard OS X Apps that specifically configure XBoard for oriental-style shogi or xiangqi are also available.

WinBoard is a version of XBoard adapted to MS Windows, and is available in a similar package.

## Fairy-Max

**Fairy-Max** is a free and open source chess engine which can play orthodox chess as well as chess variants. Among its features is the ability of users to define and use their own custom variant chess pieces for use in games.

Fairy-Max was derived from micro-Max (also developed by H.G. Muller), one of the smallest programs to play complete FIDE chess. Therefore, Fairy-Max versioning started with version number 4.8, the version of micro-Max used.

### Description

The Fairy-Max module is a chess engine only, but is packaged with XBoard, which serves as the graphical user interface. Users can play against the Fairy-Max engine, or play the engine against other engines. It can also be set up to play two armies against each other, both using the Fairy-Max engine, for the purpose of analyzing chess moves, chess variants, or variant chess pieces.

### Capabilities

Besides classical FIDE chess, Fairy-Max is provided with a large selection of pre-defined games using fairy chess pieces, including shatranj (ancient Iranian chess), xiangqi (Chinese chess), shogi (Japanese chess), makruk (Thai chess), King of the Hill, Capablanca Chess, Courier chess, Berolina chess, Seirawan chess and other chess variants. Users are also able to specify their own board sizes, and define custom chess pieces, so that user-defined chess variants can also be played. Chessboards can be defined with a maximum size of 14 files in width, and 16 ranks in depth.

### Playing strength

The engine's Elo rating fluctuates at around 1900 when playing orthodox chess in CCRL 40/40 chess engine tournament, which roughly corresponds to class A human player.

The author of the program has said "the goal of Fairy-Max is to make an entertaining but beatable opponent to play against in all kind of chess variants."

## See also

- Chess engine
- [[Computer chess]]
- [[ChessV]] (also plays chess variants)
- Variant chess piece
- Chess variants
- List of chess software

## Where the facts come from

- Ubuntu Linux Bible: Featuring Ubuntu 10.04 LTS, John Wiley and Sons: <https://books.google.com/books?id=rsSlrQLB8-gC&pg=SA15-PA93>
- Red Hat Linux 9 bible, Wiley Pub.: <https://books.google.com/books?id=NliYH-zrQXQC>
- X user tools, OReilly & Associates: <https://archive.org/details/xusertools00lind>
- Shell scripting recipes: a problem-solution approach, Apress: <https://books.google.com/books?id=PDqsRgXg1WIC&pg=PA294>
- XBoard, gnu.org: <https://www.gnu.org/software/xboard/>
- Fairy-Max: an AI for playing user-defined Chess variants, home.hccnet: <http://home.hccnet.nl/h.g.muller/CVfairy.html>
- chessprogramming - Fairy-Max, ChessProgramming.Wikispaces.com: <https://chessprogramming.wikispaces.com/Fairy-Max>
- Fairy-Max, home.HCCNet.nl: <http://home.hccnet.nl/h.g.muller/CVfairy.html>
- Fairy-Max: an AI for playing user-defined Chess variants, www.ChessVariants.com: <http://www.chessvariants.com/index/msdisplay.php?itemid=MSfairy-max-an-ai-for-playing-user-defined-chess-variants>
- Winboard Forum • View topic - Anatomy of a simple engine: Fairy-Max, www.Open-Aurec.com: <http://www.open-aurec.com/wbforum/viewtopic.php?f=24&t=52775>
- CCRL 40/15: <https://ccrl.chessdom.com/ccrl/4040/cgi/compare_engines.cgi?family=Micro-Max&print=Rating+list&print=Results+table&print=LOS+table&print=Ponder+hit+table&print=Eval+difference+table&print=Comopp+gamenum+table&print=Overlap+table&print=Score+with+common+opponents>
- Winboard Forum • View topic - ELO rating of Fairy max?, www.Open-Aurec.com: <http://www.open-aurec.com/wbforum/viewtopic.php?f=15&t=53716>

---
Text from Wikipedia, "XBoard", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388531686), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
