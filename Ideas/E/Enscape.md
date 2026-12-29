---
type: idea
words: 337
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1390592170"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-10
made: build.py
aliases:
  - "Enscape"
---

# Enscape

**Enscape** is a commercial real-time [[Rendering (computer graphics)|rendering]] and virtual reality plugin. It is mainly used in the architecture, engineering, and construction fields for real-time visualization, interactive design reviews, and client communication. It is developed and maintained by Chaos, whose headquarters are based in Karlsruhe, Germany.

In 2022, Enscape's developer, Enscape GmbH, merged with Chaos, developer of the rendering software V-Ray.

## Overview

The main focus of Enscape lies in the calculation of realistic visualizations of architecture with low operating complexity. A real-time method is applied to achieve higher iteration speeds at the planning project by reducing waiting times. The respective CAD model is used, for example, to derive a virtual reality simulation.

Enscape uses OpenGL 4.4 and Vulkan and provides photorealistic representations of the underlying CAD models. With the help of a path-tracing procedure and physically based material models, the global illumination can be visualized realistically.

The following design solutions are currently supported:

- Revit
- SketchUp
- Rhinoceros 3D
- ArchiCAD
- Vectorworks
- ReluxDesktop

## Special Features of the Renderer

- Enscape is based on the self-developed renderer optimized for architectural visualization
- GPU controlled rendering technologies are used to display all architectural project sizes without loss of detail (e.g. by LOD [level of detail])
- Hybrid ray tracing to simulate physically correct indirect lighting and reflection, combining image-based screen space techniques with BVH based global data structures
- Global lighting calculations can thus be performed very quickly and largely independently of the complexity of the project
- Real-time rendering: Design changes can be viewed instantly, in one workflow, through a rendering window linked to the live model.
- Bi-directional sync: Updates can be seen instantly in Enscape and in the original scene. Changes made in the model or in Enscape sync both ways.
- AI-powered ideation: Creative directions can be explored with the Veras integration.
- AI-enhanced scene enrichment: Scenes can be enhanced and adjusted for higher-quality and more accurate visuals.
- AI image upscaler: Low-resolution drafts or renders can be upscaled up to 16K.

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

- Chaos and Enscape to Merge, Backed by TA Associates and LEA Partners, Yahoo! Finance: <https://finance.yahoo.com/news/chaos-enscape-merge-backed-ta-060000317.html>
- System Requirements - Enscape: <https://enscape3d.com/knowledgebase/system-requirements/>
- Deferred Hybrid Path Tracing. In: Haines E., Akenine-Möller T. (eds) Ray Tracing Gems., Apress, Berkeley, CA: <http://www.oapen.org/download/?type=document&docid=1007324>
- ReluxNet, relux.com: <https://relux.com/en/release-notes.html>
- Deferred Path Tracing By Enscape, GPUOpen: <https://gpuopen.com/deferred-path-tracing-enscape/>

---
Text from Wikipedia, "Enscape", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390592170), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
