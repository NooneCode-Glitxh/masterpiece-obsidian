---
description: 'Unity performance workflow and fixes: Profiler, Frame Debugger, Memory Profiler, GC allocation rules, ObjectPool, SRP Batcher vs GPU instancing, Burst/Jobs basics, Mono vs IL2CPP. Read when a Unity build hitches, drops frames, or before setting performance budgets.'
tags: [unity, performance]
updated: 2026-12-03
---
# Unity performance

## Recommendations
- **Measure first, in a Development Build** (not the editor), with the Profiler attached. Editor numbers include editor overhead and domain-reload noise. [map: standard practice; Unity's Profiler docs cover it]
- Budget: 60 fps = 16.6 ms per frame total; leave headroom (aim ~12 ms CPU and GPU each on the target machine). See [[eng-latency-numbers-and-budgets]] and [[responsiveness-and-latency]].
- **Steady-state gameplay allocates 0 bytes per frame**, or close. Unity's GC page: ideal is 0 B/frame; 1 KB/frame at 60 fps is 3.6 MB per minute for the collector, and a GC about once per second hurts. [doc]
- Fix the biggest bar in the profiler, re-measure, stop. No speculative optimizing (priority stack: responsiveness first, but proven).

## How-to / examples
**Workflow:**
1. Build with Development Build + Autoconnect Profiler (or connect from the Profiler window).
2. CPU module > Timeline/Hierarchy; sort by time; turn on **Call Stacks** for `GC.Alloc` samples to see what allocates; the Hierarchy view has a GC.Alloc column per frame/thread. [doc]
3. **Frame Debugger** (Window > Analysis): step draw calls of one frame, see why batches break. [doc]
4. **Memory Profiler** package: snapshots, compare for leaks and fragmentation; the built-in memory module is only high level. [doc]
5. **Profile Analyzer** package: compare two captures (before/after). It reads `.pdata`; open a `.data` capture in the Profiler first and Pull Data. [doc]
6. Rendering Debugger Display Stats shows CPU/GPU numbers in a dev build without the editor attached. [doc]

**Common allocators:** string concatenation or `ToString()` per frame, LINQ in `Update`, `foreach` over non-array collections in old runtimes (check in profiler, do not assume), boxing (`object`), closures/lambdas capturing locals, `new List<>` per call, `GetComponents` (array) vs `GetComponents(list)`, `Physics.RaycastAll` (use `NonAlloc`/buffer overloads). [map except where profiled]

**Pooling (built-in `UnityEngine.Pool`):**
```csharp
pool = new ObjectPool<Chip>(
    createFunc: () => Instantiate(chipPrefab),
    actionOnGet: c => c.gameObject.SetActive(true),
    actionOnRelease: c => c.gameObject.SetActive(false),
    actionOnDestroy: c => Destroy(c.gameObject),
    collectionCheck: true, defaultCapacity: 10, maxSize: 50);
var chip = pool.Get();  /* ... */  pool.Release(chip);
```
`Release` over `maxSize` destroys the item; `collectionCheck` catches double release; not thread-safe. Also `ListPool<T>.Get(out var list)` for temp lists. [doc]

**Draw cost:**
- **SRP Batcher** (URP default path): a shader is compatible if all material properties are in one `UnityPerMaterial` CBUFFER and engine properties in `UnityPerDraw`. Shader Graph shaders comply automatically; hand-written HLSL must declare them. A `MaterialPropertyBlock` on a renderer **opts it out**. [doc] Use separate material instances, or `GPU instancing` for many identical meshes with the same material (Unity says instancing can beat the SRP Batcher there). [doc]
- Static meshes: mark Static for batching/GI; share materials; atlas small props.
- Realtime lights and shadows are the usual GPU cost: bake where possible ([[unity-urp-look-and-psx]]).

**Burst + Jobs basics:** for heavy number work (many agents, procedural meshes) write a `struct : IJob` / `IJobParallelFor` with `[BurstCompile]` and native collections. For a card game this is almost never needed; do not add it until the profiler shows CPU-bound loops. [map: opinion]

**Scripting backend:** Mono builds faster; IL2CPP typically runs faster with shorter startup (Mono JIT warmup). Mono is the default where both exist; Windows supports both. IL2CPP "Optimize for code size and build time" shortens builds at a runtime cost; antivirus exclusions for project and build folders help. Unity gives no benchmark numbers. [doc] Iterate on Mono, test and ship on IL2CPP if startup and predictability matter, and profile both once.

## Gotchas
- Profiling in the editor with Deep Profile on distorts everything; use it only for call-tree digging.
- Profiler captures from old Unity versions have no GC.Alloc data. [doc]
- Frame Debugger shows batch-break reasons; if every object is its own batch, look for MaterialPropertyBlock or non-compliant shaders.
- `Instantiate`/`Destroy` in gameplay (chips, VFX, projectiles) causes spikes: pool them.
- 6.7 is the last Mono release and ships an experimental CoreCLR player; do not benchmark CoreCLR numbers into decisions yet. [doc: Unity March 2026 post]
- Vsync and `Application.targetFrameRate` interplay: set `QualitySettings.vSyncCount` deliberately or the target is ignored. [map: verify]

## Related
- [[unity-urp-look-and-psx]] — low-res rendering is also a performance lever
- [[unity-architecture-patterns]] — where pooling and caching fit
- [[unity-build-and-ship]] — IL2CPP and development build settings
- [[eng-latency-numbers-and-budgets]] — general budgets
- [[game-feel]] — hit-stop and time scale cost nothing but must not allocate
- [[eng-measure-first-performance]] — the stack-independent measure-first method
- [[godot-3d-performance]] — the Godot performance workflow

## Sources (checked 2026-12-03)
- https://docs.unity.com/en-us/engine/6000.3/manual/analysis/performance-memory/managed-memory/garbage-collector
- https://docs.unity.com/en-us/engine/current/script-reference/unityengine/pool/objectpool1 (constructor, example)
- https://docs.unity3d.com/Manual/SRPBatcher-Incompatible.html and https://docs.unity3d.com/Manual/urp/shaders-in-universalrp-srp-batcher.html (via search summary)
- https://unity.com/resources/ultimate-guide-to-profiling-unity-games-unity-6 (Unity's profiling e-book; listed, not read)
- https://docs.unity.com/en-us/engine/6000.3/manual/programming-environment/scripting-backends/intro (via search summary)
- https://docs.unity3d.com/6000.1/Documentation/Manual/ProfilerWindow (via search summary)
