---
description: 'Vetted GitHub repos for Godot 4 and Unity 6 games (awesome lists, behavior trees, dialogue, voxel terrain, UniTask, VContainer, MemoryPack, netcode samples) with license, stars and freshness. Read when picking an add-on or library for a Godot or Unity project.'
tags: [toolbox, godot, unity, games]
updated: 2026-12-03
---
# Toolbox: Godot and Unity

Stars and last push from the GitHub API on 2026-12-03. Not run or installed; read the code before adding any of it.

## How-to / examples

### Godot 4

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [Calinou/awesome-godot](https://github.com/Calinou/awesome-godot) | Curated list of Godot add-ons, tools and tutorials, sorted by type | CC-BY-4.0 | 11057 / 2026-11-09 | Start here before writing any system yourself |
| [limbonaut/limboai](https://github.com/limbonaut/limboai) | Behavior trees and state machines as a C++ module/GDExtension, with an in-editor debugger | MIT | 3163 / 2026-11-29 | Enemy or NPC AI that outgrows a plain state enum |
| [bitbrain/beehave](https://github.com/bitbrain/beehave) | Behavior trees in pure GDScript, easy to read | MIT | 3338 / 2026-09-20 | Small AI, no native build step wanted |
| [dialogic-godot/dialogic](https://github.com/dialogic-godot/dialogic) | Dialogue, timelines, characters and visual-novel UI | MIT | 6204 / 2026-11-19 | Story games, shop and NPC talk |
| [Zylann/godot_voxel](https://github.com/Zylann/godot_voxel) | Voxel terrain module (Minecraft-style and smooth), needs a custom engine build or prebuilt binaries | MIT | 4217 / 2026-11-19 | Digging, blocks or destructible terrain |
| [HungryProton/scatter](https://github.com/HungryProton/scatter) | Place many props (trees, rocks) by rules inside shapes | MIT | 3049 / 2026-09-27 | Filling levels with scenery fast |
| [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Free pixel-art and animation editor made in Godot | MIT | 11287 / 2026-11-30 | Sprites and tilesets without paying for Aseprite |
| [godotengine/godot-cpp](https://github.com/godotengine/godot-cpp) | Official C++ bindings for GDExtension | MIT | 2813 / 2026-12-01 | A hot path (pathfinding, sim) is too slow in GDScript |
| [gdUnit4](https://github.com/godot-gdunit-labs/gdUnit4) | Unit and scene tests plus CI runner | MIT | 1328 / 2026-12-02 | Headless tests for rules code (cards, odds, saves) |
| [bitwes/Gut](https://github.com/bitwes/Gut) | Older, simple GDScript test framework | not stated by API | 2803 / 2026-08-18 | Prefer it only if a project already uses it; check its LICENSE file |
| [godot-jolt/godot-jolt](https://github.com/godot-jolt/godot-jolt) | Jolt physics add-on. Godot 4.4 added Jolt as a built-in option, so the add-on matters mainly on older versions | MIT | 2606 / 2026-03-16 | Physics heavy 3D on Godot older than 4.4 |
| [Zylann/godot_heightmap_plugin](https://github.com/Zylann/godot_heightmap_plugin) | Editable heightmap terrain | license listed as custom/multiple, not checked | 2304 / 2026-11-13 | Simple 3D terrain without the voxel module |

- GodotSteam: the GitHub repo `GodotSteam/GodotSteam` is archived (last push 2026-11-08). It moved; find its current home from the project site before using it.
- godot-next (1000 stars) last pushed 2024-06-29: skip.

### Unity 6

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [Cysharp/UniTask](https://github.com/Cysharp/UniTask) | Allocation-free async/await for Unity (replaces coroutines) | MIT | 11330 / 2026-10-06 | Any async load, wait or network code |
| [Cysharp/R3](https://github.com/Cysharp/R3) | Reactive extensions; the successor to UniRx | MIT | 4057 / 2026-10-08 | You want events as streams |
| [hadashiA/VContainer](https://github.com/hadashiA/VContainer) | Fast dependency injection | MIT | 3104 / 2026-12-01 | Project is big enough that singletons hurt |
| [Cysharp/MemoryPack](https://github.com/Cysharp/MemoryPack) | Very fast binary serializer for C# | MIT | 4786 / 2026-11-11 | Save files and network packets, not human-edited data |
| [Cysharp/ZString](https://github.com/Cysharp/ZString) | Zero-allocation string building | MIT | 2835 / 2026-10-07 | HUD text updated every frame |
| [yasirkula/UnityIngameDebugConsole](https://github.com/yasirkula/UnityIngameDebugConsole) | In-game log console and command runner | MIT | 2759 / 2026-11-22 | Reading logs in a built game without the editor |
| [mob-sakai/UIEffect](https://github.com/mob-sakai/UIEffect) | Shader effects for uGUI (dissolve, shadow, blur) | MIT | 7746 / 2026-12-02 | UI polish with little code |
| [Unity-Technologies/com.unity.netcode.gameobjects](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects) | Netcode for GameObjects source | custom (not checked) | 2335 / 2026-12-03 | Reading how Unity multiplayer works |
| [com.unity.multiplayer.samples.coop](https://github.com/Unity-Technologies/com.unity.multiplayer.samples.coop) | Boss Room co-op sample | custom (not checked) | 2009 / 2026-09-13 | A worked example of lobby, relay and sync |
| [Unity-Technologies/UnityCsReference](https://github.com/Unity-Technologies/UnityCsReference) | Read-only C# source of the engine | reference-only license | 13093 / 2026-12-01 | Finding out what an engine call really does |

- Archived or stale: `neuecc/UniRx` (archived, use R3), `RyanNielson/awesome-unity` (archived, last push 2025-01-22), `Unity-Technologies/NavMeshComponents` (last push 2023-05-17; AI Navigation package replaced it).

## Gotchas
- Add-ons with GPL or custom licenses need a read of the license file before shipping; all the Godot and Unity repos above with MIT are safe to ship in a closed game.
- Godot native modules (limboai, voxel) need a matching engine version; pick the release built for your exact Godot 4.x.
- Pin versions; do not track `main`. Copying code into a project means copying its license notice.

## Related
- [[godot-addons-worth-it]] — earlier add-on notes (read first)
- [[godot-testing-and-ci]] — test setup for gdUnit4 and Gut
- [[godot4-patterns]] — structure that these add-ons plug into
- [[game-dev-resources]] — wider links
- [[unity-asset-store-and-tools]] — Asset Store side of the same question
- [[unity-architecture-patterns]] — where DI and async fit
- [[unity-multiplayer-options]] — netcode choices
- [[small-multiplayer-netcode]] — netcode basics
- [[software-licenses-and-mod-permissions]] — what the licenses allow

## Sources
- https://github.com/Calinou/awesome-godot
- https://github.com/Cysharp/UniTask
- https://api.github.com/repos/{owner}/{repo} for each row, read 2026-12-03
