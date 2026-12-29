---
type: idea
words: 280
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1344961386"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-03-23
made: build.py
aliases:
  - "Image-based lighting"
---

# Image-based lighting

**Image-based lighting** (**IBL**) is a 3D rendering technique which involves capturing an omnidirectional representation of real-world light information as an image, typically using a 360° camera. This image is then projected onto a dome or sphere analogously to environment mapping, and this is used to simulate the lighting for the objects in the scene. This allows highly detailed real-world lighting to be used to light a scene, instead of trying to accurately model illumination using an existing rendering technique.

Image-based lighting often uses high-dynamic-range imaging for greater realism, though this is not universal.

According to Fxguide, "Almost all modern rendering software offers some type of image-based lighting, though the exact terminology used in the system may vary."

Motion picture production makes use of image-based lighting, and it can be seen in movies like

*Monsters University*, *The Great Gatsby*, and *Iron Man 2*.

One reference capture technique, sometimes referred to as "wickmania" by camera technicians and VFX supervisors, involves shooting footage of two small spheres (one matte, one of a light-reflective material) on a physical set. This is used when the IBL will be later applied to an animated object or character that interacts with live objects or characters under the same lighting conditions.

Image-based lighting is also used in some video games as [[Video game console|video game console]]s and personal computers start to have the computational resources to render scenes in real time using this technique. This technique is used in:
- *[[Forza Motorsport 4]]*
- *[[Rise of the Tomb Raider]]*
- *Into the Stars*
- *[[Games/S/SuperTuxKart|SuperTuxKart]]*

Image-based lighting is also a built-in feature of the [[Crytek]] [[CryEngine]] video game engine.

## See also

- [[Ambient occlusion]]
- Cube mapping
- Relighting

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

- Image-Based Lighting, Institute for Creative Technologies: <http://ict.usc.edu/pubs/Image-Based%20Lighting.pdf>
- The Art of Rendering, Fxguide: <https://www.fxguide.com/featured/the-art-of-rendering/>
- The State of Rendering - Part 1, Fxguide: <https://www.fxguide.com/featured/the-state-of-rendering/#IBL>
- Tech Analysis: Forza Motorsport 4, Eurogamer: <http://www.eurogamer.net/articles/digitalfoundry-tech-analysis-forza-motorsport-4?page=2>
- Rise of the Tomb Raider, Kotaku: <http://kotaku.com/rise-of-the-tomb-raider-pc-benchmarks-steep-demands-1756350619>
- INTO THE STARS: THE DEVELOPMENT JOURNEY, 80 Level: <http://80.lv/articles/into-the-stars-the-development-journey/>
- Antarctica: Overview, SuperTuxKart.net: <https://supertuxkart.net/Antarctica:_Overview>
- Engine firm highlights key features of its powerful game-making technology, Develop (UK magazine): <http://www.develop-online.net/news/video-crytek-s-gdc-2015-tech-showcase/0203949>

---
Text from Wikipedia, "Image-based lighting", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1344961386), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
