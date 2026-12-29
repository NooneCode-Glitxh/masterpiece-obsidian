---
description: 'Which Unity packages and Asset Store tools are worth it for a solo dev (Cinemachine 3, ProBuilder, tweening, Odin and free alternatives, PSX shader packs), what to avoid, plus public Unity Obsidian vaults and learning sources. Read before installing a package or buying an asset.'
tags: [unity, tools, assets]
updated: 2026-12-03
---
# Unity asset store and tools

## Recommendations
- **Fewest moving parts** (priority stack): every package is code you must keep compatible through 6.x -> 6.7 LTS -> the CoreCLR transition. Add one only when it saves real time.
- Prefer Unity's own registry packages (Cinemachine, Input System, ProBuilder, Shader Graph, Addressables) over Asset Store clones. Prefer **URP-compatible** assets; Built-In-only assets show pink materials and Built-In is deprecated from 6.5. [doc]
- Free/open first; paid only after trying the free route. Check licenses (MIT/CC0 vs per-seat).
- Read the package's issue tracker and last-update date before adding; abandoned assets are the main risk.

## How-to / examples
| Tool | Use | Status / price (checked 2026-12-03) |
|---|---|---|
| **Cinemachine 3** (Unity registry) | camera rigs, blends, shake via Impulse | v3.1.5 seen; `CinemachineVirtualCamera` and `FreeLook` replaced by `CinemachineCamera`; namespace `Unity.Cinemachine`; 2.x scripts need manual porting; Unity says CM2 is supported "for some time". Start new projects on 3. [doc] |
| **ProBuilder** (registry) | blockout rooms/props in editor | package exists; version/price not re-checked; free. [map] |
| **DOTween** (Demigiant) | tweening (Godot `create_tween` equivalent) | standard version free from demigiant.com; **DOTween Pro** listed at $15, seen discounted to $7.50 on the Asset Store; Pro replaces the folder (contains standard). One review claims the free asset is stale while the store showed a June 2026 version: [conflict]. Check [doc: dotween.demigiant.com/pro.php] |
| **Odin Inspector** (Sirenix) | richer Inspector, validators | **price sources disagree**: Asset Store $55/seat; odininspector.com shows Personal/Enterprise tiers (Personal EUR 50 per key; Enterprise EUR 235/seat/year or $250/seat on Unity Store). Personal licenses get all future base updates per the vendor. Not needed for a solo project [opinion]. |
| Free Odin-lite | attribute helpers | NaughtyAttributes and similar GitHub packages exist [unverified, not opened]; Unity's built-in `[Header]`, `[Range]`, `[Tooltip]`, `[SerializeReference]` cover most needs [map] |
| **TextMeshPro** | UI text | merged into the uGUI package in Unity 6 [map: verify] |
| **Unity Building Blocks** (6.3) | asset-store components for achievements, leaderboards, multiplayer sessions | new in 6.3 LTS [doc] |
| PSX shader packs | retro look | see [[unity-urp-look-and-psx]] (Kodrin URP-PSX free; Daniel Ilett PSX Shaders Pro paid) |
| **LitMotion**, **MotionKit Pro** | DOTween alternatives | MotionKit Pro listed $15; LitMotion not verified. [doc/unverified] |

**Tween choice rule:** pick one tween library at project start, wrap its calls in a small `Fx` class so a swap touches one file ([[game-feel]] recipes for hit-stop/shake map onto it).

**Install flow:** Window > Package Management > Package Manager > Unity Registry; commit `Packages/manifest.json` and `packages-lock.json` ([[unity-6-project-setup]]). For Git packages use a pinned tag/commit URL, never `master`.

**Public Unity/Obsidian knowledge to learn from (checked 2026-12-03):**
- **devExcale/Unity-Reference**: a real Obsidian vault of personal Unity notes on GitHub; folders Assets, Coding, Components, Designing, Patterns (Singleton, State), Miscellaneous; notes target Unity 2019.4.40f1 (old), 5 commits, no license shown. Useful only as a structure example; nothing was copied here. [doc: repo page]
- **hannesdelbeke unity-deeplink / unity-note-editor**: plugins linking Obsidian notes to Unity assets (open Unity and select an asset from Obsidian; attach notes to assets). Interesting for a game with many assets; not tried. [doc: search summary]
- **ikrima/gamedevguide** is an Unreal/Houdini guide (MIT, MkDocs site; recommends opening the notes in Obsidian), not Unity: skip for this topic. [doc: repo page]
- AndreiVrTutorials/Unity: cheat sheets and best-practice notes, not clearly a vault. [unverified]
- Unity-focused creators worth searching (not opened this pass, so no claims): Jason Weimann, Code Monkey, Sebastian Lague, plus Unity Learn and Unite/GDC talks. Unity's own e-books and "Ultimate guide to profiling" at unity.com/resources.

## Gotchas
- Asset Store packages are imported into `Assets/`; keep them under `ThirdParty/` so updates and deletes are clean ([[unity-6-project-setup]]).
- Pink materials = a shader for the wrong pipeline; use the Render Pipeline Converter or switch the asset, do not switch the project.
- Asset Store "sale" prices move; screenshots of prices go stale in days. Re-check at checkout.
- An asset that edits `ProjectSettings` or adds custom define symbols on import can alter your build; diff after importing.
- Cinemachine 3 upgrade reports of cameras not working after migration exist on the forums; upgrade in a branch. [doc: forum threads via search]
- Asset licensing is per seat and per project; do not redistribute store assets in a public repo.

## Related
- [[unity-urp-look-and-psx]] — shader packs and render features
- [[unity-architecture-patterns]] — the code you wrap tween/DI libraries with
- [[game-dev-resources]] — vetted Godot/Unity docs and which were read
- [[blender-free-asset-sources]] — free art to import
- [[unity-licensing-and-fees]] — seat/pricing context

## Sources (checked 2026-12-03)
- https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineUpgradeFrom2.html ; https://unity.com/blog/engine-platform/see-whats-new-with-cinemachine-3 ; https://discussions.unity.com/t/cinemachine-3-1-5-is-now-available/1691770 (via search summary)
- https://dotween.demigiant.com/pro.php ; https://assetstore.unity.com/packages/tools/visual-scripting/dotween-pro-32416 (via search summary)
- https://odininspector.com/pricing ; https://assetstore.unity.com/packages/tools/utilities/odin-inspector-and-serializer-89041 (via search summary)
- https://github.com/devExcale/Unity-Reference (fetched)
- https://github.com/ikrima/gamedevguide (fetched)
- https://forum.obsidian.md/t/obsidian-unity-bi-directional-links/98835 ; https://discussions.unity.com/t/bringing-bi-directional-notes-to-unity/1622054 (via search summary)
- https://unity.com/blog/unity-6-3-lts-is-now-available (Building Blocks)
