---
description: 'Index of the Unity category: Unity 6.x setup, architecture, input/UI, performance, URP PSX look, multiplayer, build/ship, tools and licensing, date-checked 2026-12-03. Pick notes by their one-line description.'
tags: [unity, index]
updated: 2026-12-03
---
# Unity

Target: Unity 6.x (6.3 LTS now, 6.7 LTS expected end of 2026). Port context: [[godot-to-unity-map]]. Tags in notes: **[doc]** read on an official page, **[map]** from general knowledge, **[sketch]** untested code, **[unverified]** not confirmed.

| Note | What's in it |
|---|---|
| [[unity-6-project-setup]] | Which version (6.3 LTS now), why URP (Built-In deprecated from 6.5, HDRP maintenance), day-one project settings, folder layout, asmdef, .gitignore, .gitattributes + Git LFS + merge driver, Unity Version Control. Read before creating a project. |
| [[unity-architecture-patterns]] | Lifecycle order, ScriptableObject data and event channels, bootstrap scene with additive scenes, singleton alternatives, prefab variants, plain-C# Core layer. Read before the first system. |
| [[unity-input-and-ui]] | Input System setup, interactive rebinding with saved overrides, controller navigation, uGUI vs UI Toolkit table and the contradictions in Unity's own docs. Read before wiring input or menus. |
| [[unity-performance]] | Profiler/Frame Debugger/Memory Profiler workflow, 0 B/frame rule, ObjectPool, SRP Batcher vs instancing, Burst/Jobs when, Mono vs IL2CPP. Read when frames hitch. |
| [[unity-urp-look-and-psx]] | Low-res point-filtered render, vertex snap and affine shader sketches, dither, volumes, renderer features, baked vs realtime lighting, PSX packs. Read before art-directing the Unity look. |
| [[unity-multiplayer-options]] | NGO vs Netcode for Entities vs Fish-Net vs Mirror vs Photon Fusion, with Relay/Lobby/Photon prices checked 2026-12-03. Read before adding online play. |
| [[unity-build-and-ship]] | Build Profiles, batch builds, Steam ($100, timing rules, Steamworks.NET vs Facepunch), WebGL limits, Addressables, crash reporting. Read before the first release build. |
| [[unity-asset-store-and-tools]] | Cinemachine 3, ProBuilder, DOTween, Odin and alternatives, what to avoid, public Unity Obsidian vaults found. Read before installing a package. |
| [[unity-licensing-and-fees]] | Personal $200K cap, Pro price, runtime fee canceled (Sept 12, 2024), Version Control terms. Read before planning revenue or buying seats. |
| [[unity-lessons]] | Unity 6 traps from a Godot-to-Unity port (UI Toolkit Cancel, batchmode UI events, USS pseudo-classes) plus Godot-to-Unity porting rules |
