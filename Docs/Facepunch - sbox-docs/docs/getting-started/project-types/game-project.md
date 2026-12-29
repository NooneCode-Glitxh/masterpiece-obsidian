---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/getting-started/project-types/game-project.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Game Project

A game project defines its own gameplay, scenes and settings. Choose **Game - Empty** for a [small starting scene](/getting-started/first-project.md) or **Game - Player Controller** for examples of player movement.

## Startup scene

Set the **Startup Scene** in the project's **Game Setup** settings. It can be a playable level or an intro scene that [loads another scene](/scene/scenes/loading.md) when you're ready.

To show a custom menu when someone selects your game in s&box, configure a [Menu Scene](/platform/menu-scene.md).

## Maps

When a player starts your game with a map, the map takes the place of the startup scene. Put objects you need on every map, such as your HUD and game manager, in a [System Scene](/scene/scenes/system-scenes.md). For code that runs across an entire scene, use a [GameObjectSystem](/scene/gameobjectsystem.md).
