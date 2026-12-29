---
type: idea
words: 762
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1390660664"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-10
made: build.py
aliases:
  - "Significant wave height"
---

# Significant wave height

In physical oceanography, the **significant wave height** (**SWH**, **HTSGW** or *H*s)

is defined traditionally as the mean *[[Wave height|wave height]]* (trough to crest) of the highest third of the waves (*H*1/3). It is usually defined as four times the standard deviation of the [[Surface elevation|surface elevation]] – or equivalently as four times the square root of the zeroth-order moment (area) of the *wave spectrum*. The symbol *H*m0 is usually used for that latter definition. The significant wave height (Hs) may thus refer to *H*m0 or *H*1/3; the difference in magnitude between the two definitions is only a few percent.

SWH is used to characterize *[[Sea state|sea state]]*, including winds and swell.

## Origin and definition

The original definition resulted from work by the oceanographer Walter Munk during World War II. The significant wave height was intended to mathematically express the height estimated by a "trained observer". It is commonly used as a measure of the height of ocean waves.

### Time domain definition

Significant wave height *H*1/3, or *H**'s* or *H**'sig*, as determined in the time domain, directly from the time series of the surface elevation, is defined as the average height of that one-third of the *N* measured waves having the greatest heights: where *H*m represents the individual wave heights, sorted into descending order of height as *m* increases from 1 to *N*. Only the highest one-third is used, since this corresponds best with visual observations of experienced mariners, whose vision apparently focuses on the higher waves.

### Frequency domain definition

Significant wave height *H*m0, defined in the frequency domain, is used both for measured and forecasted wave variance spectra. Most easily, it is defined in terms of the variance *m*0 or standard deviation *σ**'η* of the surface elevation: where *m*0, the zeroth-moment of the variance spectrum, is obtained by integration of the variance spectrum. In case of a measurement, the standard deviation *σ**'η* is the easiest and most accurate statistic to be used.

## Statistical distribution of the heights of individual waves

Significant wave height, scientifically represented as *H*s or *H*sig, is an important parameter for the statistical distribution of ocean waves. The most common waves are lower in height than *H*s, so significant waves do not occur constantly. In addition, many waves are higher than the significant wave.

Generally, the statistical distribution of the individual wave heights is well approximated by a Rayleigh distribution. For example, given that *H*s is 10 m, statistically:

- 1 in 10 will be larger than 10.7 m
- 1 in 100 will be larger than 15.1 m
- 1 in 1000 will be larger than 18.6 m

This implies that one might encounter a wave that is roughly double the significant wave height. However, in rapidly changing conditions, the disparity between the significant wave height and the largest individual waves might be even larger.

### Other statistics

Other statistical measures of the wave height are also widely used. The RMS wave height, which is defined as square root of the average of the squares of all wave heights, is approximately equal to *H*s divided by 1.4.

For example, according to the Irish Marine Institute:

## Measurement

Although most measuring devices estimate the significant wave height from a wave spectrum, satellite radar altimeters are unique in measuring directly the significant wave height thanks to the different time of return from wave crests and troughs within the area illuminated by the radar. The maximum ever measured wave height from a satellite is 20.1 m during a North Atlantic storm in 2011.

## Weather forecasts

The World Meteorological Organization stipulates that certain countries are responsible for providing weather forecasts for the world's oceans. These respective countries' meteorological offices are called Regional Specialized Meteorological Centers, or RSMCs. In their weather products, they give ocean wave height forecasts in significant wave height. In the United States, NOAA's National Weather Service is the RSMC for a portion of the North Atlantic, and a portion of the North Pacific. The Ocean Prediction Center and the Tropical Prediction Center's Tropical Analysis and Forecast Branch (TAFB) issue these forecasts.

RSMCs use [[Wind wave model|wind-wave models]] as tools to help predict the sea conditions. In the U.S., [[Wind wave model|NOAA's Wavewatch III model]] is used heavily.

## Generalization to wave systems

A *significant wave height* is also defined similarly, from the *wave spectrum*, for the different systems that make up the sea. We then have a *significant wave height* for the wind-sea or for a particular swell.

## See also

- Ocean Prediction Center
- [[Rogue wave]] – a wave of over twice the significant wave height
- [[Sea state]]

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

- About earth :: A global map of wind, weather, and ocean conditions: <https://earth.nullschool.net/about.html#waves>
- Biology and the Mechanics of Wave-swept Shores, Princeton University Press: <https://archive.org/details/biologymechanics0000denn/page/76>
- Report on Weather Buoy Readings During December Storm — 6th to 11th December, Irish Marine Institute: <https://www.marine.ie/home/aboutus/newsroom/NewsArchive/2007/ResultsofWeatherBuoyReadings.htm>
- Phenomenal Sea States and Swell from a North Atlantic Storm in February 2011: A Comprehensive Analysis: <https://archimer.ifremer.fr/doc/00094/20538/>

---
Text from Wikipedia, "Significant wave height", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1390660664), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
