---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_nameable.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:nameable

Allows this entity to be named (e.g. using a name tag).


## Nameable Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| allow_name_tag_renaming | true | Boolean true/false | If true, this entity can be renamed with name tags | 
| always_show | false | Boolean true/false | If true, the name will always be shown | 
| default_trigger | *not set* | String | Trigger to run when the entity gets named | 
| name_actions | *not set* | Array of [Name Actions](#name-actions) items | Describes the special names for this entity and the events to call when the entity acquires those names | 

### Name Actions
Describes the special names for this entity and the events to call when the entity acquires those names.


#### Name Actions Properties

**JSON path:** `name_actions`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| name_filter | *not set* | String | List of special names that will cause the events defined in 'on_named' to fire | 
| on_named | *not set* | [Minecraft Event Trigger](../Definitions/NestedTables/triggers.md) | Event to be called when this entity acquires the name specified in 'name_filter' | 

## Samples

#### [Armor Stand](https://github.com/Mojang/bedrock-samples/tree/preview/behavior_pack/entities/armor_stand.json)


```json
"minecraft:nameable": {}
```
