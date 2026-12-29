---
type: idea
words: 570
sources: 11
source: "https://en.wikipedia.org/w/index.php?oldid=1392844064"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-22
made: build.py
aliases:
  - "Floating origin"
---

# Floating origin

**Floating origin** is a 3D rendering technique used primarily in [[Video game graphics|video game graphics]], where the [[Virtual camera system|virtual camera]] is used as a coordinate origin instead of it being a predefined point usually located in the center of the virtual scene. Instead of moving the camera to change the shot, the entire scene is shifted while the camera always stays at the origin. An alternative method called **origin shift** snaps the world and camera to the coordinate origin after moving the camera a specific distance away from the origin. These methods are typically used in 3D video games with large or [[Procedural generation|procedurally infinite]] worlds to avoid rendering glitches caused by precision loss in floating-point arithmetic when moving the camera or player far away from the origin.

## Reasoning

The vast majority of 3D games use floating points to represent coordinates, which has the advantage of accurately representing the world near its origin; however, the accuracy halves for every power of two units away from the origin. With the single-precision floating-point format (32-bit IEEE 754), the accuracy reduces enough to not calculate fractions after 8,388,608 units. As accuracy gets lower further away, integer coordinates are skipped unless they are divisible by a power of two, with this power and the number of integers skipped increasing as accuracy continues halving until the coordinates eventually round up to infinity after 170 undecillion units away from the coordinate origin.

Video games using the traditional method of having the world center as the origin suffer from graphical, physics and terrain glitches at long distances that become progressively more severe the further the player gets away. The most common artifact is a graphical spacial jitter caused by vertices in polygon meshes snapping to the nearest available coordinate. Using more precise formats, such as the double-precision floating-point format, helps postpone the distance effects to further coordinates, but at a computational cost. The floating origin method allows travelling greater distances without precision errors, since coordinate precision will be lost the further the object is from the camera instead of an arbitrary point in the world. The method also allows using less precise but more performant formats, such as the half-precision floating-point format that would otherwise be unreasonable.

## Technique

A common implementation of the floating origin method involves geometric transformation of the world around the stationary camera such that it appears the camera itself is moving and rotating. This approach is believed to be pioneered by Christopher G. Thorne in 2005. If needed, a higher precision floating-point format may be used to represent the absolute position of objects. Alternatively, the world and camera may be snapped to origin after reaching a specific distance threshold. Depending on the implementation, this approach can be more performant. This technique is often called origin shift.

Floating Origin has been verified to work for single and multiplayer. Verification included proving that all players stay at the origin, interaction and physics work normally, and all relative motion appears normal. A recent example of proof can be found in "Digital Relativism: Networked multiplayer Floating Origin verification" on youtube.

Note that there are misconceptions about the viability of multiplayer floating origin. For example: 1. There may be a problem with multiple cameras operating with the technique.

2. With one player at the origin, other players suffer the distance effects.

3. Using client-side coordinate calculation, which is usually limited to graphical calculations only.

## See also

- Arbitrary-precision arithmetic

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

- Using a Floating Origin to Improve Fidelity and Performance of Large, Distributed Virtual Worlds: <https://researchgate.net/publication/331628217_Using_a_Floating_Origin_to_Improve_Fidelity_and_Performance_of_Large_Distributed_Virtual_Worlds>
- DayZ creator says frameworks are the future of game dev, Game Developer: <https://www.gamedeveloper.com/programming/rocketwerkz-ceo-predicts-frameworks-not-engines-will-be-future-of-game-development>
- Floating Origin, Google Developers: <https://developers.google.com/maps/documentation/gaming/move_floating_origin>
- Origin Shifting, Visual Design Cafe: <https://visualdesigncafe.com/nature-renderer/docs/6/floating-origin>
- After 13 years, Minecrafts most legendary journey to the Far Lands has just passed the final milestone before the end, GamesRadar+: <https://www.gamesradar.com/after-13-years-minecrafts-most-legendary-journey-to-the-far-lands-has-just-passed-the-final-milestone-before-the-end/>
- Floating Origin (Huge Scenes Support), doc.babylonjs.com: <https://doc.babylonjs.com/features/featuresDeepDive/scene/floating_origin/>
- 2.2.3 Ɋɟɧɞɟɪɢɧɝ ɧɚ ɛɨɥɶɲɢɯ ɦɚɫɲɬɚɛɚɯ. Ⱥɥɝɨɪɢɬɦ Floating Origin, Elib.sfu-kras.ru: <https://elib.sfu-kras.ru/bitstream/handle/2311/137257/sviridovfinal_1.pdf#page=24>
- Floating Origin, docs.coherence.io: <https://docs.coherence.io/0.10/coherence-sdk-for-unity/floating-origin>
- Working with large distances (Floating Origin) -, netherlands3d.eu: <https://netherlands3d.eu/docs/developers/features/floating-origin/>
- Floating Origin in Unity, Manus Techblog: <https://manuel-rauber.com/2022/04/06/floating-origin-in-unity/>
- World Origin Shifting, docs.coherence.io: <https://docs.coherence.io/manual/advanced-topics/big-worlds/world-origin-shifting>

---
Text from Wikipedia, "Floating origin", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392844064), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
