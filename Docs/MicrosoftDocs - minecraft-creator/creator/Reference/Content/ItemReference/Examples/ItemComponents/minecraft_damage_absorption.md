---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/ItemReference/Examples/ItemComponents/minecraft_damage_absorption.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Items Documentation - minecraft:damage_absorption

It allows an item to absorb damage that would otherwise be dealt to its wearer. For this to happen, the item needs to be equipped in an armor slot. The absorbed damage reduces the item's durability, with any excess damage being ignored. Because of this, the item also needs a `minecraft:durability` component.

> [!Note]
> This item requires a format version of at least 1.21.20.


## Item Damage Absorption Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| absorbable_causes | *not set* | Array of strings | List of damage causes that can be absorbed by the item. By default, no damage cause is absorbed. Value must have at least 1 items. | 