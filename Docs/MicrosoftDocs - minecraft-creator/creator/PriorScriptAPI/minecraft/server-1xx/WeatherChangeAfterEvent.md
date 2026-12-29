---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/PriorScriptAPI/minecraft/server-1xx/WeatherChangeAfterEvent.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# WeatherChangeAfterEvent Class (Version 1.x.x)

> [!IMPORTANT]
> This documentation is for an older version of this module. Go to the latest documentation [*here*](../../../scriptapi/minecraft/server/WeatherChangeAfterEvent.md).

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
