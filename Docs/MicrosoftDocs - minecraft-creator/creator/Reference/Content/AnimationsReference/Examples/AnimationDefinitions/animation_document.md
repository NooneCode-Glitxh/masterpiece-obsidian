---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/AnimationsReference/Examples/AnimationDefinitions/animation_document.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Animations Documentation - minecraft:animation_document

A Minecraft Bedrock Edition animation definition document. Animations define bone transformations (position, rotation, scale) over time for entities. They can be used in both behavior packs (for server-side animations) and resource packs (for client-side visual animations).


## Animation Document Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| animations | *not set* | Object | A dictionary of animation definitions. Keys are animation identifiers like 'animation.entity.anim_name', values are animation objects with loop, animation_length, timeline, and bones properties. | 
| format_version | *not set* | Version | The format version of this animation file. Use '1.8.0' or later. | 