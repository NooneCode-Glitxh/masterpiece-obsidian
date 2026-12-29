---
type: idea
words: 374
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1385151610"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-12
made: build.py
aliases:
  - "Unbiased rendering"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/GermanCountryRoad_by_David_Gudelius.jpg/500px-GermanCountryRoad_by_David_Gudelius.jpg"
---

# Unbiased rendering

![Unbiased rendering|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ab/GermanCountryRoad_by_David_Gudelius.jpg/500px-GermanCountryRoad_by_David_Gudelius.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:GermanCountryRoad_by_David_Gudelius.jpg)*

In computer graphics, **unbiased rendering** or **photorealistic rendering** are [[Rendering (computer graphics)|rendering]] techniques that avoid systematic errors, or statistical bias, in computing an image's radiance. Bias in this context means inaccuracies like dimmer light or missing effects such as soft shadows, caused by approximations. Unbiased methods, such as [[Path tracing|path tracing]] and its derivatives, simulate real-world lighting and [[Shading|shading]] with full physical accuracy. In contrast, biased methods, including traditional [[Ray tracing (graphics)|ray tracing]], sacrifice precision for speed by using approximations that introduce errors—often seen as blur. This blur reduces variance (random noise) by averaging light samples, enabling faster computation with fewer samples needed for a clean image.

## Mathematical definition

In mathematical terms, an unbiased estimator's expected value (E) is the population mean, regardless of the number of observations. The Errors in an image produced by unbiased rendering are due to random statistical variance, which appears as high-frequency noise. Variance in this context decreases by n (standard deviation decreases by n) for n data points. Consequently, four times as much data is required to halve the standard deviation of the error, making unbiased rendering less suitable for real-time or interactive applications. An image that appears noiseless and smooth from an unbiased renderer is probabilistically correct.

## Caustics example

An unbiased technique, like path tracing, cannot consider all possible light paths due to their infinite number. It may not select ideal paths for a given [[Rendering (computer graphics)|render]], as this would introduce bias. For example, path tracing struggles with caustics from a point light source because it is unlikely to randomly generate the exact path needed for accurate reflection.

On the other hand, progressive [[Photon mapping|photon mapping]] (PPM), a biased technique, handles caustics effectively. Although biased, PPM is consistent, meaning that as the number of samples increases to infinity, the bias error approaches zero, and the probability that the estimate is correct reaches one.

## List of unbiased rendering methods

- [[Path tracing]]
- [[Path tracing|Bidirectional path tracing]]
- [[Metropolis light transport]] and the related "energy redistribution path tracing" (ESPT)

## List of unbiased renderers

- Arion
- Arnold
- Cycles
- Kerkythea
- LuxRender
- Mantra
- Maxwell Render
- Octane Render
- Fstorm Render (external link)

## See also

- [[Global illumination]] (GI)
- Physically based rendering (PBR)
- [[Non-photorealistic rendering]] (NPR)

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

- Bias in Rendering: <https://www.cs.cmu.edu/~kmcrane/Projects/Other/BiasInRendering.pdf>
- Mastering Path Tracing and 3D Rendering: <https://3drenderingpro.com/path-tracing-and-3d-rendering/>

---
Text from Wikipedia, "Unbiased rendering", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1385151610), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
