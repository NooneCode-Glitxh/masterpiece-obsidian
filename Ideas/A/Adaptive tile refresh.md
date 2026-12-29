---
type: idea
words: 750
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1327367756"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-12-14
made: build.py
aliases:
  - "Adaptive tile refresh"
---

# Adaptive tile refresh

**Adaptive tile refresh** is a computer graphics technique for [[Side-scrolling video game|side-scrolling video game]]s. It was most famously used by [[Id Software|id Software]]'s John Carmack in games such as *[[Commander Keen]]* to compensate for the poor graphics performance of PCs in the early 1990s. Its principal innovation is a novel use of several EGA hardware features to perform the scrolling in hardware. The technique is named for its other aspect, the tracking of moved graphical elements in order to minimize the amount of redrawing required in every frame. Together, the combination saves the processing time that would be otherwise required for redrawing the entire screen. Carmack designed the software engine based on a scrolling display for large images from the 1970s.

The IBM PC graphics generation previous to EGA is CGA, which lacks features for smooth horizontal scrolling in hardware. Therefore, CGA scrolling is usually done in software, by redrawing the entire screen for every frame, which early IBM PC systems lack the performance to do for full-screen animation. Adaptive tile refresh minimizes the computing power required for sidescrolling games to be within the reach of contemporary hardware. This works by flagging bitmap tiles and redrawing only the graphics on the screen that actually update.

## History

Adaptive tile refresh using hardware scrolling debuted in the unreleased prototype game *Dangerous Dave in Copyright Infringement*, implemented by Carmack. The title of "[[Dangerous Dave]]" had been previously used by John Romero while programming games for [[Softdisk]]. This was developed within one week as a recreation of the first level of [[Nintendo]]'s *[[Super Mario Bros. 3]]*, intended as a realistic prototype of the adaptive tile refresh concept. The team of future id Software employees, still working for Softdisk, then completed the replica of the entire game, which was pitched to Nintendo for licensing for the PC. Nintendo declined the pitch after id Software finished the prototype.

The first release of Carmack's adaptive tile refresh came in id Software's first installment of the *Commander Keen* game series, *Marooned on Mars*.

## Technical details

EGA has several features that enable the adaptive tile refresh effect:

1. The framebuffer can be wider than the screen and arbitrarily high, subject to video memory limitations.
1. The position within this buffer from which the screen is drawn can be offset by 1 pixel increments, either horizontally or vertically.
1. It has enough video memory to store two such screen buffers, plus tiles, and [[Sprite (computer graphics)|sprites]].

Carmack used these capabilities to create a buffer that is 64 pixels wider and taller than the screen, leaving room for two extra rows and columns of tiles in the buffer off the edge of the screen. He used the offset capabilities of the card to let the screen slide through the buffer for smooth scrolling, which partially reveals the extra tiles.

When the visible portion reaches the end of the buffer, the buffer position is offset back by one tile, and the changed tiles are redrawn. This made the technique reliant on repeat tiles in order to limit the number of tiles being redrawn.

Another version of the technique introduced in *[[Commander Keen in Keen Dreams]]* wraps around EGA memory to show data from the other side of the buffer. In order to scroll through an entire level, when the scrolling amounts to a whole tile's worth, the next row of tiles from the level is then drawn into the buffer, just off the edge of the screen, ready to be displayed when the scrolling continues in that direction.

Since only the edges of the screen are being redrawn at any time, sprites in the visible portion of the screen would not get redrawn until they reach the edge of the screen. To counteract this, the code calculates which tiles a moving sprite had previously covered and redraws them to erase the old sprite image, then draws the new sprite image in its new position. This allows sprites to be animated independently of the scrolling with minimal computational effort.

Because moving a sprite in this way involves first erasing it and then redrawing it, the image of the erased sprite may be visible briefly, causing flicker. The final part of Carmack's technique is to use the same EGA hardware scrolling features to also implement double buffering. This establishes a second buffer into which the code can draw while the first buffer is being displayed, which is then switched out during screen refresh. This ensures that no frame is ever displayed mid-drawing, which yields smooth, flicker-free animation.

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

- The Video Game Software Wizardry of Id, IEEE Spectrum: <https://spectrum.ieee.org/the-video-game-software-wizardry-of-id>
- Retrogame Archeology: Exploring Old Computer Games, Springer: <https://books.google.com/books?id=NasqDAAAQBAJ&q=%22Keen+dreams%22+%22graphics%22&pg=PA45>
- Super Mario Bros. 3 Demo (1990), John Romero: <https://vimeo.com/148909578>
- Heres what id Softwares PC port of Mario 3 could have looked like, Ars Technica: <https://arstechnica.com/gaming/2015/12/heres-what-id-softwares-pc-port-of-mario-3-could-have-looked-like/>
- Tweet 6:53 PM · Jul 11, 2020, Twitter: <https://twitter.com/ID_AA_Carmack/status/1282010053881597952>
- Tweet 9:52 PM · Sep 14, 2018, Twitter: <https://twitter.com/ID_AA_Carmack/status/1040704760347848704>

---
Text from Wikipedia, "Adaptive tile refresh", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1327367756), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
