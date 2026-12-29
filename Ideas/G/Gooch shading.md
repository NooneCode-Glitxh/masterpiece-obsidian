---
type: idea
words: 189
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1373738289"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-07
made: build.py
aliases:
  - "Gooch shading"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e0/Bunny_With_Gooch_Shading.png/500px-Bunny_With_Gooch_Shading.png"
---

# Gooch shading

![Gooch shading|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e0/Bunny_With_Gooch_Shading.png/500px-Bunny_With_Gooch_Shading.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Bunny_With_Gooch_Shading.png)*

**Gooch shading** is a [[Non-photorealistic rendering|non-photorealistic rendering]] technique for [[Shader|shading]] objects. It is also known as **"cool to warm" shading**, and is widely used in technical illustration.

## History

Gooch shading was developed by Amy Gooch et al. at the University of Utah School of Computing and first presented at the 1998 SIGGRAPH conference. It has since been implemented in shader libraries, software, and games released by Autodesk, Nvidia, and [[Valve Corporation|Valve]].

## Process

Gooch shading defines an additional two colors in conjunction with the original model color: a warm color (such as yellow) and a cool color (such as blue). The warm color indicates surfaces that are facing toward the light source while the cool color indicates surfaces facing away. This allows shading to occur only in mid-tones so that edge lines and highlights remain visually prominent. The Gooch shader is typically implemented in two passes: all objects in the scene are first drawn with the "cool to warm" shading, and in the second pass the object's edges are rendered in black.

## See also

- [[List of common shading algorithms]]
- [[Phong shading]]
- [[Cel shading]]
- [[Non-photorealistic rendering]]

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

- Siggraph 1998, nickporcino.com: <http://nickporcino.com/meshula-net-archive/posts/post138.html>
- NVIDIA Shader Library, NVIDIA Developer Zone: <http://developer.download.nvidia.com/shaderlibrary/webpages/shader_library.html>
- About Shading, Highlighting and Coloring Faces, Autodesk Knowledge Network: <https://knowledge.autodesk.com/support/autocad/learn-explore/caas/CloudHelp/cloudhelp/2016/ENU/AutoCAD-Core/files/GUID-C865EEE9-DF5E-4BFF-87A7-1E8130F68AC6-htm.html>
- Proceedings of the 5th international symposium on Non-photorealistic animation and rendering, ACM: <http://www.valvesoftware.com/publications/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf>

---
Text from Wikipedia, "Gooch shading", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1373738289), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
