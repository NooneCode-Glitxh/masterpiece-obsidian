---
type: idea
words: 346
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1388543110"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Wave height"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/Sine_wave_amplitude.svg/500px-Sine_wave_amplitude.svg.png"
---

# Wave height

![Wave height|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/8/84/Sine_wave_amplitude.svg/500px-Sine_wave_amplitude.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Sine_wave_amplitude.svg)*

In [[Fluid dynamics|fluid dynamics]], the **wave height** of a surface wave is the difference between the [[Surface elevation|elevations]] of a crest and a neighboring trough. *Wave height* is a term used by mariners, as well as in coastal, ocean and naval engineering.

At sea, the term *[[Significant wave height|significant wave height]]* is used as a means to introduce a well-defined and standardized statistic to denote the characteristic height of the random waves in a *[[Sea state|sea state]]*, including [[Wind wave|wind sea]] and swell. It is defined in such a way that it more or less corresponds to what a mariner observes when estimating visually the average wave height.

## Definitions

Depending on context, wave height may be defined in different ways:

- For a sine wave, the wave height *H* is twice the amplitude (i.e., the *peak-to-peak amplitude*):
- For a periodic wave, it is simply the difference between the maximum and minimum of the [[Surface elevation|surface elevation]] : with *c*p the phase speed (or propagation speed) of the wave. The sine wave is a specific case of a periodic wave.
- In random waves at sea, when the surface elevations are measured with a wave buoy, the individual wave height *H*m of each individual wave—with an integer label *m*, running from 1 to *N*, to denote its position in a sequence of *N* waves—is the difference in elevation between a wave crest and trough in that wave. For this to be possible, it is necessary to first split the measured time series of the surface elevation into individual waves. Commonly, an individual wave is denoted as the time interval between two successive downward-crossings through the average surface elevation (upward crossings might also be used). Then the individual wave height of each wave is again the difference between maximum and minimum elevation in the time interval of the wave under consideration.

### RMS wave height

Another wave-height statistic in common usage is the root-mean-square (or RMS) wave height *H*rms, defined as: with *H*m again denoting the individual wave heights in a certain time series.

## See also

- [[Sea state]]
- [[Wind wave]]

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

---
Text from Wikipedia, "Wave height", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388543110), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
