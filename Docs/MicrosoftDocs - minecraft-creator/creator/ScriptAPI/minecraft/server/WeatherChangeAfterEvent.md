---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/WeatherChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WeatherChangeAfterEvent Class

Contains information related to changes in weather in the environment.

## Properties

### **dimension**
`read-only dimension: string;`

Dimension in which the weather has changed.

Type: *string*

### **newWeather**
`read-only newWeather: WeatherType;`

The weather type after the weather was changed.

Type: [*WeatherType*](WeatherType.md)

### **previousWeather**
`read-only previousWeather: WeatherType;`

The weather type before the weather was changed.

Type: [*WeatherType*](WeatherType.md)
