---
type: idea
words: 1962
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1383351706"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-02
made: build.py
aliases:
  - "Wave run-up"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2b/Waves_on_a_revetment_on_the_east_coast_of_Ireland.jpg/500px-Waves_on_a_revetment_on_the_east_coast_of_Ireland.jpg"
---

# Wave run-up

![Wave run-up|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2b/Waves_on_a_revetment_on_the_east_coast_of_Ireland.jpg/500px-Waves_on_a_revetment_on_the_east_coast_of_Ireland.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Waves_on_a_revetment_on_the_east_coast_of_Ireland.jpg)*

**Wave run-up** is the height to which [[Wind wave|waves]] run up the slope of a revetment, bank or dike, regardless of whether the waves are [[Breaking wave|breaking]] or not. Conversely, *wave run-down* is the height to which waves recede. These heights are always measured vertically (and not along the slope). The wave run-up height, denoted by , , or , is a very important parameter in coastal engineering as, together with the design highest still water level, it determines the required crest height of a dike or revetment.

## History

The first scientific measurements of wave run-up were carried out by the Lorentz Committee in preparation for the works to close off the Zuiderzee.

The Committee measured the [[Wave height|wave height]] and wave run-up at various locations in 1920, but established that state of the art methods for measuring waves in the field during storms were inadequate. As a result, scale tests were also undertaken, but these also proved to be of very limited efficacy due to the fact that only regular waves (idealised, periodic waves with constant amplitude and a fixed time period between successive wave crests, following a sinusoidal pattern) could be modelled at the time.

The methods and technology available to the committee at the time did not permit model testing of the more realistic and complex irregular waves (consisting of varying heights, periods and directions), which provide a more accurate representation of the actual conditions faced by coastal structures and shorelines.

It was found, however, that the depth in front of the dike is very important for wave run-up and that, at least for the range of observations in the committee's measurements, the slope ratio does not play a major role. Nearly all dikes in the Netherlands at that time had a slope of 1:3.

Current knowledge indicates that during storms and on gentle coastal slopes, the [[Significant wave height|significant wave height]] is approximately half the water depth. This relationship appears to be accurate, and the observation is more pronounced for slopes around 1:3.

This research was continued during the Zuiderzee Works, and eventually led to the (old) Delft formula for wave run-up:

in which:
- is the run-up,
- is the (regular) wave height at the toe and
- is the slope of the construction under consideration.

This formula proved to be generally applicable for smooth slopes and relatively steep (storm) waves. Subsequently, it was discovered that longer (swell) waves resulted in higher run-up. To account for this, the wave period was incorporated into the formula using the [[Iribarren number]], , leading to the development of Hunt's Formula:

This formula was also valid for regular waves. The Old Delft Formula and Hunt's Formula are identical for waves with a steepness of 1/64, or about 2%. For higher values of , Hunt's formula has a limit value:

.

### van der Meer, TAW and continuing development of formulae

In 1988, van der Meer provided formulae for wave run-up on rubble mound breakwaters, based on tests with rock-armoured straight slopes. He also introduced a notional permeability factor for the structure. This factor also accounts for the effect of the pore volume. Defining as the run-up level of exceedance probability , the formula, valid for and head-on waves, is:

The term reaches a constant maximum value equal to in the case of permeable structures, i.e., . This corresponds to the region of surging waves, where there is no real wave breaking and where wave steepness and slope angle do not influence the run-up. The coefficients and are presented in the table below:

The values of the coefficients highlight the considerable variability of the run-up level from one wave to another in irregular seas. For run-up levels on smooth slopes, work in the Netherlands by the Technische Adviescommissie voor de Waterkeringen (English: Technical Advisory Committee on Water Defences) in 1974 discussed the reduction in run-up due to different types of surface roughness.

## Irregular waves

In practical scenarios, waves are irregular, consisting of a combination of waves with varying heights, periods, and directions. These waves are typically analysed using statistical methods and spectral analysis, providing a more accurate representation of the actual conditions faced by coastal structures and shorelines. Consequently, it is not possible to define a single wave run-up value. Instead, a wave run-up with a specific probability of exceedance is used, typically set at 2%. This wave run-up represents the height exceeded by 2% of the waves in a wave field.

Research indicates that wave run-up follows a Rayleigh distribution, similar to the waves themselves. A probability of exceedance value has been chosen that is small enough to prevent overtopping waves from causing damage to the inner slope. The 2% value has been adopted internationally and was arbitrarily selected by the Dutch Waterloopkundig Laboratorium shortly before 1940. Considering the function, 1% or 5% could have also been possible. The choice of 2% was based on the duration of experimental designs, as a complete trial could be conducted in half a day.

In 1972, Jurjen Battjes, commissioned by the Dutch Technical Advisory Committee for Flood Defences, summarised the available research and provided a solid theoretical foundation. This work led to an improved version of Hunt's Formula, which explicitly included parameters for the angle of incidence of the waves, the effect of a berm, and the slope's roughness. However, the available experimental data on roughness and the berm were insufficient to establish a definitive formula.

Subsequent research was conducted in the following years, with an emphasis on [[Wave overtopping|wave overtopping]] as a more indicative factor for dike height than wave run-up. This research ultimately resulted in a Technical Report in 2002 by the Dutch organisation, TAW. The wave run-up formula mentioned in this report remains in use, and the EurOtop manual has adopted it. The scope of validity has been further expanded in the EurOtop manual, featuring modified formulas.

## Modern wave run-up formulas

The EurOtop manual provides a general formula (Formula 1.4 in the manual) for wave run-up:

with a maximum value around 3. The [[Iribarren number]] is then used based on the period determined using the first negative moment of the wave spectrum. Additionally, is the reduction coefficient for the factors described below.

The following equation is valid:

in which:
- is the reduction by the berm. A berm is especially effective when it is placed on still water level (i.e. design water level). For a typical Dutch dike (slope 1:3, steep waves) the following equation is valid: , in which is the width of the berm. The acceptable range for this is .
- is a reduction for obliquely approaching waves, , in which is the approach angle of the waves in degrees (0° being a perpendicular approach)
- is the effect of roughness. One may use the following table for this factor:

A range is provided for Hillblock and Ronataille materials, as their reduction coefficient is dependent on wave height. A similar phenomenon occurs with grass. When subjected to high waves, natural grass becomes very smooth, resulting in a reduction coefficient . However, for smaller waves — approximately 25 cm or less — natural grass tends to be much rougher. In such cases, one may opt for a reduction coefficient of below 1.0.

When dealing with short-crested waves, the highest run-up is caused by head-on waves (those with an angle of incidence, ) and equates to the run-up for long-crested waves. For smooth slopes, the run-up decreases slightly with . The run-down typically ranges between a third and a half of the run-up. For breakwaters and revetments constructed with rock armour, the maximum run-down level may indicate the minimum downward extension of the primary armour, and a potential upper level for introducing a berm with a smaller armour size.

## Wave run-down

For wave run-down there is a similar formula:

## Flood mark

Following storm events, a layer of floating debris, known as the flood mark or flotsam, often remains on the slope. This tide mark indicates the maximum wave run-up during the preceding storm. As the flood mark is situated near the height of maximum wave run-up and water levels are generally well-documented by nearby tide stations, it is straightforward to calculate the *Ru*2% of the storm by subtracting the observed storm surge level from the flood mark level.

In the past, authorities in the Netherlands systematically recorded these observations for most dikes, resulting in a collection of flood mark heights for each dike section. The statistics of flood mark heights can be utilised to determine dike height, which should comprise the design water level plus a safety height (freeboard). The freeboard at the design water level must be equal to the maximum permissible wave run-up.

For a dike with an acceptable load exceedance probability per year, such as 1/500 (as with the temporary dike reinforcement in the Oosterschelde), it is necessary to determine the 1/500 wave run-up. This can be calculated if the 1/500 wave height at the toe of the dike is known. However, this value is rarely measured and must be determined using a computational model, such as SWAN. In many instances, this process can be challenging and prone to errors.

By analysing flood mark heights, which involves simply plotting the data on logarithmic paper, it is possible to directly obtain values such as the 1/500 wave run-up, and consequently the required safety height. An example of this can be observed in the accompanying photo of the run-up and flood mark lines at a dike along the Bathpolder in Zeeland. The photo shows two flood mark lines, which represent the wave run-up of two subsequent storms (on October 12, 2009, with water levels at 2.2 m and 1.9 m above mean sea level) in the Bathpolder. In the foreground, there is a slope with Haringman blocks, while the background features a slope of Elastocoast. The wave height during these storms was approximately 0.5 m. The wave run-up was 0.8 and 0.85 m above the [[Storm surge|storm surge]] level on the Elastocoast, and 1.05 and 1.1 m above the storm surge level on the Haringman blocks. The slope gradient here is 1:4.2. As a Haringman block measures exactly 50 cm, the run-up can be assessed in this photo. Subsequent analysis reveals that the reduction coefficient *γf* for Haringman blocks here is 1.0, and for Elastocoast, it is 0.8.

## Wave run-up simulation

To assess the safety of a dike and the durability of its grass cover, particularly on the sea or river side, a wave run-up simulator can be employed. The wave conditions for which a dike is designed are infrequent, and the strength of grass coverings varies. These dike conditions can be replicated in-situ using a wave run-up simulator, allowing the manager of the relevant flood defence system to determine if the grass cover is strong enough to withstand expected waves under extreme conditions.

During these tests, the wave run-up simulator is placed on the outer slope and continuously filled with water at a constant flow rate. The flaps at the bottom of the simulator can be opened to varying extents, enabling the simulation of different wave run-up volumes.

The wave run-up simulator is one method for assessing the strength of the grass cover. Another approach involves using a sod puller, which can determine the tensile strength of a sod and allows conversion of this tensile strength by an engineer into a strength under load caused by wave run-up. In addition to simulating wave run-up, the simulation of wave impacts and wave overtopping can be achieved using specifically designed generators and simulators.

## Note

Wave run-up should not be confused with wave set-up (an increase in water level due to known waves) or with [[Wind setup|wind setup]] ([[Storm surge|storm surge]], an increase in water level due to the driving force of wind).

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

- Verslag van de staatscommissie met opdracht te onderzoeken in hoeverre, als gevolg de afsluiting van de Zuiderzee te verwachten is dat tijde, Landsdrukkerij,, Den Haag: <http://resolver.tudelft.nl/uuid:f5a4fe20-b26a-4875-9f96-6be04ba16c59>
- Nota betreffende den golfoploop, Rijkswaterstaat, Dienst Zuiderzeewerken: <https://open.rws.nl/open-overheid/onderzoeksrapporten/@196148/nota-betreffende-den-golfoploop/>
- Design of Seawalls and Breakwaters: <https://ascelibrary.org/doi/abs/10.1061/JWHEAU.0000129>
- Coastal, Estuarial and Harbour Engineers Reference Book, CRC Press: <https://books.google.com/books?id=vmlqje7hr_4C&dq=coastal+estuarial+and+harbor+engineers+reference+book&pg=PR7>
- Wave run-up and overtopping, Technische Adviescommissie voor de Waterkeringen (: <http://resolver.tudelft.nl/uuid:0dd2b3aa-d1a4-4dd4-8f06-2fa6239cf4a5>
- Computation of set-up, longshore currents, run-up and overtopping due to wind-generated waves, Delft University of Technology: <https://repository.tudelft.nl/islandora/object/uuid%3Ae126e043-a858-4e58-b4c7-8a7bc5be1a44>
- Technisch rapport golfoploop en golfoverslag bij dijken, Technische Adviescommissie voor de Waterkeringen (: <http://resolver.tudelft.nl/uuid:bbe94e72-9cd8-4dae-9f76-1b802cd020fe>
- EurOtop Manual on wave overtopping of sea defences and related structures. Second Edition 2018.: <http://www.overtopping-manual.com/assets/downloads/EurOtop_II_2018_Final_version.pdf>
- Wave runup and overwash on a prototype-scale sand barrier: <https://www.sciencedirect.com/science/article/pii/S0378383915001362>
- Overzicht van de Zeeuwsche hoofdwaterkeeringen, Rijkswaterstaat, dir. Benedenrivieren, studiediens: <https://open.rws.nl/open-overheid/onderzoeksrapporten/@65870/overzicht-zeeuwsche-hoofdwaterkeeringen/>
- Swan and SwanOne, TU Delft: <http://www.kennisbank-waterbouw.nl/Software/#Swan>
- Wave Run-up Simulations on Real Dikes: <https://icce-ojs-tamu.tdl.org/icce/index.php/icce/article/view/8248>

---
Text from Wikipedia, "Wave run-up", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1383351706), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
