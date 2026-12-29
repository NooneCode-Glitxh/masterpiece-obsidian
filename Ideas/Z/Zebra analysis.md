---
type: idea
words: 120
sources: 6
source: "https://en.wikipedia.org/w/index.php?oldid=1358965757"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-12
made: build.py
aliases:
  - "Zebra analysis"
image: "https://upload.wikimedia.org/wikipedia/commons/e/e2/Zebra_striped_surface.png"
---

# Zebra analysis

![Zebra analysis|360](https://upload.wikimedia.org/wikipedia/commons/e/e2/Zebra_striped_surface.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Zebra_striped_surface.png)*

**Zebra analysis**, or **zebra striping**, is a diagnostic [[Shading|shading]] technique used in computer graphics to visualize curvature on smooth surfaces. It is primarily used for computer-aided design (CAD), where it helps checking that surfaces meet smoothly. It is a simulation of the visual effect of placing an object in a tunnel lit by parallel rows of lights, or a perfectly reflecting object in a room with striped walls.

## Implementation

Zebra striping has been implemented in a number of CAD and non-CAD products, including (but not limited to) Fusion 360, Autodesk Inventor, AutoCAD, Rhinoceros 3D, Onshape, and SolidWorks. It can be implemented as an environment map using radiating pie wedges as the source texture.

## See also

- Level-set method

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

- Zebra Analysis reference, Fusion Help: <https://help.autodesk.com/view/fusion360/ENU/?guid=GUID-650F81AF-3744-460B-87DE-F2082E86FE5C>
- To Analyze Smoothness, Autodesk Inventor 2023: <https://help.autodesk.com/view/INVNTOR/2023/ENU/?guid=GUID-E4036468-EACB-463B-961F-B33765C5D699>
- About Analyzing Surface Continuity With Zebra Analysis, Autodesk AutoCAD 2024: <https://help.autodesk.com/view/ACD/2024/ENU/?guid=GUID-82E5989F-C943-49A6-A6C6-834B81CC203B>
- Zebra, docs.mcneel.com: <https://docs.mcneel.com/rhino/6/help/en-us/commands/zebra.htm>
- Zebra Stripes - Onshape Help, cad.onshape.com/help/: <https://cad.onshape.com/help/Content/View/zebra_stripes.htm>
- Zebra Stripes - 2020 - SOLIDWORKS Help, help.solidworks.com: <https://help.solidworks.com/2020/English/SolidWorks/sldworks/c_zebra_stripes.htm>

---
Text from Wikipedia, "Zebra analysis", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1358965757), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
