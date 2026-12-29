---
description: 'Index of the Roblox game-systems library: drop-in, server-authoritative kits (rounds, combat, NPC AI, inventory, progression, character/camera, sound/mood, UI state, tooling) plus the base-template note for producing many games. Pick a note by its one-line description.'
tags: [roblox, systems, index]
updated: 2026-12-03
---
# Roblox game systems

Every note is written as a reusable kit: config table at the top, no game-specific names, small API, server owns the truth. Start with the template note, then pull kits in. Foundations live one folder up: [[luau-patterns]], [[networking-and-security]], [[data-and-saving]], [[performance]], [[monetization-and-retention]].

| Note | What's in it |
|---|---|
| [[rbx-reusable-game-kit]] | Base-place repo layout (data, receipts, rounds, UI shell, analytics, anti-exploit, settings), `GameConfig` shape, sharing kits via Wally / Rojo git / Roblox Packages, per-game vs shared table. Read first when starting any game. |
| [[rbx-round-and-lobby-system]] | `RoundManager` state machine with hooks, late joiners, teams, TeleportService reserved servers with retries, MemoryStore queue matchmaking. |
| [[rbx-combat-and-hitboxes]] | `CombatKit` server hitscan, spatial-query melee hitboxes, lag compensation options (none, plausibility, rewind, Chickynoid), projectiles, knockback caveats. |
| [[rbx-npc-ai-and-pathfinding]] | `NpcKit` chase/attack brain, PathfindingService params and hard limits, modifiers and links, shared scheduler, server network ownership. |
| [[rbx-inventory-pets-and-items]] | `InventoryKit` data model (stacks vs unique GUID items), equip validation, atomic trade and dupe checklist, one-table weighted rolls and odds. |
| [[rbx-quests-and-progression]] | `ProgressKit` event-driven quests, XP curve formula, UTC daily-streak rewards, BadgeService awarding and limits. |
| [[rbx-character-and-camera]] | Sprint/stamina with server authority and instant client feel, ContextActionService binding, head bob, Shake camera, first-person and Animator notes. |
| [[rbx-sound-and-atmosphere]] | Positional sound rules, roll-off, SoundGroups, new Audio API objects, `MoodKit` presets for Lighting/Atmosphere/post effects, horror starting values. |
| [[rbx-ui-frameworks-and-state]] | Vanilla vs React Luau vs Fusion, framework-agnostic client store, server-to-client sync (attributes, snapshot plus deltas). |
| [[rbx-testing-and-tooling]] | Rojo project format, Wally, Rokit, StyLua/selene/luau-lsp, Jest Lua, Studio Server & Clients and Network Simulator, CI via Luau Execution. |

Conventions: reliability tags in text, **[rule]** = rule of thumb or my own starting value, untagged API facts were checked against Creator Docs on 2026-12-03. Code blocks are written for `--!strict` but were not compiled in Studio; run luau-lsp before first use.
