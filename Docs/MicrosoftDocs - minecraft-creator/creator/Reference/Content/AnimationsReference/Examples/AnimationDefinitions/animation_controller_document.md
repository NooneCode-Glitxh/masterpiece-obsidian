---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/AnimationsReference/Examples/AnimationDefinitions/animation_controller_document.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Animations Documentation - minecraft:animation_controller_document

A Minecraft Bedrock Edition animation controller definition document. Animation controllers use a state machine to control which animations play based on conditions. They can transition between states based on Molang queries.


## Animation Controller Document Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| animation_controllers | *not set* | Object | A dictionary of animation controller definitions. | 
| format_version | *not set* | Version | The format version of this animation controller file. Use '1.10.0' or later. | 

### animation_controllers

A dictionary of animation controller definitions. Keys are controller identifiers like 'controller.animation.entity.controller_name', values are controller objects with initial_state and states properties.
