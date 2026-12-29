---
type: engine
words: 913
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1388534567"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Adventure Game Interpreter"
---

# Adventure Game Interpreter

The **Adventure Game Interpreter** (**AGI**) is a [[Game engine|game engine]] developed by [[Sierra Entertainment|Sierra On-Line]]. The company originally developed the engine for *[[King's Quest]]* (1984), an [[Adventure game|adventure game]] that Sierra and IBM wished to market in order to attract consumers to IBM's lower-cost home computer, the IBM PCjr.

AGI was capable of running animated, color adventure games with music and sound effects. The player controls the game with a keyboard and, optionally, a joystick.

After the launch of *King's Quest*, Sierra continued to develop and improve the Adventure Game Interpreter. They employed it in 14 of their games between 1984 and 1989, before replacing it with a more sophisticated engine, the [[Sierra Creative Interpreter]].

## History

### IBM commissions a game

In late 1982, IBM began work on the PCjr, a lower-priced variant of the IBM Personal Computer with improved graphics and sound. The PCjr's Video Gate Array video adapter could display up to 16 colors at a time—a major improvement over the Color Graphics Adapter's four-color limit. The new sound chip, too, could output a wider range of tones than the PC speaker.

IBM commissioned Sierra to produce a game that could showcase these new capabilities. They discussed some requirements for the game, and IBM supplied Sierra with a PCjr prototype. They both agreed that the game should be animated—a first for Sierra. A team of six designers and [[Video game developer|developers]], led by designer Roberta Williams, worked on the game that was eventually titled *[[King's Quest I|King's Quest]]*. Among the developers were Chuck Tingley and Ken MacNeill (later releases also credit Chris Iden. An Apple II version credits Arthur Abraham).

### *King's Quest* is a hit

IBM premiered the PCjr in 1984; it did not sell well and, therefore, neither did *King's Quest*. However, later that year Tandy Corporation released the Tandy 1000, an IBM PC compatible that succeeded where the PCjr failed. *King's Quest* caused a sensation in the burgeoning market of PC-compatible computers, and Sierra sold more than half a million copies. They ported it to other computers, including the Apple II, Apple IIGS, Macintosh, Amiga, and Atari ST, but IBM PC compatibles remained the primary platform for their games.

### SCI replaces AGI

In 1988, with the release of *King's Quest IV: The Perils of Rosella*, Sierra debuted a more sophisticated game engine: the [[Sierra Creative Interpreter]], or SCI. Since the SCI engine required a more powerful home computer, Sierra released an AGI version of the game at the same time. However, Sierra overestimated consumer demand for the lesser version, and ceased production.

The following year, Sierra published its final AGI-based title, *[[Manhunter 2 - San Francisco|Manhunter 2: San Francisco]]*, then focused exclusively on SCI for new adventure game development. Among SCI's enhancements were a more versatile scripting system, an object-oriented programming model, higher-resolution graphics (320×200 rather than 160×200), a point-and-click interface, and support for additional sound card hardware.

## Technical design

The technical complexity of *King's Quest* made it a burden to write in assembly language, so the programmers created a [[Game engine|game engine]] to simplify development. The engine comprised a bespoke programming language called the Game Adaptation Language, a compiler, and a bytecode interpreter (the Adventure Game Interpreter). The Game Adaptation Language was a high-level programming language that resembled C. This was compiled into bytecode, which was executed by the interpreter.

Like Sierra's early titles in the Hi-Res Adventures series, AGI games used vector graphics. The PCjr accepted floppy disks with a capacity of 360 kilobytes, and raster graphics would have consumed an excessive amount of disk space. Instead, *King's Quest* drew polygons on the screen, and then colored them. Beginning with AGI version 2, the game engine drew graphics in an off-screen data buffer, then blitted them into video memory. This approach was not just to economize use of system resources; it also prevented the game from revealing hidden objects while it drew the screen.

AGI was principally developed for 16-bit computer architectures, which were the state of the art in home computers at the time. These included the IBM PC compatible, the Atari ST, Commodore's Amiga series, and Apple's Macintosh computers. In addition, Sierra ported AGI to three 8-bit computer models: the TRS-80 Color Computer, the Apple IIe, and the Apple IIc.

## List of AGI games

From 1984 through 1989, Sierra published 14 games developed for the Adventure Game Interpreter:

## SCI remakes of AGI games

After the [[Sierra Creative Interpreter]] (SCI) became Sierra's engine of choice for adventure games, they continued releasing SCI-based sequels to their AGI-based adventure games through 1996. Although *King's Quest IV: The Perils of Rosella* (1988) and *[[Manhunter 2 - San Francisco|Manhunter 2: San Francisco]]* (1989) were the only titles implemented in both game engines at launch (AGI for older computers, and SCI for more capable machines), they later published SCI remakes of five AGI-based games:

In each remake, a point-and-click interface replaces the text parser, the graphics are redrawn in 8-bit color, the sound is redesigned for contemporary sound cards, and each piece of music is given a new arrangement.

The titles of *King's Quest* and *Leisure Suit Larry in the Land of the Lounge Lizards* were revised to fit the naming convention established for their sequels. The SCI implementation of *Mixed-Up Mother Goose* was republished in 1995 with higher-resolution graphics and additional music.

In all, of the 14 published games that Sierra developed using the Adventure Game Interpreter, seven were also developed for the Sierra Creative Interpreter. Sierra never remastered the remaining seven games:

## See also

- [[SCUMM]]
- ScummVM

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

- World Video Game Hall of Fame: King’s Quest, The Strong National Museum of Play: <https://www.museumofplay.org/games/kings-quest/>
- Inside Kings Quest: <https://archive.org/stream/1985-02-compute-magazine/Compute_Issue_057_1985_Feb#page/n137/mode/2up>
- History of Kings Quest, Kings Quest Realm: <http://members.aol.com/KQswst104/history.html>
- Meet Roberta Williams, The Queen of Graphic Adventure Video Games, IEEE Spectrum: <https://spectrum.ieee.org/meet-roberta-williams-the-queen-of-graphic-adventure-video-games#:~:text=The%20game%20that%20made%20Roberta,fictional%20royal%20family%20of%20Daventry>
- Making adventure games with AGI, Adventure Classic Gaming: <http://www.adventureclassicgaming.com/index.php/site/features/143/>

---
Text from Wikipedia, "Adventure Game Interpreter", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388534567), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
