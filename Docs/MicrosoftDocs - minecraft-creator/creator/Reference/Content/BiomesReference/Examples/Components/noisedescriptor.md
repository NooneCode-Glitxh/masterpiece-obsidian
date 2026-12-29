---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/BiomesReference/Examples/Components/noisedescriptor.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Biome Documentation - minecraft:noisedescriptor


## Biome NoiseDescriptor Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| amplitudes | *not set* | Array of numbers | Governs the attenuation of the first n octaves in the generated noise. Value must have at least 1 items. Value must have at most 100 items. | 
| first_octave | *not set* | Integer number | Governs the general frequency characteristics of the generated noise. Lower value results in noise with lower frequency content. | 
| name | *not set* | String | The string used to initialize the noise. Has no impact on the qualitative aspects of the generated values. | 