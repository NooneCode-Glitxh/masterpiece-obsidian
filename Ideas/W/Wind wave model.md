---
type: idea
words: 2779
sources: 17
source: "https://en.wikipedia.org/w/index.php?oldid=1388365555"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-27
made: build.py
aliases:
  - "Wind wave model"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c0/NOAA_Wavewatch_III_Sample_Forecast.gif/500px-NOAA_Wavewatch_III_Sample_Forecast.gif"
---

# Wind wave model

![Wind wave model|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c0/NOAA_Wavewatch_III_Sample_Forecast.gif/500px-NOAA_Wavewatch_III_Sample_Forecast.gif)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NOAA_Wavewatch_III_Sample_Forecast.gif)*

In [[Fluid dynamics|fluid dynamics]], **wind wave modeling** describes the effort to depict the [[Sea state|sea state]] and predict the evolution of the energy of wind waves using numerical techniques. These simulations consider atmospheric wind forcing, nonlinear wave interactions, and frictional dissipation, and they output statistics describing [[Wave height|wave height]]s, periods, and propagation directions for regional seas or global oceans. Such **wave hindcasts** and **wave forecasts** are extremely important for commercial interests on the high seas. For example, the shipping industry requires guidance for operational planning and tactical seakeeping purposes.

For the specific case of predicting wind wave statistics on the ocean, the term **ocean surface wave model** is used.

Other applications, in particular coastal engineering, have led to the developments of wind wave models specifically designed for coastal applications.

## Historical overview

Early forecasts of the [[Sea state|sea state]] were created manually based upon empirical relationships between the present state of the sea, the expected wind conditions, the fetch/duration, and the direction of the wave propagation. Alternatively, the swell part of the state has been forecasted as early as 1920 using remote observations.

During the 1950s and 1960s, much of the theoretical groundwork necessary for numerical descriptions of wave evolution was laid. For forecasting purposes, it was realized that the random nature of the sea state was best described by a spectral decomposition in which the energy of the waves was attributed to as many wave trains as necessary, each with a specific direction and period. This approach allowed to make combined forecasts of wind seas and swells. The first numerical model based on the spectral decomposition of the sea state was operated in 1956 by the French Weather Service, and focused on the North Atlantic. The 1970s saw the first operational, hemispheric wave model: the spectral wave ocean model (SWOM) at the Fleet Numerical Oceanography Center.

First generation wave models did not consider nonlinear wave interactions. Second generation models, available by the early 1980s, parameterized these interactions. They included the "coupled hybrid" and "coupled discrete" formulations. Third generation models explicitly represent all the physics relevant for the development of the sea state in two dimensions. The wave modeling project (WAM), an international effort, led to the refinement of modern wave modeling techniques during the decade 1984-1994.

Improvements included two-way coupling between wind and waves, assimilation of satellite wave data, and medium-range operational forecasting.

Wind wave models are used in the context of a forecasting or hindcasting system. Differences in model results arise (with decreasing order of importance) from: differences in wind and sea ice forcing, differences in parameterizations of physical processes, the use of data assimilation and associated methods, and the numerical techniques used to solve the wave energy evolution equation.

In the aftermath of World War II, the study of wave growth garnered significant attention. The global nature of the war, encompassing battles in the Pacific, Atlantic, and Mediterranean seas, necessitated the execution of landing operations on enemy-held coasts. Safe landing was paramount, given that choppy waters posed the danger of capsizing landing craft. Consequently, the precise forecasting of weather and wave conditions became essential, prompting the recruitment of meteorologists and oceanographers by the warring nations.

During this period, both Japan and the United States embarked on wave prediction research. In the U.S., comprehensive studies were carried out at the Scripps Institution of Oceanography affiliated with the University of California. Under the guidance of Harald Svedrup, Walter Munk devised an avant-garde wave calculation methodology for the United States Navy and later refined this approach for the Office of Naval Research.

This pioneering effort led to the creation of the [[Significant wave height|significant wave method]], which underwent subsequent refinements and data integrations. The method, in due course, came to be popularly referred to as the SMB method, an acronym derived from its founders Sverdrup, Munk, and Charles L. Bretschneider.

Between 1950 and 1980, various formulae were proposed. Given that two-dimensional field models had not been formulated during that time, studies were initiated in the Netherlands by Rijkswaterstaat and the Technische Adviescommissie voor de Waterkeringen (TAW - Technical Advisory Committee for Flood Defences) to discern the most appropriate formula to compute wave height at the base of a dike. This work concluded that the 1973 Bretschneider formula was the most suitable. However, subsequent studies by Young and Verhagen in 1997 suggested that adjusting certain coefficients enhanced the formula's efficacy in shallow water regions.

## General strategy

### Input

A wave model requires as initial conditions information describing the state of the sea. An analysis of the sea or ocean can be created through data assimilation, where observations such as buoy or satellite altimeter measurements are combined with a background guess from a previous forecast or climatology to create the best estimate of the ongoing conditions. In practice, many forecasting system rely only on the previous forecast, without any assimilation of observations.

A more critical input is the "forcing" by wind fields: a time-varying map of wind speed and directions. The most common sources of errors in wave model results are the errors in the wind field. Ocean currents can also be important, in particular in western boundary currents such as the Gulf Stream, Kuroshio or Agulhas current, or in coastal areas where tidal currents are strong. Waves are also affected by sea ice and icebergs, and all operational global wave models take at least the sea ice into account.

### Representation

The sea state is described as a spectrum; the sea surface can be decomposed into waves of varying frequencies using the principle of superposition. The waves are also separated by their direction of propagation. The model domain size can range from regional to the global ocean. Smaller domains can be nested within a global domain to provide higher resolution in a region of interest. The sea state evolves according to physical equations – based on a spectral representation of the conservation of wave action – which include: wave propagation / advection, refraction (by bathymetry and currents), [[Wave shoaling|shoaling]], and a source function which allows for wave energy to be augmented or diminished. The source function has at least three terms: wind forcing, nonlinear transfer, and dissipation by whitecapping. Wind data are typically provided from a separate atmospheric model from an operational weather forecasting center.

For intermediate water depths the effect of bottom friction should also be added. At ocean scales, the dissipation of swells - without breaking - is a very important term.

### Output

The output of a wind wave model is a description of the wave spectra, with amplitudes associated with each frequency and propagation direction. Results are typically summarized by the [[Significant wave height|significant wave height]], which is the average height of the one-third largest waves, and the period and propagation direction of the dominant wave.

### Coupled models

Wind waves also act to modify atmospheric properties through frictional drag of near-surface winds and heat fluxes. Two-way coupled models allow the wave activity to feed back upon the atmosphere. The European Centre for Medium-Range Weather Forecasts (ECMWF) coupled atmosphere-wave forecast system described below facilitates this through exchange of the Charnock parameter which controls the sea surface roughness. This allows the atmosphere to respond to changes in the surface roughness as the wind sea builds up or decays.

## Examples

### WAVEWATCH

The operational wave forecasting systems at NOAA are based on the WAVEWATCH III model. This system has a global domain of approximately 50 km resolution, with nested regional domains for the northern hemisphere oceanic basins at approximately 18 km and approximately 7 km resolution. Physics includes wave field refraction, nonlinear resonant interactions, sub-grid representations of unresolved islands, and dynamically updated ice coverage. Wind data is provided from the GDAS data assimilation system for the GFS weather model. Up to 2008, the model was limited to regions outside the surf zone where the waves are not strongly impacted by shallow depths.

The model can incorporate the effects of currents on waves from its early design by Hendrik Tolman in the 1990s, and is now extended for near shore applications.

### WAM

The wave model WAM was the first so-called third generation prognostic wave model where the two-dimensional wave spectrum was allowed to evolve freely (up to a cut-off frequency) with no constraints on the spectral shape. The model underwent a series of software updates from its inception in the late 1980s. The last official release is Cycle 4.5, maintained by the German Helmholtz Zentrum, Geesthacht.

ECMWF has incorporated WAM into its deterministic and ensemble forecasting system., known as the Integrated Forecast System (IFS). The model currently comprises 36 frequency bins and 36 propagation directions at an average spatial resolution of 25 km. The model has been coupled to the atmospheric component of IFS since 1998.

### Other models

Wind wave forecasts are issued regionally by Environment Canada.

Regional wave predictions are also produced by universities, such as Texas A&M University's use of the SWAN model (developed by Delft University of Technology) to forecast waves in the Gulf of Mexico.

Another model, CCHE2D-COAST is a processes-based integrated model which is capable of simulating coastal processes in different coasts with complex shorelines such as irregular wave deformation from offshore to onshore, nearshore currents induced by radiation stresses, wave set-up, wave set-down, sediment transport, and seabed morphological changes.

Other wind wave models include the U.S. Navy Standard Surf Model (NSSM).

## The formulae of Bretschneider, Wilson, and Young & Verhagen

For determining wave growth in deep waters subjected to prolonged [[Wind fetch|fetch]], the basic formula set is:

Where:

= gravitational acceleration (m/s2)

= significant wave height (m)

= significant wave period (s)

= wind speed (m/s)

The constants in these formulas are deduced from empirical data. Factoring in water depth, wind fetch, and storm duration complicates the equations considerably. However, the application of dimensionless values facilitates the identification of patterns for all these variables. The dimensionless parameters employed are:

Where:

= water depth (m)

= wind fetch (m)

= storm duration (s)

When plotted against the dimensionless wind fetch, both dimensionless wave height and wave period tend to align linearly. However, this trend becomes notably more flattened for more extended dimensionless wind fetches. Various researchers have endeavoured to formulate equations capturing this observed behaviour.

### Common Formulas for Deep Water

Bretschneider (1952, 1977):

Wilson (1965):

In the Netherlands, a formula devised by Groen & Dorrestein (1976) is also in common use:

for

for

for

During periods when programmable computers weren't commonly utilised, these formulas were cumbersome to use. Consequently, for practical applications, nomograms were developed which did away with dimensionless units, instead presenting wave heights in metres, storm duration in hours, and the wind fetch in km.

Integrating the water depth into the same chart was problematic as it introduced too many input parameters. Therefore, during the primary usage of nomograms, separate nomograms were crafted for distinct depths. The use of computers has resulted in reduced reliance on nomograms.

For deep water, the distinctions between the various formulas are subtle. However, for shallow water, the formula modified by Young & Verhagen proves more suitable. It's defined as:

and

and

and

Research by Bart demonstrated that, under Dutch conditions (for example, in the IJsselmeer), this formula is reliable.

#### Example: Lake Garda

Lake Garda in Italy is a deep, elongated lake, measuring about 350 m in depth and spanning 45 km in length. With a wind speed of 25 m/s from the SSW, the Bretschneider and Wilson formulas suggest an Hs of 3.5 m and a period of roughly 7 s (assuming the storm persists for at least 4 hours). The Young and Verhagen formula, however, predicts a lower wave height of 2.6 m. This diminished result is attributed to the formula's calibration for shallow waters, whilst Lake Garda is notably deep.

##### Bretschneider Formula: Lake Garda

Based on Bretschneider's formula:
- Predicted wave height: **3.54 meters**
- Predicted wave period: **7.02 seconds**

##### Wilson Formula: Lake Garda

Utilizing Wilson's formula, the predictions are:
- Predicted wave height: **3.56 meters**
- Predicted wave period: **7.01 seconds**

##### Young & Verhagen Formula: Lake Garda

Young & Verhagen's formula, which typically applies to shallow waters, yields:
- Predicted wave height: **2.63 meters**
- Predicted wave period: **6.89 seconds**

## Shallow and coastal waters

Global wind wave models such as WAVEWATCH and WAM are not reliable in shallow water areas near the coast. To address this issue, the SWAN (Simulating WAves Nearshore) program was developed in 1993 by Delft University of Technology, in collaboration with Rijkswaterstaat and the Office of Naval Research in the United States. Initially, the main focus of this development was on wave changes due to the effects of [[Breaking wave|breaking]], refraction, and the like. The program was subsequently developed to include analysis of wave growth.

SWAN essentially calculates the energy of a wave field (in the form of a wave spectrum) and derives the significant wave height from this spectrum. SWAN lacks a user interface for easily creating input files and presenting the output. The program is open-source, and many institutions and companies have since developed their own user environments for SWAN. The program has become a global standard for such calculations, and can be used in both one-dimensional and two-dimensional modes.

### One-dimensional approach

The computation time for a calculation with SWAN is in the order of seconds. In one-dimensional mode, results are available from the input of a cross-sectional profile and wind information. In many cases, this can yield a sufficiently reliable value for the local wave spectrum, particularly when the wind path crosses shallow areas.

#### Example: wave growth calculation in The Netherlands

As an example, a calculation of the wave growth in the Westerschelde has been made. For this example, the one-dimensional version of SWAN and the open-source user interface SwanOne were used. The wave height at the base of the sea dike near Goudorpe on South Beveland, just west of the Westerscheldetunnel, was calculated, with the wind coming from the SW at a speed of 25 m/s (force 9 to 10). In the graph, this is from left to right. The dike is quite far from deep water, with a salt marsh in front of it.

The calculation was made for low water, average water level, and high water. At high tide, the salt marsh is under water; at low tide, only the salt marsh is submerged (the tidal difference here is about 5 metres). At high tide, there is a constant increase in wave height, which is faster in deep water than in shallow water. At low tide, some plates are dry, and wave growth has to start all over again. Close to the shore (beyond the Gat van Borssele), there's a tall salt marsh; at low tide, there are no waves there, at average tide, the wave height decreases to almost nothing at the dike, and at high tide, there's still a wave height of 1 m present. The measure of period shown in these graphs is the spectral period (Tm-1,0).

### Two-dimensional approach

In situations where significant refraction occurs, or where the coastline is irregular, the one-dimensional method falls short, necessitating the use of a field model. Even in a relatively rectangular lake like Lake Garda, a two-dimensional calculation provides considerably more information, especially in its southern regions. The figure below demonstrates the results of such a calculation.

This case highlights another limitation of the one-dimensional approach: at certain points, the actual wave growth is less than predicted by the one-dimensional model. This discrepancy arises because the model assumes a broad wave field, which isn't the case for narrow lakes.

## Validation

Comparison of the wave model forecasts with observations is essential for characterizing model deficiencies and identifying areas for improvement. In-situ observations are obtained from buoys, ships and oil platforms. Altimetry data from satellites, such as GEOSAT and TOPEX, can also be used to infer the characteristics of wind waves.

Hindcasts of wave models during extreme conditions also serves as a useful test bed for the models.

## Reanalyses

A retrospective analysis, or reanalysis, combines all available observations with a physical model to describe the state of a system over a time period of decades. Wind waves are a part of both the NCEP Reanalysis and the ERA-40 from the ECMWF. Such resources permit the creation of monthly wave climatologies, and can track the variation of wave activity on interannual and multi-decadal time scales. During the northern hemisphere winter, the most intense wave activity is located in the central North Pacific south of the Aleutians, and in the central North Atlantic south of Iceland. During the southern hemisphere winter, intense wave activity circumscribes the pole at around 50°S, with 5 m significant wave heights typical in the southern Indian Ocean.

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

- 20 Years Of Operational Forecasting At Oceanweather, 7th International Workshop on Wave Hindcasting and: <http://www.oceanweather.com/about/papers/20%20Years%20of%20Operational%20Forecasting%20at%20Oceanweather.pdf>
- 「波動問題」の歴史的変遷, Japan Society of Civil Engineers: <http://library.jsce.or.jp/jsce/open/00027/1999/35-B03.pdf>
- On the Historical Development of the Mathematical Theory of Water Waves: <https://repository.tudelft.nl/islandora/object/uuid%3A3feb1a47-ef76-4a93-a259-ac4f366fd3ea>
- North Atlantic Coast Wave Statistics: Hindcast by Bretschneider-Revised Sverdrup-Munk Method, U.S. Beach Erosion Board: <https://books.google.com/books?id=-3FRAQAAMAAJ&q=sverdrup+munk+bretschneider+modification>
- Methods for wave prediction, Rijkswaterstaat - TAW: <http://resolver.tudelft.nl/uuid:4e0d4d55-986d-488a-9bb6-04e7088b231d>
- User manual and system documentation of WAVEWATCH III TM version 3.14 †, National Oceanographic and Atmospheric Administrat: <https://polar.ncep.noaa.gov/mmab/papers/tn276/MMAB_276.pdf>
- Entwicklungen KSD WAM Cycle 4.5: <http://www.hzg.de/institute/coastal_research/structure/system_analysis/KSD/topics/developments/003136/index_0003136.html>
- Wind Waves, TU Delft: <http://resolver.tudelft.nl/uuid:2ebba8f6-e213-4fb4-89f0-6106f2a72ec9>
- Numerical Prediction of Ocean Waves in the North Atlantic for December 1959: <https://link.springer.com/article/10.1007/BF02333333>
- Sea Waves, Royal Netherlands Meteorological Institute: <http://resolver.tudelft.nl/uuid:b7b04553-10c1-4117-8b9a-b400843b5760>
- The Growth of Fetch Limited Waves in Water of Finite Depth. Part 1. Total Energy and Peak Frequency: <https://linkinghub.elsevier.com/retrieve/pii/S0378383996000063>
- The Accuracy of the Young and Verhagen Formula for Waves in Water of Finite Depth, TU Delft: <http://resolver.tudelft.nl/uuid:25680f09-562a-4dc3-befa-cd250243f9b5>

---
Text from Wikipedia, "Wind wave model", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388365555), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
