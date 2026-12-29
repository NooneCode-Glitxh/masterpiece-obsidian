---
type: idea
words: 1181
sources: 51
source: "https://en.wikipedia.org/w/index.php?oldid=1355854187"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-24
made: build.py
aliases:
  - "Sprite (computer graphics)"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/25/Broforce_boss_sprites_2_%28cropped%29.jpg/500px-Broforce_boss_sprites_2_%28cropped%29.jpg"
---

# Sprite (computer graphics)

![Sprite (computer graphics)|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/25/Broforce_boss_sprites_2_%28cropped%29.jpg/500px-Broforce_boss_sprites_2_%28cropped%29.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Broforce_boss_sprites_2_%28cropped%29.jpg)*

In computer graphics, a **sprite** is a two-dimensional bitmap that is integrated into a larger scene, most often in a 2D video game. Originally, the term *sprite* referred to fixed-sized objects composited together, by hardware, with a background. Use of the term has since become more general.

Systems with hardware sprites include [[Arcade video game|arcade video game]]s of the 1970s and 1980s; game consoles including as the Atari VCS (1977), ColecoVision (1982), Famicom (1983), Genesis/Mega Drive (1988); and home computers such as the TI-99/4 (1979), Atari 8-bit computers (1979), Commodore 64 (1982), MSX (1983), Amiga (1985), and X68000 (1987). Hardware varies in the number of sprites supported, the size and colors of each sprite, and special effects such as scaling or reporting pixel-precise overlap.

Hardware composition of sprites occurs as each scan line is prepared for the video output device, such as a cathode-ray tube, without involvement of the main CPU and without the need for a full-screen frame buffer. Sprites can be positioned or altered by setting attributes used during the hardware composition process. The number of sprites which can be displayed per scan line is often lower than the total number of sprites a system supports. For example, the Texas Instruments TMS9918 chip supports 32 sprites, but only four can appear on the same scan line.

The CPUs in modern computers, video game consoles, and mobile devices are fast enough that bitmaps can be drawn into a frame buffer without special hardware assistance. Beyond that, GPUs can render vast numbers of scaled, rotated, anti-aliased, partially translucent, very high resolution images in parallel with the CPU.

## Etymology

According to Karl Guttag, one of two engineers for the 1979 Texas Instruments TMS9918 video display processor, this use of the word *sprite* came from David Ackley, a manager at TI. It was also used by Danny Hillis at Texas Instruments in the late 1970s. The term was derived from the fact that sprites "float" on top of the background image without overwriting it, much like a ghost or mythological sprite.

Some hardware manufacturers used different terms, especially before *sprite* became common:

**Player/Missile Graphics** was a term used by [[Atari, Inc|Atari, Inc.]] for hardware sprites in the Atari 8-bit computers (1979) and Atari 5200 console (1982). The term reflects the use for both characters ("players") and smaller associated objects ("missiles") that share the same color. The earlier Atari Video Computer System and some Atari arcade games used *player*, *missile*, and *ball*.

**Stamp** was used in some arcade hardware in the early 1980s, including *[[Ms. Pac-Man]]*.

**Movable Object Block**, or **MOB**, was used in MOS Technology's graphics chip literature. Commodore, the main user of MOS chips and the owner of MOS for most of the chip maker's lifetime, instead used the term *sprite* for the Commodore 64.

**OBJ**s (short for *objects*) is used in the developer manuals for the NES, Super NES, and Game Boy. The region of video RAM used to store sprite attributes and coordinates is called **OAM** (Object Attribute Memory). This also applies to the Game Boy Advance and Nintendo DS.

## History

### Arcade video games

The use of sprites originated with [[Arcade video game|arcade video game]]s. Nolan Bushnell came up with the original concept when he developed the first arcade video game, *[[Computer Space]]* (1971). Technical limitations made it difficult to adapt the early mainframe game *[[Spacewar!]]* (1962), which performed an entire screen refresh for every little movement, so he came up with a solution to the problem: controlling each individual game element with a dedicated transistor. The rockets were essentially hardwired bitmaps that moved around the screen independently of the background, an important innovation for producing screen images more efficiently and providing the basis for sprite graphics.

The earliest video games to represent player characters as human player sprites were arcade sports video games, beginning with Taito's *TV Basketball*, released in April 1974 and licensed to Midway Manufacturing for release in North America. Designed by Tomohiro Nishikado, he wanted to move beyond simple *[[Games/P/Pong|Pong]]*-style rectangles to character graphics, by rearranging the rectangle shapes into objects that look like basketball players and basketball hoops. Ramtek released another sports video game in October 1974, *Baseball*, which similarly displayed human-like characters.

The Namco Galaxian arcade system board, for the 1979 arcade game *[[Galaxian]]*, displays animated, multi-colored sprites over a scrolling background. It became the basis for [[Nintendo]]'s *[[Radar Scope]]* and *Donkey Kong* arcade hardware and home consoles such as the Nintendo Entertainment System. According to Steve Golson from [[General Computer Corporation]], the term "stamp" was used instead of "sprite" at the time.

### Home systems

Signetics devised the first chips capable of generating sprite graphics (referred to as *objects* by Signetics) for home systems. The Signetics 2636 video processors were first used in the 1978 1292 Advanced Programmable Video System and later in the 1979 Elektor TV Games Computer.

The Atari VCS, released in 1977, has a hardware sprite implementation where five graphical objects can be moved independently of the game playfield. The term *sprite* was not in use at the time. The VCS's sprites are called *movable objects* in the programming manual, further identified as two *players*, two *missiles*, and one *ball*. These each consist of a single row of pixels that are displayed on a scan line. To produce a two-dimensional shape, the sprite's single-row bitmap is altered by software from one scan line to the next.

The 1979 Atari 400 and 800 home computers have similar, but more elaborate, circuitry capable of moving eight single-color objects per scan line: four 8-bit wide *players* and four 2-bit wide *missiles*. Each is the full height of the display—a long, thin strip. DMA from a table in memory automatically sets the graphics pattern registers for each scan line. Hardware registers control the horizontal position of each player and missile. Vertical motion is achieved by moving the bitmap data within a player or missile's strip. The feature was called *player/missile graphics* by Atari.

Texas Instruments developed the TMS9918 chip with sprite support for its 1979 TI-99/4 home computer. An updated version is used in the 1981 TI-99/4A.

### In 2.5D and 3D games

Sprites remained popular with the rise of [[2.5D]] games (those which recreate a 3D game space from a 2D map) in the late 1980s and early 1990s. A technique called billboarding allows 2.5D games to keep onscreen sprites rotated toward the player view at all times. Some 2.5D games, such as 1993's [[Doom (1993 video game)|*Doom*]], allow the same entity to be represented by different sprites depending on its rotation relative to the viewer, furthering the illusion of 3D.

Fully 3D games usually present world objects as [[3D modeling|3D models]], but sprites are supported in some 3D [[Game engine|game engine]]s, such as [[GoldSrc]] and [[Unreal Engine|Unreal]], and may be billboarded or locked to fixed orientations. Sprites remain useful for small details, particle effects, and other applications where the lack of a third dimension is not a major detriment.

## Systems with hardware sprites

These are base hardware specs and do not include additional programming techniques, such as using raster interrupts to repurpose sprites mid-frame.

## See also

- [[2.5D]]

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

- First, Be Useful (Home computers and Pico Projectors), KGOnTech: <https://kguttag.com/2011/12/06/first-be-useful-home-computers-and-pico-projectors/>
- Never Mind the Laptops: Kids, Computers, and the Transformation of Learning, iUniverse: <https://books.google.com/books?id=UsWRDjcuao8C&q=daniel+hillis+sprites&pg=PA108>
- De Re Atari: <http://www.atariarchives.org/dere/chapt04.php>
- VCF East 2019 -- Joe Decuir -- Atari 800 Series Computers: 40 Years, Vintage Computer Federation: <https://www.youtube.com/watch?v=dlVpu_QSHyw>
- The Pleasures of Computer Gaming: Essays on Cultural History, Theory and Aesthetics, McFarland & Company: <https://books.google.com/books?id=BbW_DUV-pP4C&pg=PA110>
- The Ethics of Playing, Researching, and Teaching Games in the Writing Classroom, Springer Nature: <https://books.google.com/books?id=vZoXEAAAQBAJ&pg=PA130>
- アーケードTVゲームリスト国内•海外編(1971-2005), Amusement News Agency: <https://archive.org/details/ArcadeGameList1971-2005/page/n41/mode/2up>
- They Create Worlds: The Story of the People and Companies That Shaped the Video Game Industry, Vol. I: 1971-1982, CRC Press: <https://books.google.com/books?id=Cxy_DwAAQBAJ&pg=PT191>
- スペースインベーダー・今明かす開発秘話――開発者・西角友宏氏、タイトー・和田洋一社長対談, The Nikkei: <http://trendy.nikkeibp.co.jp/article/special/20080318/1008218/>
- The 70s: The Genesis of an Industry, Retro Gamer: <https://archive.org/details/retro_gamer/RetroGamer_127/page/26/mode/2up>
- The Golden Age of Video Games: The Birth of a Multibillion Dollar Industry, CRC Press: <https://books.google.com/books?id=YVTNBQAAQBAJ&pg=PA59>
- Classic Game Postmortem: Ms. Pac-Man, Game Developers Conference: <http://www.gdcvault.com/play/1023366/Classic-Game-Postmortem-Ms-Pac>

---
Text from Wikipedia, "Sprite (computer graphics)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1355854187), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
