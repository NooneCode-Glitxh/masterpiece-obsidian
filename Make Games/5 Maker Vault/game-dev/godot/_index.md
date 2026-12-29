---
description: 'Index of the Godot 4 notes (4.4-4.7, checked 2026-12-03): architecture, saves, UI, shaders, 3D performance, audio, testing and CI, export and Steam, addons. Pick notes by their one-line description.'
tags: [game-dev, godot, index]
updated: 2026-12-03
---
# Godot

Deep notes that sit beside [[godot4-patterns]] (core patterns), [[moody-3d-look-godot]] (the look), [[small-multiplayer-netcode]] and [[game-dev-resources]]. Those are not repeated here.

| Note | What's in it |
|---|---|
| [[godot-project-architecture]] | Folder layout at scale, autoload test, static vs autoload, custom Resources as data (perks, items) and their sharing traps, preload vs load, version control. |
| [[godot-save-systems]] | JSON vs ConfigFile vs binary vs Resource saves; tmp+bak writes that work on Windows (rename deletes first); migration; save security including the .po RCE. |
| [[godot-ui-and-themes]] | Containers, stretch mode, one Theme with type variations, focus navigation, mouse_filter, RichTextLabel effects, tweens in containers. |
| [[godot-shaders-and-vfx]] | Uniform hints, instance and global uniforms, screen-reading and post-process routes, CompositorEffect, GPUParticles3D traps. |
| [[godot-3d-performance]] | Profiler and monitors, pipeline compilation and shader baker, occlusion culling, visibility ranges, MultiMesh, shadows, GI choice table, Jolt. |
| [[godot-audio]] | Bus layout, settings sliders, AudioStreamRandomizer, 3D attenuation, compressor ducking, interactive music, web limits. |
| [[godot-testing-and-ci]] | GUT vs gdUnit4 CLI and exit codes, autoplay invariant runs, deterministic RNG, GitHub Actions with godot-ci. |
| [[godot-export-and-steam]] | Templates, presets, feature tags, Windows signing and PCK limits, web export limits, GodotSteam (moved to Codeberg). |
| [[godot-addons-worth-it]] | Maintenance data per addon (release, last push, license, Godot version) and a keep-or-skip verdict for a small solo game. |
| [[godot-lessons]] | Godot 4 traps: headless green is not a render, hand-written Transform3D, -d hangs, await after tree exit, export bugs |
