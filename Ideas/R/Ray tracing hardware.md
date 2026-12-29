---
type: idea
words: 1031
sources: 32
source: "https://en.wikipedia.org/w/index.php?oldid=1384343737"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-07
made: build.py
aliases:
  - "Ray tracing hardware"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Quake_Wars_Ray_Traced.ogv/500px-Quake_Wars_Ray_Traced.ogv.jpg"
---

# Ray tracing hardware

![Ray tracing hardware|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/d/dd/Quake_Wars_Ray_Traced.ogv/500px-Quake_Wars_Ray_Traced.ogv.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Quake_Wars_Ray_Traced.ogv)*

**Ray tracing hardware** is application specific computer hardware designed for acceleration of [[Ray tracing (graphics)|ray tracing]] calculations, especially real-time raytracing of graphics for interactive applications.

## Ray tracing and rasterization

The problem of rendering 3D graphics can be conceptually presented as finding all intersections between a set of "primitives" (typically triangles or polygons) and a set of "rays" (typically one or more per pixel).

Up to the 2010s, mass market graphic acceleration boards, called graphics processing units (GPUs), used rasterization algorithms. The [[Ray tracing (graphics)|ray tracing]] algorithm solves the [[Rendering (computer graphics)|rendering]] problem in a different way. In each step, it finds all intersections of a ray with a set of relevant primitives of the scene.

Both approaches have their own benefits and drawbacks. Rasterization can be performed using devices based on a stream computing model, one triangle at the time, and access to the complete scene is needed only once. The drawback of rasterization is that non-local effects, required for an accurate simulation of a scene, such as reflections and shadows are difficult; and refractions nearly impossible to compute.

The ray tracing algorithm is inherently suitable for scaling by parallelization of individual ray renders. However, anything other than ray casting requires recursion of the ray tracing algorithm (and random access to the scene graph) to complete their analysis, since reflected, refracted, and scattered rays require that various parts of the scene be re-accessed in a way not easily predicted. But it can easily compute various kinds of physically correct effects, providing much more realistic impression than rasterization.

The complexity of a well implemented ray tracing algorithm scales logarithmically; this is due to objects (triangles and collections of triangles) being placed into BSP trees or similar structures, and only being analyzed if a ray intersects with the bounding volume of the binary space partition.

## Implementations

Various implementations of ray tracing hardware have been created, both experimental and commercial:
- (1995) Advanced Rendering Technology (ART) founded in Cambridge, UK, based on a 1994 PhD thesis, to produce dedicated ray tracing silicon (initially the "AR250" chip, which accelerated ray-triangle intersection, bounding box traversal and shading), using a "RenderDrive" networked accelerator for off-line rendering. Products were first shipped to customers in 1998. Software provided integration with Autodesk Maya and Max data formats, and utilized the Renderman scene description language for sending data to the processors (the .RIB or Renderman Interface Bytestream file format). The original AR250 was described as "the first time ray-tracing has been reduced to a single-chip design", achieving ray-tracing performance at "15 times the speed of a 266-MHz Pentium II processor". ART experienced difficulties at the turn of the century and was acquired by "ART VPS", co-founded by one of ART's founders. As of 2010, ART-VPS no longer produces ray tracing hardware but continues to produce rendering software.
- (1996) Researchers at Princeton university proposed using DSPs to build a hardware unit for ray tracing acceleration, named "TigerSHARK".
- (1999-2002) Implementations of [[Volume rendering|volume rendering]] using ray tracing algorithms on custom hardware were carried out in 1999 by Hanspeter Pfister and researchers at Mitsubishi Electric Research Laboratories with the vg500 / VolumePro ASIC based system and in 2002 with FPGAs by researchers at the University of Tübingen with VIZARD II
- (2002) The computer graphics laboratory at Saarland University headed by Dr.-Ing. Philipp Slusallek has produced prototype ray tracing hardware including the FPGA based fixed function data driven SaarCOR (Saarbrücken's Coherence Optimized Ray Tracer) chip and a more advanced programmable (2005) processor, the Ray Processing Unit (RPU)
- (2009–2010) Intel showcased their prototype "Larrabee" GPU and Knights Ferry MIC, both built around x86 general-purpose manycore processors, at the Intel Developer Forum in 2009 with a demonstration of real-time raytracing.
- (2009) Caustic Graphics produced a plug in card, the "CausticOne", that accelerated [[Global illumination|global illumination]] and other ray based rendering processes when coupled to a PC CPU and GPU. The hardware is designed to organize scattered rays (typically produced by global illumination problems) into more coherent sets (lower spatial or angular spread) for further processing by an external processor.
- (2010-2011) Siliconarts developed a dedicated real-time ray tracing hardware (2010). RayCore, which is the world's first real-time ray tracing semiconductor IP, was announced in 2011.
- (2013) Imagination Technologies, after acquiring Caustic Graphics, produced the Caustic Professional's R2500 and R2100 plug in cards containing RT2 ray trace units (RTUs). Each RTU was capable of calculating up to 50 million incoherent rays per second.
- (2014) Imagination Technologies announced the PowerVR Wizard family and its first GR6500 implementation, a GPU for mobile and embedded uses with hardware-accelerated ray tracing and a dedicated ray-tracing unit (RTU).
- (2018, January) Nvidia, partnering with Microsoft DirectX, announced the Nvidia RTX developer library, which promised fast GPU software ray tracing solutions in the Volta-generation GPUs.
- (2018, September) Nvidia introduced their GeForce RTX and Quadro RTX GPUs, based on the Turing architecture, with hardware-accelerated ray tracing using a separate functional block, publicly called an "RT core". This unit is somewhat comparable to a texture unit in size, latency, and interface to the processor core. The unit features BVH traversal, compressed BVH node decompression, ray-AABB intersection testing, and ray-triangle intersection testing. The GeForce RTX 2080 and 2080 Ti became the first consumer-oriented brand of graphics card that can perform ray tracing in real time.
- (2020) AMD announced further information regarding the "refresh" of the RDNA micro-architecture. According to the company, the RDNA 2 micro-architecture supports real-time hardware accelerated ray tracing, consisting of BVH node decoding, ray-AABB intersection testing, and ray-triangle intersection testing.
- (2021) Imagination Technologies announced their IMG CXT GPU with hardware-accelerated ray tracing.
- (2022, January) Samsung announced their Exynos 2200 AP SoC with hardware-accelerated ray tracing based on the AMD RDNA2 GPU architecture.
- (2022, June) Arm announced their Immortalis-G715 with hardware-accelerated ray tracing.
- (2022, November) Qualcomm announced their Snapdragon 8 Gen 2 with hardware-accelerated ray tracing.
- (2022, December) Intel released the Arc Alchemist GPU, featuring ray tracing acceleration cores which perform comparatively with RTX 3000 series mid-range GPU.
- (2023) Apple announced their Apple A17 with hardware-accelerated ray tracing. A month later Apple announced the M3 chip family for Mac computers with support for hardware-accelerated ray tracing.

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

- Cold Chips: ARTs RenderDrive: <https://highperformancegraphics.org/wp-content/uploads/2018/Hot3D/HPG2018_RenderDrive.pdf>
- New 3D Engines Redefine the Market, Microprocessor Report: <https://archive.org/details/microprocessor-report-yrs-1992-2000/111202/page/n1/mode/1up>
- About ArtVPS, ArtVPS: <http://www.artvps.com/content/artvps>
- The vg500 Real-Time Ray-Casting ASIC, Mitsubishi Electric Research Laboratories: <https://old.hotchips.org/wp-content/uploads/hc_archives/hc11/3_Tue/hc99.s5.4.Pfister.pdf>
- The VolumePro Real-Time Ray-Casting System, Mitsubishi Electric: <http://people.csail.mit.edu/fredo/Book/Stuff/volumePro.pdf>
- VIZARD II: An FPGA-based Interactive Volume Rendering System, University of Tübingen / Philips Research Hamburg: <http://www.doggetts.org/michael/Meissner-2002-VIZARDII.pdf>
- SaarCOR - A Hardware-Architecture for Realtime Ray Tracing, Saarland University: <https://graphics.cg.uni-saarland.de/publications/schmittler2006.html>
- SaarCOR —A Hardware Architecture for Ray Tracing, Computer Graphics Group, Saarland University: <http://graphics.cg.uni-saarland.de/fileadmin/cguds/papers/2002/gh02/Schmittler-AHardwareArchitectureForRayTracing.pdf>
- RPU: A Programmable Ray Processing Unit for Realtime Ray Tracing, Saarland University: <http://graphics.cg.uni-saarland.de/fileadmin/cguds/papers/2005/rpu_siggraph/RPU_SIGGRAPH05.pdf>
- Sean Maloneys IDF 2009 Larrabee graphics demo - YouTube, www.youtube.com: <https://www.youtube.com/watch?v=G-FKBMct21g>
- Caustic Graphics Ray Tracing Acceleration Technology Review - PC Perspective, pcper.com: <https://pcper.com/2009/04/caustic-graphics-ray-tracing-acceleration-technology-review/3/>
- The future of ray tracing, reviewed: Caustics R2500 accelerator finally moves us towards real-time ray tracing, ExtremeTech: <http://www.extremetech.com/extreme/161074-the-future-of-ray-tracing-reviewed-caustics-r2500-accelerator-finally-moves-us-towards-real-time-ray-tracing>

---
Text from Wikipedia, "Ray tracing hardware", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1384343737), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
