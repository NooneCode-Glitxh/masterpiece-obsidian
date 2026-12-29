---
type: idea
words: 940
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1388521294"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Wind setup"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/72/Katrina%27s_Powerful_Storm_Surge_%2820678095642%29.jpg/500px-Katrina%27s_Powerful_Storm_Surge_%2820678095642%29.jpg"
---

# Wind setup

![Wind setup|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/7/72/Katrina%27s_Powerful_Storm_Surge_%2820678095642%29.jpg/500px-Katrina%27s_Powerful_Storm_Surge_%2820678095642%29.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Katrina%27s_Powerful_Storm_Surge_%2820678095642%29.jpg)*

**Wind setup**, also known as *wind effect* or *storm effect*, refers to the rise in water level in seas, lakes, or other large bodies of water caused by winds pushing the water in a specific direction. As the wind moves across the water’s surface, it applies shear stress to the water, generating a wind-driven current. When this current encounters a shoreline, the water level increases due to the accumulation of water, which creates a hydrostatic counterforce that balances the shear force applied by the wind.

During storms, wind setup forms part of the overall [[Storm surge|storm surge]]. For example, in the Netherlands, wind setup during a storm surge can raise water levels by as much as 3 metres above normal tidal levels. In tropical regions, such as the Caribbean, wind setup during cyclones can elevate water levels by up to 5 metres. This phenomenon becomes especially significant when water is funnelled into shallow or narrow areas, leading to higher storm surges.

Examples of the effects of wind setup include Hurricanes Gamma and Delta in 2020, during which wind setup was a major factor when strong winds and atmospheric pressure drops caused higher-than-expected coastal flooding across the Yucatán Peninsula in Mexico. Similarly, in California’s Suisun Marsh, wind setup has been shown to be a significant factor affecting local water levels, with strong winds pushing water into levees, contributing to frequent breaches and flooding.

## Observation

In lakes, wind setup often leads to noticeable fluctuations in water levels. This effect is particularly clear in lakes with well-regulated water levels, such as the IJsselmeer, where the relationship between wind speed, water depth, and [[Wind fetch|fetch]] length can be accurately measured and observed.

At sea, however, wind setup is typically masked by other factors, such as tidal variations. To measure the wind setup effect in coastal areas, the (calculated) astronomical tide is subtracted from the observed water level. For instance, during the North Sea flood of 1953, the highest water level along the Dutch coast was recorded at 2.79 metres at the Vlissingen tidal station, while the highest wind setup—measuring 3.52 metres—was observed at Scheveningen.

The highest wind setup ever recorded in the Netherlands, reaching 3.63 metres, occurred in Dintelsas, Steenbergen during the 1953 flood. However, globally, tropical regions like the Gulf of Mexico and the Caribbean often experience even higher wind setups during hurricane events, underscoring the importance of this phenomenon in coastal and flood management strategies.

## Calculation of wind setup

Based on the equilibrium between the shear stress due to the wind on the water and the hydrostatic back pressure, the following equation is used:

in which:

*h* = water depth

*x* = distance

*u*= wind speed

, Ippen suggests = 3.3*10−6

= angle of the wind relative to the coast

*g * = acceleration of gravity

*cw* has a value between 0.8*10−3 and 3.0*10−3

### Application at open coasts

For an open coast, the equation becomes:

in which

Δ*h* = wind setup

*F* = [[Wind fetch|fetch length]], this is the distance the wind blows over the water

However, this formula is not always applicable, particularly when dealing with open coasts or varying water depths. In such cases, a more complex approach is needed, which involves solving the differential equation using a one- or two-dimensional grid. This method, combined with real-world data, is used in countries like the Netherlands to predict wind setup along the coast during potential storms.

### Application at (shallow) lakes and confined small-fetch areas

To calculate the wind setup in a lake, the following solution for the differential equation is used:

In 1966 the Delta Works Committee recommended using a value of 3.8*10−6 for under Dutch conditions. However, an analysis of measurement data from the IJsselmeer between 2002 and 2013 led to a more reliable value for , specifically = 2.2*10−6.

This study also found that the formula underestimated wind setup at higher wind speeds. As a result, it has been suggested to increase the exponent of the wind speed from 2 to 3 and to further adjust to =1.7*10−7. This modified formula can predict the wind setup on the IJsselmeer with an accuracy of approximately 15 centimetres.

For confined environments such as marshes or small fetches, a simplified empirical model for wind setup has been proposed by Algra et al (2023). This model was designed to estimate wind setup in the Suisun Marsh, where fetch lengths are smaller and shallow water depth conditions apply. The equation is expressed as:

Where:
- = wind setup (water level rise),
- = constant (typically derived empirically),
- = wind speed measured 10 metres above the water surface,
- = gravitational constant,
- = average water depth,
- = fetch length,
- = angle between wind direction and the fetch.

This equation assumes that the fetch is small and simplifies the wind setup process by making the wind setup linearly proportional to the square of the wind speed. In their 2023 analysis of Van Sickle Island, Algra et al. found this model effective for environments with limited fetch and shallow depth, where the more complex approaches used for open coasts are unnecessary. Unlike the more detailed differential equation formulations used for larger open coasts or lakes, the Van Sickle model provides a practical approximation for confined areas where wind setup may still be significant but where spatial constraints simplify the overall water movement dynamics.

## Note

Wind setup should not be mistaken for [[Wave run-up|wave run-up]], which refers to the height which a wave reaches on a slope, or [[Wave setup|wave setup]] which is the increase in water level caused by breaking waves.

## See also

- [[Storm surge]]
- Coastal flooding
- Coastal engineering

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

- Coefficients for sea surface wind stress, heat flux, and wind profiles as a function of wind speed and temperature: <https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/JC093iC12p15467>
- A simple model of estuarine subtidal fluctuations forced by local and remote wind stress: <https://agupubs.onlinelibrary.wiley.com/doi/10.1029/JC090iC06p11945>
- Een model van het Europese Kontinentale Plat voor windopzet en waterkwaliteitsberekeningen, Deltares (WL): <http://resolver.tudelft.nl/uuid:e3155bbd-81e4-4a86-8a8c-788eba48549c>
- Risk Analysis: Van Sickle Island, Delft University of Technology: <http://resolver.tudelft.nl/uuid:9221ab77-248f-4c8a-bb9e-57bd53d416d2>
- Landward limit of wind setup on beaches: <https://linkinghub.elsevier.com/retrieve/pii/S0029801809000614>
- Nauwkeurigheid van formules voor windopzet aan de hand van meetgegevens van het IJsselmeer, TU Delft, department hydraulic engineering: <http://resolver.tudelft.nl/uuid:1dfe879b-bf86-408e-8b8c-3d748e40f624>
- Simulation of the 1953 storm surge in the North Sea: <http://link.springer.com/10.1007/s10236-018-1223-z>

---
Text from Wikipedia, "Wind setup", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388521294), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
