---
type: idea
words: 1074
sources: 12
source: "https://en.wikipedia.org/w/index.php?oldid=1334921927"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-01-26
made: build.py
aliases:
  - "Wave nonlinearity"
---

# Wave nonlinearity

The nonlinearity of surface gravity waves refers to their deviations from a sinusoidal shape. In the fields of physical oceanography and coastal engineering, the two categories of nonlinearity are skewness and asymmetry. Wave skewness and asymmetry occur when waves encounter an opposing [[Current (fluid)|current]] or a shallow area. As waves shoal in the nearshore zone, in addition to their wavelength and height changing, their asymmetry and skewness also change. Wave skewness and asymmetry are often implicated in ocean engineering and coastal engineering for the modelling of random [[Sea state|sea state]]s, in particular regarding the distribution of [[Wave height|wave height]], wavelength and crest length. For practical engineering purposes, it is important to know the probability of these wave characteristics in seas and oceans at a given place and time. This knowledge is crucial for the prediction of [[Rogue wave|extreme waves]], which are a danger for ships and offshore structures. Satellite altimeter Envisat RA-2 data shows geographically coherent skewness fields in the ocean and from the data has been concluded that large values of skewness occur primarily in regions of large [[Significant wave height|significant wave height]].

At the nearshore zone, skewness and asymmetry of surface gravity waves are the main drivers for sediment transport.

## Skewness and asymmetry

Sinusoidal waves (or linear waves) are waves having equal height and duration during the crest and the trough, and they can be mirrored in both the crest and the trough. Due to Non-linear effects, waves can transform from sinusoidal to a skewed and asymmetric shape.

### Skewed waves

In probability theory and statistics, skewness refers to a distortion or asymmetry that deviates from a normal distribution. Waves that are asymmetric along the horizontal axis are called skewed waves. Asymmetry along the horizontal axis indicates that the wave crest deviates from the wave trough in terms of duration and height. Generally, skewed waves have a short and high wave crest and a long and flat wave trough. A skewed wave shape results in larger orbital velocities under the wave crest compared to smaller orbital velocities under the wave trough. For waves having the same velocity variance, the ones with higher skewness result in a larger net sediment transport.

### Asymmetric waves

Waves that are asymmetric along the vertical axis are referred to as asymmetric waves. Wave asymmetry indicates the leaning forward or backward of the wave, with a steep front face and a gentle rear face. A steep front correlates with an upward tilt, a steep back is correlated with a downward tilt. The duration and height of the wave-crest equal the duration and height of the wave-trough. An asymmetric wave shape results in a larger acceleration between trough and crest and a smaller acceleration between crest and trough.

### Mathematical description

Skewness (Sk) and asymmetry (As) are measures of the wave nonlinearity and can be described in terms of the following parameters:

In which:
- is the zero-mean wave surface elevation
- is the Hilbert transform
- the angle brackets indicate averaging over many waves

Values for the skewness are positive with typical values between 0 and 1, where values of 1 indicate high skewness. Values for asymmetry are negative with typical values between -1.5 and 0, where values of -1.5 indicate high asymmetry.

## Ursell number

The Ursell number, named after Fritz Ursell, relates the skewness and asymmetry and quantifies the degree of sea surface elevation nonlinearity. Ruessink et al. defined the Ursell number as:

,

where is the local [[Significant wave height|significant wave height]], is the local wavenumber and is the mean water depth.

The skewness and asymmetry at a certain location nearshore can be predicted from the Ursell number by:

For small Ursell numbers, the skewness and asymmetry both approach zero and the waves have a sinusoidal shape, and thus waves having small Ursell numbers do not result in net sediment transport. For , the skewness is maximum and the asymmetry is small and the waves have a skewed shape. For large Ursell numbers, the skewness approaches 0 and the asymmetry is maximum, resulting in an asymmetric wave shape. In this way, if the wave shape is known, the Ursell number can be predicted and consequently the size and direction of sediment transport at a certain location can be predicted.

## Impact on sediment transport

The nearshore zone is divided into the shoaling zone, [[Surf zone|surf zone]] and swash zone. In the shoaling zone, the wave nonlinearity increases due to the decreasing depth and the sinusoidal waves approaching the coast will transform into skewed waves. As waves propagate further towards the coast, the wave shape becomes more asymmetric due to [[Breaking wave|wave breaking]] in the surf zone until the waves run up on the beach in the swash zone.

Skewness and asymmetry are not only observed in the shape of the wave, but also in the orbital velocity profiles beneath the waves. The skewed and asymmetric velocity profiles have important implications for sediment transport in shallow conditions, where it both affects the bedload transport as the suspended load transport. Skewed waves have higher flow velocities under the crest of the waves than under the trough, resulting in a net onshore sediment transport as the high velocities under the crest are much more capable of moving large sediments. Beneath waves with high asymmetry, the change from onshore to offshore flow is more gradual than from offshore to onshore, where sediments are stirred up during peaks in offshore velocity and are transported onshore because of the sudden change in flow direction. The local sediment transport generates nearshore bar formation and provides a mechanism for the generation of three-dimensional features such as [[Rip current|rip current]]s and rhythmic bars.

## Models including wave skewness and asymmetry

Two different approaches exist to include wave shape in models: the phase-averaged approach and the phase-resolving approach. With the phase-averaged approach, wave skewness and asymmetry are included based on parameterizations. Phase-averaged models incorporate the evolution of wave frequency and direction in space and time of the wave spectrum. Examples of these kinds of models are [[Wind wave model|WAVEWATCH3]] (NOAA) and SWAN (TU Delft). WAVEWATCH3 is a global [[Wind wave model|wave forecasting]] model with a focus on the deep ocean. SWAN is a nearshore model and mainly has coastal applications. Advantages of phase-averaged models are that they compute wave characteristics over a large domain, they are fast and they can be coupled to sediment transport models, which is an efficient tool to study morphodynamics.

## See also

- [[Infragravity wave]]s
- Wind waves
- Wind stress
- Sediment transport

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

- The effects of currents on wave nonlinearities, TU Delft: <https://repository.tudelft.nl/islandora/object/uuid%3Ab19d57c1-e7ea-457e-997e-f02c42387b52>
- Parametrization of orbital velocity asymmetries of shoaling and breaking waves using bispectral analysis: <https://www.sciencedirect.com/science/article/abs/pii/037838399500007X>
- Modeling sediment transport beneath skewed asymmetric waves above a plane bed: <https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2009JC005416>
- Transport rate under irregular sheet flow conditions: <https://www.sciencedirect.com/science/article/abs/pii/S0378383998000349>
- Reproductive skew and relatedness in social groups of European badgers, Meles meles: <https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1365-294X.2008.03708.x>
- The long-wave paradox in the theory of gravity waves: <https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/longwave-paradox-in-the-theory-of-gravity-waves/5A178FB13BD7B9C3314A49A495A860DB>
- On the parameterization of the free-stream non-linear wave orbital motion in nearshore morphodynamic models: <https://www.sciencedirect.com/science/article/abs/pii/S0378383912000488>
- Observations of velocities, sand concentrations, and fluxes under velocity-asymmetric oscillatory flows: <https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2010JC006443>
- Sand motion induced by oscillatory flows: Sheet flow and vortex ripples: <https://doi.org/10.1080/14685240802220009>

---
Text from Wikipedia, "Wave nonlinearity", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1334921927), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
