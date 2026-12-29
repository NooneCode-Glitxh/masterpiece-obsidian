---
type: idea
words: 178
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1369386725"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-14
made: build.py
aliases:
  - "Face Animation Parameter"
---

# Face Animation Parameter

A **Face Animation Parameter** (**FAP**) is a component of the MPEG-4 Face and Body Animation (FBA) International Standard (ISO/IEC 14496-1 & -2) developed by the Moving Pictures Experts Group. It describes a standard for virtually representing humans and humanoids in a way that adequately achieves visual speech intelligibility as well as the mood and gesture of the speaker, and allows for very low bitrate compression and transmission of animation parameters. FAPs control key feature points on a face model mesh that are used to produce animated visemes and facial expressions, as well as head and eye movement. These feature points are part of the Face Definition Parameters (FDPs) also defined in the MPEG-4 standard.

FAPs represent 66 displacements and rotations of the feature points from the neutral face position, which is defined as: mouth closed, eyelids tangent to the iris, gaze and head orientation straight ahead, teeth touching, and tongue touching teeth. These FAPs were designed to be closely related to human facial muscle movements.

In addition to animation, FAPs are used in automatic speech recognition, and biometrics.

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

- MPEG-4 Facial Animation: The Standard, Implementation and Applications, Wiley: <https://archive.org/details/mpegfacialanimat00pand_406>
- Feature Point Based Mesh Deformation Applied to MPEG-4 Facial Animation: <https://www.academia.edu/27181483/Feature_Point_Based_Mesh_Deformation_Applied_to_MPEG_4_Facial_Animation>
- Real-time vision for human-computer interaction, Springer: <https://archive.org/details/realtimevisionfo00kisa>

---
Text from Wikipedia, "Face Animation Parameter", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1369386725), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
