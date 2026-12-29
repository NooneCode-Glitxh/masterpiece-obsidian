---
type: idea
words: 157
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1355309068"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-21
made: build.py
aliases:
  - "Screen space directional occlusion"
---

# Screen space directional occlusion

**Screen space directional occlusion** (**SSDO**) is a computer graphics technique enhancing [[Screen space ambient occlusion|screen space ambient occlusion]] (SSAO) by taking direction into account to sample the [[Shading|ambient light]] (both the light coming directly at an object, as well as the light reflected off of the object directly behind it), to better approximate [[Global illumination|global illumination]]. SSDO was introduced by Tobias Ritschel, Thorsten Grosch, and Hans-Peter Seidel in their 2009 ACM Symposium on Interactive 3D Graphics and Games paper *Approximating dynamic global illumination in image space*, which describes it as extending SSAO to directional occlusion with one diffuse indirect bounce of light; later literature notes that SSDO still suffers from common screen-space artifacts such as noise and banding.

## Method

The original SSDO paper describes a two-pass screen-space approach, with one pass for direct lighting and a second pass for indirect bounces. Later literature describes SSDO as assuming a general shadowing direction that allows color bleeding and a single light bounce.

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

- What is Ambient Occlusion? Does it Matter in Games?: <https://thewiredshopper.com/ambient-occlusion/?nonitro=1>
- SSDO: Screen Space Directional Occlusion | Geeks3D: <https://www.geeks3d.com/20100619/ssdo-screen-space-directional-occlusion/>
- Approximating dynamic global illumination in image space, Drexel University: <https://www.cs.drexel.edu/~david/Classes/Papers/SSDO.pdf>
- Deferred Screen Space Directional Occlusion: <https://kayru.org/articles/dssdo/>
- Tobias Ritschel, University College London: <https://www.homepages.ucl.ac.uk/~ucactri/>
- Optimization of screen-space directional occlusion algorithms, CoLab / Open Physics: <https://colab.ws/articles/10.1515/phys-2019-0054>
- Screen-Space Ambient Occlusion Using A-buffer Techniques, RWTH Aachen University / IEEE CAD/Graphics 2013: <https://animation.rwth-aachen.de/media/papers/2013-CADGraphics-MultilayerAO.pdf>

---
Text from Wikipedia, "Screen space directional occlusion", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1355309068), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
