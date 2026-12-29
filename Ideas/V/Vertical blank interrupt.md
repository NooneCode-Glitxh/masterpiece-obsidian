---
type: idea
words: 349
sources: 9
source: "https://en.wikipedia.org/w/index.php?oldid=1322911652"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-11-18
made: build.py
aliases:
  - "Vertical blank interrupt"
---

# Vertical blank interrupt

A **vertical blank interrupt** (also known as a **vertical blanking interrupt**, **vertical retrace interrupt** or abbreviations of these such as **VBL** or **VBI**) is a hardware feature found in many older computer systems that generate a video signal. Video display circuits must generate vertical blanking and vertical sync pulses to indicate the start of each field within the video signal. With VBI, the display circuitry also generates an interrupt request for the computer's microprocessor at the start of the vertical blanking period.

As no display information is being transmitted to the display during the vertical blanking period, an interrupt service routine for the vertical blanking interrupt can make changes to the displayed image or to the configuration of the display without the effects being immediately visible on screen. This can be used in a variety of ways to achieve smooth animation without screen tearing artefacts. For simple animation, it was possible to do all of the drawing within the limited time available during the vertical blanking period. For more complex animation, the vertical blank interrupt handler could be used to switch buffers in a double-buffering scheme, or to configure a graphics coprocessor that would generate the display as it was being output. Some systems also support a horizontal blank interrupt, which allows more elaborate interrupt-driven techniques such as [[Sprite (computer graphics)|sprite]] multiplexing.

As the VBI will be generated at the start of every displayed field (50 Hz for PAL, approximately 60 Hz for NTSC), it is a useful timebase in systems lacking other timing sources. VBIs are used in some home computers to perform regular functions like scanning the keyboard, mouse and joystick ports. In a more complex operating system, the VBI may be used as a clock source for task switching or to trigger periodic background jobs.

VBIs became less important in graphics programming on general-purpose computers in the 1990s, as multitasking operating systems no longer provide direct address to hardware features, and modern graphics libraries provide higher-level ways of achieving smooth animation. For examples of computers that support VBIs, see raster interrupt.

## See also

- Horizontal blank interrupt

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

- Macintosh Revealed, Hayden Book Co: <https://archive.org/details/macintoshreveale0000cher/mode/2up>
- Macintosh Family Hardware Reference, Apple Computer Inc.: <https://archive.org/details/isbn_9780201192551/page/n127/mode/2up>
- Programming solutions handbook for IBM microcomputers, McGraw-Hill: <https://archive.org/details/programmingsolut00sanc/page/374/mode/2up>
- ABCs of Atari Computers, Datamost: <https://books.google.com/books?id=PkMSAQAAMAAJ&q=%22Vertical+blank+interrupt%22+-wikipedia+%22interrupt+request%22>
- Grafik auf dem Amiga, Markt und Technik: <https://archive.org/details/grafik-auf-dem-amiga-de/page/99/mode/2up>
- Atari Graphics & Arcade Game Design, Arrays Inc.: <https://archive.org/details/ataribooks-atari-graphics-and-arcade-game-design/mode/2up>
- De re Atari, Atari Inc.: <https://archive.org/details/de-re-atari-anno-domini-mcmlxxxi-a-guide-to-efective-programming/page/8-15/mode/2up>
- Advanced Commodore 128 Graphics and Sound Programming, TAB Books: <https://archive.org/details/Advanced_Commodore_128_Graphics_and_Sound_Programming_1988_TAB_Books/page/n155/mode/2up>
- Hidden Powers of the Macintosh, The Waite Group: <https://archive.org/details/mac_Hidden_Powers_of_the_Macintosh_1985/page/n147/mode/2up>

---
Text from Wikipedia, "Vertical blank interrupt", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1322911652), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
