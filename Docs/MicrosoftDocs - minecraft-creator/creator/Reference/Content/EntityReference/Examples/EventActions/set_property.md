---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EventActions/set_property.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Actions Documentation - minecraft:set_property

Sets the value of an entity property. The property must be defined in the 'properties' section of the file.


## Set Entity Property Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| property | *not set* | String | The property to set on the entity. | 
| value | *not set* | String | The value to assign to the property. | 

## Samples


```json
""set_property": {
			"minecraft:has_nectar": false
		}"
```
