---
type: idea
words: 165
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1372037321"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-29
made: build.py
aliases:
  - "FaceFX"
---

# FaceFX

**FaceFX** is a facial animation software developed by OC3 Entertainment. It was designed to create realistic Lip synchronization from audio files in computer games. It was used in Bethesda games such as the Elder Scrolls series and Fallout. In 2025, it became part of the Speech Graphics product line after the company acquired the assets of OC3 Entertainment.

## Description

The central component of the program is the face graph. It combines bone poses and morph targets to a single target which is driven by animation curves. These are created by a speech recognition system but can also be manually edited. The facial animation is then outputted to the game engine either as [[Skeletal animation|bone transformation]] or [[Morph target animation|morph target]] frame by frame.

To create a realistic animation curve, the program recognizes 42 phonemes and tries to take co-articulation rules into account. It also tries to create head movement, blinks, and eyebrow raises from emphasis points in the audio file.

## See also

- 3D computer graphics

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

- FaceFX Releases Plugin for Unreal Engine 4, App Developer Magazine: <https://appdevelopermagazine.com/Facefx-releases-plugin-for-unreal-engine-4/>
- Review: Facial Animation, www.cgw.com: <https://www.cgw.com/Publications/CGW/2011/Volume-34-Issue-4-April-2011-/Review-Facial-Animation.aspx>
- OC3 Entertainment To Debut FaceFX Live At GDC, Gamedeveloper.com: <https://www.gamedeveloper.com/game-platforms/oc3-entertainment-to-debut-facefx-live-at-gdc>
- Speech Graphics Acquires OC3 Entertainment, FinSMEs: <https://www.finsmes.com/2025/09/speech-graphics-acquires-oc3-entertainment.html>

---
Text from Wikipedia, "FaceFX", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1372037321), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
