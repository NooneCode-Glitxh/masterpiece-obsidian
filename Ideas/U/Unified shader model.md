---
type: idea
words: 621
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1383609533"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-03
made: build.py
aliases:
  - "Unified shader model"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/Unified_shader_model.svg/500px-Unified_shader_model.svg.png"
---

# Unified shader model

![Unified shader model|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/Unified_shader_model.svg/500px-Unified_shader_model.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Unified_shader_model.svg)*

In the field of 3D computer graphics, the **unified shader model** (known in Direct3D 10 as "Shader Model 4.0") refers to a form of [[Shader|shader]] hardware in a graphical processing unit (GPU) where all of the shader stages in the rendering [[Graphics pipeline|pipeline]] (geometry, vertex, pixel, etc.) have the same capabilities. They can all read textures and buffers, and they use instruction sets that are almost identical.

## History

Earlier GPUs generally included two types of shader hardware, with the *vertex shaders* having considerably more instructions than the simpler *pixel shaders*. This lowered the cost of implementation of the GPU as a whole, and allowed more shaders in total on a single unit. This was at the cost of making the system less flexible, and sometimes leaving one set of shaders idle if the workload used one more than the other. As improvements in fabrication continued, this distinction became less useful. ATI Technologies introduced a unified architecture on the hardware they developed for the Xbox 360. Nvidia quickly followed with their Tesla design. AMD introduced a unified shader in card form two years later in the TeraScale line. The concept has been universal since then.

Early shader abstractions (such as Shader Model 1.x) used very different instruction sets for vertex shaders and pixel shaders, with vertex shaders having a much more flexible instruction set. Later shader models (such as Shader Model 2.x and 3.0) reduced these differences, approaching a unified shader model. Even in a unified model, instruction sets may not be completely identical between different shader types; different shader stages may retain a few distinctions. Fragment shaders (pixel shaders) can compute implicit texture coordinate gradients, while geometry shaders can emit rendering primitives.

## Unified shader architecture

**Unified shader architecture** (or **unified shading architecture**) is a hardware design by which all shader processing units of a piece of graphics hardware are capable of handling any type of shading tasks. Most often Unified Shading Architecture hardware is composed of an array of computing units and some form of dynamic scheduling/load balancing system that ensures that all of the computational units are kept working as often as possible.

Unified shader architecture allows for more flexible use of graphics rendering hardware. For example, in a situation with a heavy geometry workload, the system could allocate most computing units to run vertex shaders and geometry shaders. In cases with a lighter vertex workload and a heavier pixel workload, more computing units could be allocated to run pixel shaders.

While unified shader architecture hardware and unified shader model programming interfaces are not a requirement for each other, a unified architecture is most sensible when designing hardware intended to support an API offering a unified shader model.

OpenGL 3.0 (which offers a unified shader model) can still be implemented on hardware that does not have unified shader architecture. Similarly, hardware that supported non unified shader model APIs could be based on a unified shader architecture, as is the case with Xenos graphics chip in Xbox 360, for example.

OpenGL ES introduced unified shader model since OpenGL ES 2.0.

The unified shader architecture was introduced with the Nvidia GeForce 8 series, ATI Radeon HD 2000 series, S3 Chrome 400, Intel GMA X3000 series, Xbox 360's GPU, Qualcomm Adreno 200 series, Mali Midgard, PowerVR SGX GPUs and is used in all subsequent series.

For example, the unified shader is referred as "CUDA core", "unified shader core" or "shader core" on NVIDIA GPUs, and is referred as "ALU core" on Intel GPUs.

## Architectures

**Nvidia**
- Tesla
- Fermi
- Kepler
- Maxwell
- Pascal
- Volta
- Turing
- Ampere
- Ada Lovelace
- Blackwell

**Intel**
- Intel Arc

**ATI/AMD**
- TeraScale
- Graphics Core Next
- RDNA
- CDNA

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

- Common Shader Core (DirectX HLSL), Microsoft: <https://msdn.microsoft.com/en-us/library/bb509580(VS.85).aspx>
- GeForce 8800 GTX: 3D Architecture Overview, ExtremeTech: <http://www.extremetech.com/computing/73206-geforce-8800-gtx-3d-architecture-overview/2>
- Qualcomm Documentation, docs.qualcomm.com: <https://docs.qualcomm.com/doc/80-78185-2/topic/overview.html>

---
Text from Wikipedia, "Unified shader model", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1383609533), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
