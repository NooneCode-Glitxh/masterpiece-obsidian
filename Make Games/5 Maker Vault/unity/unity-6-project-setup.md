---
description: 'Starting a Unity 6.x project: which version, render pipeline (URP vs HDRP vs Built-In), the project settings that matter, folder layout, assembly definitions, Git + LFS + .gitignore, Unity Version Control. Read before creating or restructuring a Unity project.'
tags: [unity, setup]
updated: 2026-12-03
---
# Unity 6 project setup

## Recommendations
- **Version:** start on **Unity 6.3 LTS** (released Dec 4, 2025, supported to Dec 2027). [doc] Unity 6.6 (Sept 1, 2026) is a "Supported" non-LTS release; 6.7 was in beta in Nov 2026 and is planned as the next LTS (due end of 2026, not out at last check). My pick: build on 6.3 LTS, move to 6.7 LTS after its first patch, skip 6.4 to 6.6.
- **Render pipeline: URP.** Built-In is deprecated from 6.5 (still supported at least to end of 2028), HDRP is in maintenance mode (no new features). Switching later is "very time-consuming" per Unity. [doc] A PSX/moody look is URP territory anyway: [[unity-urp-look-and-psx]].
- Use the 3D template "Universal 3D" for a URP 3D game. Do not mix pipelines; URP and HDRP cannot be used together. [doc]
- Plain C# game logic in its own assembly (see below) so rules and RNG can be tested without the editor.

## How-to / examples
**Settings to set on day one** (Edit > Project Settings):
- Editor: Version Control Mode = **Visible Meta Files**; Asset Serialization = **Force Text** (merge/diff of scenes and prefabs). [doc via Unity VC blog]
- Player: Active Input Handling = **Input System Package (New)** (templates have shipped Both or Old, check it). See [[unity-input-and-ui]].
- Editor > Enter Play Mode Settings: leave **Reload Domain off / Reload Scene only** (default for new projects from 6.6) only if statics are reset by code; see Gotchas.
- Quality: delete unused levels, one URP asset per level; set the target frame rate in code, not by vsync alone.

**Folder layout** (one root so asset-store clutter stays away from your files):
```
Assets/
  _Project/            (sorts to top)
    Art/ Audio/ Data/ Prefabs/ Scenes/ Settings/ Shaders/ UI/
    Scripts/
      Core/            plain C#, no UnityEngine: rules, RNG, payouts  (Casino.Core.asmdef)
      Game/            MonoBehaviours, scene glue                       (Casino.Game.asmdef)
      Editor/          editor-only tools                                (Casino.Editor.asmdef, Editor platform only)
  ThirdParty/          Asset Store imports (keep out of _Project)
```
**Assembly definitions:** Unity's manual says splitting scripts into assemblies means only changed assemblies recompile. Use asmdef for **all** scripts or none: scripts left in the default assembly recompile whenever any asmdef recompiles. [doc, 2018.4 page; the principle is stable, re-check the current page]. In Core.asmdef tick "No Engine References" so engine types cannot leak in. [map]

**.gitignore** (GitHub's Unity template): ignores `/Library/`, `/Temp/`, `/Obj/`, `/Build/`, `/Builds/`, `/Logs/`, `/UserSettings/`, `*.log`, generated `*.csproj`/`*.sln`, `*.apk`, `*.unitypackage`. [doc] Commit: `Assets/` **with every .meta**, `ProjectSettings/`, `Packages/manifest.json`, `Packages/packages-lock.json`. [map for the lock file]

**.gitattributes** (community pattern, adjust):
```
*.unity   merge=unityyamlmerge eol=lf
*.prefab  merge=unityyamlmerge eol=lf
*.asset   merge=unityyamlmerge eol=lf
*.png *.jpg *.psd *.tga *.wav *.ogg *.fbx *.blend filter=lfs diff=lfs merge=lfs -text
```
Register the merge driver once per machine: `git config merge.unityyamlmerge.driver "'<Editor>/Data/Tools/UnityYAMLMerge' merge -p %O %B %A %A"` [map; UnityYAMLMerge path on Windows is in the Editor's Data/Tools folder per Unity docs]. Run `git lfs install` before the first commit of binaries. Track by extension, not by folder, or text .meta files land in LFS too. [doc via Game Developer guide]

**Unity Version Control** is an alternative: 25 GB free/org/month from March 2026 [conflict, see [[unity-licensing-and-fees]]]. Solo with GitHub already in use: stay on Git+LFS.

## Gotchas
- With domain reload off, **static fields and static events are not reset on Play**. Unity's default Enter Play Mode is "reload scene only" for new projects from 6.6. Reset statics with `[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)] static void Reset() { ... }`. [doc: 6.6 announcement; attribute from general knowledge, verify]
- Never commit `Library/`: it is huge and machine-specific. First open after a clone re-imports everything.
- Moving assets outside the editor without their `.meta` breaks references (new GUID). Move in the Project window or move both files.
- Switching to Binary serialization removes mergeability. [doc]
- LFS bandwidth/storage quotas on GitHub are not verified here; check before pushing big art.
- Roadmap: 6.7 LTS is the last Mono release and ships an experimental CoreCLR player; 6.8 targets a CoreCLR editor. [doc, Unity March 2026 post] Keep scripting plain; avoid reflection tricks and domain-reload dependence.

## Related
- [[unity-architecture-patterns]] — what goes in Core vs Game
- [[unity-input-and-ui]] — the input handling setting
- [[unity-licensing-and-fees]] — Personal cap, Version Control terms
- [[godot-to-unity-map]] — concept mapping
- [[blender-export-to-engines]] — FBX/glTF export into `_Project/Art`

## Sources (checked 2026-12-03)
- https://unity.com/blog/unity-6-3-lts-is-now-available (date, support)
- https://unity.com/topics/render-pipelines-strategy-for-2026 (BIRP deprecated in 6.5, HDRP maintenance)
- https://docs.unity.com/en-us/engine/6000.3/manual/render-pipelines/choose-a-render-pipeline/pipeline
- https://discussions.unity.com/t/unity-6-6-is-now-available/1735357 (6.6 date, Enter Play Mode default)
- https://discussions.unity.com/t/coreclr-scripting-and-ecs-status-update-march-2026/1711852 (6.7 last Mono)
- https://raw.githubusercontent.com/github/gitignore/main/Unity.gitignore
- https://unity.com/blog/author-scenes-and-prefabs-with-verson-control and https://docs.unity.com/en-us/engine/current/manual/get-started/project-configuration/version-control/smart-merge (via search summary)
- https://docs.unity3d.com/2018.4/Documentation/Manual/ScriptCompilationAssemblyDefinitionFiles.html (via search summary)
