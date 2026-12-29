---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server/LootItemFunction.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# LootItemFunction Class

## Classes that extend LootItemFunction
- [*EnchantRandomEquipmentFunction*](EnchantRandomEquipmentFunction.md)
- [*EnchantRandomlyFunction*](EnchantRandomlyFunction.md)
- [*EnchantWithLevelsFunction*](EnchantWithLevelsFunction.md)
- [*ExplorationMapFunction*](ExplorationMapFunction.md)
- [*ExplosionDecayFunction*](ExplosionDecayFunction.md)
- [*FillContainerFunction*](FillContainerFunction.md)
- [*LootingEnchantFunction*](LootingEnchantFunction.md)
- [*RandomAuxValueFunction*](RandomAuxValueFunction.md)
- [*RandomBlockStateFunction*](RandomBlockStateFunction.md)
- [*RandomDyeFunction*](RandomDyeFunction.md)
- [*SetArmorTrimFunction*](SetArmorTrimFunction.md)
- [*SetBannerDetailsFunction*](SetBannerDetailsFunction.md)
- [*SetBookContentsFunction*](SetBookContentsFunction.md)
- [*SetDataFromColorIndexFunction*](SetDataFromColorIndexFunction.md)
- [*SetItemCountFunction*](SetItemCountFunction.md)
- [*SetItemDamageFunction*](SetItemDamageFunction.md)
- [*SetItemDataFunction*](SetItemDataFunction.md)
- [*SetItemLoreFunction*](SetItemLoreFunction.md)
- [*SetItemNameFunction*](SetItemNameFunction.md)
- [*SetOminousBottleFunction*](SetOminousBottleFunction.md)
- [*SetPotionFunction*](SetPotionFunction.md)
- [*SetSpawnEggFunction*](SetSpawnEggFunction.md)
- [*SetStewEffectFunction*](SetStewEffectFunction.md)
- [*SmeltItemFunction*](SmeltItemFunction.md)
- [*SpecificEnchantFunction*](SpecificEnchantFunction.md)
- [*CarryOverBlockEntityDataFunction*](CarryOverBlockEntityDataFunction.md)

An abstract base class from which all loot item functions are derived. Loot item functions can modify loot drops in a variety of ways as they happen, optionally dependent on a set of conditions which must be met.

## Properties

### **conditions**
`read-only conditions: LootItemCondition[];`

Type: [*LootItemCondition*](LootItemCondition.md)[]
