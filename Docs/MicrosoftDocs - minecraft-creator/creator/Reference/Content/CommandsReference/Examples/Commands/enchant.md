---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/enchant.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/enchant` Command

Adds an enchantment to a player's selected item.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Sub-commands

- [**enchantmentName**](#enchantmentname) — An enum for the enchantment that is applied.
- [**enchantmentId**](#enchantmentid) — An integer ID for the enchantment that is applied.

## enchantmentName

An enum for the enchantment that is applied.

`/enchant <player: target> <enchantmentName: enchant> [level: int]`

Enchant a target player using and `enchantmentName` from the `enum`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| enchantmentName | [enchant](../CommandTypes/type_enchant.md) | Required | An enum for the enchantment that is applied. |
| level | [int](../CommandTypes/type_int.md) | Optional | Optional. An `integer` that specifies the enchantment level. |

## enchantmentId

An integer ID for the enchantment that is applied.

`/enchant <player: target> <enchantmentId: int> [level: int]`

Enchant a target player using `enchantmentId`.

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| player | [target](../CommandTypes/type_selection.md) | Required | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
| enchantmentId | [int](../CommandTypes/type_int.md) | Required | An integer ID for the enchantment that is applied. |
| level | [int](../CommandTypes/type_int.md) | Optional | Optional. An `integer` that specifies the enchantment level. |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| enchantmentId | [int](../CommandTypes/type_int.md) | An integer ID for the enchantment that is applied. |
| enchantmentName | [enchant](../CommandTypes/type_enchant.md) | An enum for the enchantment that is applied. |
| level | [int](../CommandTypes/type_int.md) | Optional. An `integer` that specifies the enchantment level. |
| player | [target](../CommandTypes/type_selection.md) | A player name `string` or [`target selector`](https://learn.microsoft.com/minecraft/creator/documents/commandsintroduction#target-selectors) to identify the player. |
