---
description: 'Index of game systems by category (player, input, NPC, world, visual, audio, economy, activities, inventory, save/load, system/core): each has an engine-agnostic design note and a Roblox/Godot 4/Unity 6 build note. Read when designing or building any game system.'
tags: [game-logic, index]
updated: 2026-12-03
---
# Game logic

One folder per game system. `gl-<system>-design` = how to make it good in any game. `gl-<system>-by-engine` = how to build it in Roblox, Godot 4 and Unity 6 (Roblox sections say what goes in the shared kit vs per game, and the quality floor). Start a new system with [[gl-system-spec-template]]; organize one game's notes and code with [[gl-game-project-note-layout]].
| [[gl-system-and-core-lessons]] | DXC beside the exe, backend fallback, a report from every run, wall-clock timers |

## Player
| Note | What's in it |
|---|---|
| [[gl-player-design]] | Controller, stats, health/damage, abilities, respawn, camera: data shapes, feel numbers, pitfalls |
| [[gl-player-by-engine]] | Player in Roblox, Godot 4 and Unity 6: APIs, sketches, gotchas, kit split |
| [[gl-player-lessons]] | Playtest bugs and defaults: jump, step-up, sit, slim body, exact return from screens, sensitivity, FOV |

## Input
| Note | What's in it |
|---|---|
| [[gl-input-design]] | Actions vs keys, rebinding, buffering, coyote time, device parity, latency |
| [[gl-input-by-engine]] | Roblox ContextActionService, Godot InputMap, Unity Input System |
| [[gl-input-lessons]] | Presses never lost, skip presses do nothing else, one Esc one step, unique control names, stuck keys |

## NPC
| Note | What's in it |
|---|---|
| [[gl-npc-design]] | FSM vs behavior tree vs utility AI, perception, spawning, director/pacing |
| [[gl-npc-by-engine]] | NPC pathing and state machines in the three engines |
| [[gl-npc-lessons]] | Dealers and NPCs: check the skinned mesh, copy the standard pipeline, human grip and pace, AI uses the player's limits |

## World
| Note | What's in it |
|---|---|
| [[gl-world-design]] | Levels, streaming, zones, interactables, day/night, procedural vs authored |
| [[gl-world-by-engine]] | Roblox StreamingEnabled and zones, Godot Area3D, Unity triggers and Addressables |
| [[gl-world-lessons]] | No clipping, inlaid screens, fade bands not hard cutoffs, same-plane flicker, camera limits, roofs |

## Visual
| Note | What's in it |
|---|---|
| [[gl-visual-design]] | Juice, camera feel, hit-stop, post-processing, readability, LOD, style consistency |
| [[gl-visual-by-engine]] | Shake, hit flash, particles and post per engine |
| [[gl-visual-lessons]] | Look picks and rejects, NaN-safe shaders, material traps, status never color alone |

## Audio
| Note | What's in it |
|---|---|
| [[gl-audio-design]] | Buses, mixing, 3D sound, adaptive music, variation, ducking, footsteps |
| [[gl-audio-by-engine]] | SoundGroup, AudioServer, AudioMixer: sliders, variation, ducking |
| [[gl-audio-lessons]] | Sound only on its event, one clock, every action has a sound, silent automated runs |

## Economy
| Note | What's in it |
|---|---|
| [[gl-economy-design]] | Currencies, faucets and sinks, EV pricing, inflation, premium ethics, trading |
| [[gl-economy-by-engine]] | Wallet, receipts and economy analytics in Roblox, Godot 4, Unity 6 |
| [[gl-economy-lessons]] | Payout math vs docs, multiplier scope, readouts from the same value, exact-price buys, odds sum to 100, idempotent receipts |

## Activities
| Note | What's in it |
|---|---|
| [[gl-activities-design]] | Quests, minigames, events, dailies, achievements, session pacing |
| [[gl-activities-by-engine]] | Event-driven quest tracking, badges, daily reset per engine |
| [[gl-activities-lessons]] | Card games and rounds: reflex vs recognition, every state has an exit, rounds end by any path, whole-game sims |

## Inventory and storage
| Note | What's in it |
|---|---|
| [[gl-inventory-and-storage-design]] | Slots vs weight vs grid, stacking, defs vs instances, equipment, containers, atomic trades |
| [[gl-inventory-and-storage-by-engine]] | Inventory modules, item data and UI per engine |
| [[gl-inventory-and-storage-lessons]] | Rows updated in place, missing models fail loud, no duplicate gear, duplicate refunds, trade resets |

## Save and load
| Note | What's in it |
|---|---|
| [[gl-save-and-load-design]] | What to save, versioning and migration, atomic writes, cadence, recovery, ownership |
| [[gl-save-and-load-by-engine]] | ProfileStore and BindToClose, Godot FileAccess, Unity persistentDataPath + File.Replace |
| [[gl-save-and-load-lessons]] | Never touch real saves in tests, repair not discard, no downgrade writes, no demo data |

## System and core
| Note | What's in it |
|---|---|
| [[gl-system-and-core-design]] | Boot, state machine, locator vs singleton vs DI, event bus, update order, config, debug, pause |
| [[gl-system-and-core-by-engine]] | RunService, autoload and SceneTree, Unity bootstrap and execution order |
| [[gl-system-spec-template]] | One-page system spec template with a round-based tag-game example |
| [[gl-game-project-note-layout]] | Note and code folders per game, marketing links, kit reuse |
