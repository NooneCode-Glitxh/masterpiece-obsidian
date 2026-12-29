---
type: idea
words: 250
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1385295286"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-12
made: build.py
aliases:
  - "Color cycling"
image: "https://upload.wikimedia.org/wikipedia/commons/7/77/Grafx2.gif"
---

# Color cycling

![Color cycling|360](https://upload.wikimedia.org/wikipedia/commons/7/77/Grafx2.gif)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Grafx2.gif)*

**Color cycling**, also known as **palette shifting** or **palette animation**, is a technique used in computer graphics in which colors are changed in order to give the impression of animation. This technique was used in early video games, as storing one image and changing its palette requires less memory and processor power than storing multiple frames of animation.

## Examples of use

- The Windows 9x boot screen used color cycling to provide animation.
- The 3D maze screensaver included with earlier versions of Windows used color cycling to animate the four fractal textures available.
- The Amiga Boing Ball cycled the ball's checkerboard pattern between red and white to create the illusion of the ball rotating. The same technique was used by *[[Sonic the Hedgehog 3]]* on the Sega Genesis in its bonus stages featuring a rolling checkerboard sphere.
- *[[SimCity 2000]]* made extensive use of this technique: every building with animation had its animation provided by color cycling. This was used to provide effects such as blinking lights, flowing water, cars moving on roads, and even four frames of animation displaying on a tiny movie screen in a drive-in theater.
- Many adventure games used color cycling to simulate moving water, lava and similar effects.
- *[[Mickey Mania]]*, on the Sega Genesis, used color cycling to simulate ground movement in a pseudo-3D section.

## Approach

Color cycling is powered by changing specific colors in a color palette that gives the illusion of animation. To quote Mark Ferrari:

>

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

- 8 Bit & 8 Bitish Graphics-Outside the Box, YouTube: <https://www.youtube.com/watch?v=aMcJ1Jvtef0>
- Q & A with Mark J. Ferrari, Effect Games: <http://www.effectgames.com/effect/article-Q_A_with_Mark_J_Ferrari.html>

---
Text from Wikipedia, "Color cycling", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1385295286), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
