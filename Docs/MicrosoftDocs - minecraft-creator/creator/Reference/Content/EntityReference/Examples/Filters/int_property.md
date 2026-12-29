---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Filters/int_property.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Filters Documentation - minecraft:int_property

Returns true when the int actor property matches the value provided.


## Int Property Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| domain | *not set* | String | (Required) The property name to look for | 
| operator | equals | [Operator](#operator-choices) choices | (Optional) The comparison to apply with 'value'. | 
| subject | self | [Subject](#subject-choices) choices | (Optional) The subject of this filter test. | 
| value | *not set* | Integer number | (Required) An integer value. | 

### Operator choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| != | != | Test for inequality.|
| < | < | Test for less-than the value.|
| <= | <= | Test for less-than or equal to the value.|
| <> | <> | Test for inequality.|
| = | = | Test for equality.|
| == | == | Test for equality.|
| > | > | Test for greater-than the value.|
| >= | >= | Test for greater-than or equal to the value.|
| equals | Equals | Test for equality.|
| not | Not | Test for inequality.|

### Subject choices

|Value       |Title |Description |
|:-----------|:-----|:-----------|
| block | Block | The block involved with the interaction.|
| damager | Damager | The damaging actor involved with the interaction.|
| other | Other | The other member of an interaction, not the caller.|
| parent | Parent | The caller's current parent.|
| player | Player | The player involved with the interaction.|
| self | Self | The entity or object calling the test|
| target | Target | The caller's current target.|

## Samples

At Full..: 

```json
{ "test": "int_property", "subject": "self", "domain": "minecraft:can_climb", "operator": "equals", "value": "0" }
```

At Short (using Defaults)..: 

```json
{ "test": "int_property", "domain": "minecraft:can_climb", "value": "0" }
```
