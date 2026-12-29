---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/DialogueReference/Examples/DialogueDefinitions/dialogue_document.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Dialogue Documentation - minecraft:dialogue_document

A Minecraft Bedrock Edition NPC dialogue definition document. Dialogue files define conversation scenes for NPCs, including dialogue text, buttons, and commands that execute when players interact with NPCs.


## NPC Dialogue Document Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| format_version | *not set* | Version | The format version of this dialogue file. Use '1.20.80' or later. | 
| minecraft:npc_dialogue | *not set* | [Npc Dialogue](#npc-dialogue) item | The NPC dialogue definition containing scenes. | 

### Npc Dialogue

#### NPC Dialogue Properties

**JSON path:** `minecraft:npc_dialogue`

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| scenes | *not set* | Array of strings | Array of dialogue scene definitions. Each scene has a scene_tag, optional text, npc_name, buttons, and commands. | 