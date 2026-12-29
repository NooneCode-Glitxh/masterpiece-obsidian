---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/Definitions/NestedTables/triggers.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - trigger

`Triggers` is a specific type of JSON object used by Minecraft: Bedrock Edition to encapsulate a conditional action used in certain behaviors and components.

## Parameters

| Name    | Default Value | Type             | Description                                        |
| :------ | :------------ | :--------------- | :------------------------------------------------- |
| filters |               | Minecraft Filter | Conditions that make this entry in the list valid. |
| event   |               | String           | Defines what event to run.                         |
