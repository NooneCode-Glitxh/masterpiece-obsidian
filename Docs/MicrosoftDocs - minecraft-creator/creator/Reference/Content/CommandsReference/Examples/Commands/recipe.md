---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/CommandsReference/Examples/Commands/recipe.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# `/recipe` Command

Supports unlocking of built-in (vanilla) recipes that a particular player can craft with.

| | |
|:---|:---|
| **Permission Level** | Game Directors |
| **Requires Cheats** | Yes |

## Sub-commands

- [**give**](#give)
- [**take**](#take)

## give

`/recipe <give: give> <player: target> <recipe: unlockablerecipevalues>`

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| give | give | Required |  |
| player | [target](../CommandTypes/type_selection.md) | Required |  |
| recipe | unlockablerecipevalues | Required |  |

## take

`/recipe <take: take> <player: target> <recipe: unlockablerecipevalues>`

| Argument | Type | Required | Description |
|:---------|:-----|:---------|:------------|
| take | take | Required |  |
| player | [target](../CommandTypes/type_selection.md) | Required |  |
| recipe | unlockablerecipevalues | Required |  |

## Arguments Reference

| Argument | Type | Description |
|:---------|:-----|:------------|
| give | give |  |
| player | [target](../CommandTypes/type_selection.md) |  |
| recipe | unlockablerecipevalues |  |
| take | take |  |
