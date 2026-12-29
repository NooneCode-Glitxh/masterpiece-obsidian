---
description: 'Shipping a Unity game: Build Profiles and command-line builds, Mono vs IL2CPP for release, Steam (Steamworks.NET vs Facepunch, $100 app fee, timing rules), WebGL limits, Addressables vs plain scenes, crash reporting, 6.6 build-time tools. Read before the first Windows/Steam build or when a build is slow or broken.'
tags: [unity, build, release, steam]
updated: 2026-12-03
---
# Unity build and ship

## Recommendations
- **Ship Windows x64 first**; add WebGL only for a demo (see limits). Test the **built player**, not the editor, before calling anything done (done = someone can run it).
- **Iterate on Mono, release on IL2CPP** if startup and predictability matter; profile both once. Mono builds faster; IL2CPP runs faster and starts faster but builds much longer. Unity gives no numbers. [doc: scripting backends]
- **Scenes and direct references for a small, fixed game.** Unity's manual says small applications with fixed content sizes can usually use the default asset system; reach for Addressables when content grows, is hosted remotely, or needs explicit memory control. Do not use the `Resources` folder in production. [doc via search summary]
- One build script for the whole pipeline so a build is one command (project convention: `build.ps1`, see root rules). Unity batch mode:
  `Unity.exe -batchmode -nographics -quit -projectPath <path> -executeMethod BuildScript.Windows -logFile build.log` [map: standard flags, verify names; the `-executeMethod` static method calls `BuildPipeline.BuildPlayer`].
- Read `build.log` first-error, not the count (global rule).

## How-to / examples
**Build Profiles (Unity 6):** per-platform profiles replace the old Build Settings window: each holds its scene list, scripting defines and platform settings, so "Windows Release", "Windows Dev (profiler)" and "WebGL Demo" are separate saved profiles. [map: I could not fetch the page (404 on the guessed URL); verify in File > Build Profiles. A `-activeBuildProfile` command-line option exists in 6.x docs per memory only, unverified.]
- Dev profile: Development Build + Autoconnect Profiler + Script Debugging off unless needed.
- Release profile: IL2CPP, strip engine code, compression LZ4 for faster loads (WebGL has its own compression, below). [map]

**6.6 build tools [doc: 6.6 announcement]:** Build Analysis window (build history, biggest assets, long dependency chains, per-step timings); Shader Build Settings with DXC for DX12 (Unity's example: clean build from about 1h46m to 32m on one project; vendor numbers, not yours). 6.3 LTS has Shader Build Settings to exclude/convert shader keywords, plus faster Addressables/AssetBundles. [doc]

**Steam:**
- App fee **$100 per product**; steps: sign paperwork, pay fee, bank/tax/identity verification (tax up to 30 days), build the store page, review (1-5 days), a **21-day wait after paying** and a "coming soon" page visible **at least two weeks** for your first few titles. [doc: Steamworks onboarding page]
- **Steamworks.NET** (MIT, wraps the C++ API closely, building against Steamworks SDK 1.65 per its README, install steps at steamworks.github.io/installation) vs **Facepunch.Steamworks** (re-interpretation in idiomatic C#, async callresults, event-style callbacks; NuGet 2.3.3; 2.3.0 split native DLLs by Posix/Windows). Pick Steamworks.NET if you want Valve's docs to map 1:1; Facepunch for nicer C#. [doc: Facepunch wiki; Unity 6 + IL2CPP compatibility for either is **unverified**, test in a real build.]
- Init Steam once at boot, `SteamAPI.RunCallbacks()` each frame, shut down on quit. [map] Keep `steam_appid.txt` out of the shipped build. [map]
- Save data: JSON in `persistentDataPath` plus Steam Cloud later; keep the writer atomic (write temp, then rename) so a crash never corrupts a save.

**WebGL limits (Unity 6 docs) [doc]:** no `System.Threading` (C# multithreading unsupported; native C/C++ threads are experimental and Burst jobs can multithread); no raw IP sockets (WebSocket only); no Unity Cache/Caching API; filesystem is restricted. 6.6 adds Progressive Asset Loading (per scene) and WebAssembly64 (up to 16 GB). Treat WebGL as a demo, not the main target.

**Addressables basics:** `Addressables.LoadAssetAsync<T>(key)` returns a handle; call `Addressables.Release(handle)` when done (reference counted). When adopted, move scenes and Resources data into Addressable groups and load scenes with the Addressables API, not `SceneManager`. A Resources asset also referenced from a scene gets duplicated. [doc via search summary; release semantics from memory, verify on the 2.x pages]

**Crash reporting:**
- Unity Cloud Diagnostics Advanced is **deprecated**; existing customers migrate to Backtrace (from Oct 31, 2024); the User Reporting SDK continues under new Diagnostics. [doc: Unity forum announcements]
- **Sentry Unity SDK** supports console crash reporting; 4.0.0 added logs and user feedback. A third-party comparison lists free tiers of 5,000 errors/month (Sentry) and 25,000 (Backtrace). [unverified: figures from bugnet.io, not the vendors]
- Always also write `Player.log` access into your bug-report flow; Windows player log lives in `%USERPROFILE%\AppData\LocalLow\<Company>\<Product>\Player.log`. [map: known path]
- Pick one, init it first in Bootstrap, strip PII, and do not send anything without opt-in.

**Release checklist:** version in Player settings, clean clone builds, Dev + Release both run, antivirus/SmartScreen test of the exe, save from older version loads, `build.log` clean of warnings you care about, Steam depot uploaded to a beta branch first. See [[plugin-testing-formats-and-shipping]] for the general shipping mindset.

## Gotchas
- IL2CPP builds can take far longer; antivirus exclusions on project and build folders help, and "Optimize for code size and build time" shortens it at a runtime cost. [doc]
- Unity 6.7 is the last Mono release; CoreCLR players are experimental. Do not ship on the experimental player. [doc]
- Shader variants: first launch hitches if variants compile at runtime; warm up with a shader variant collection or use the 6.x Shader Build Settings. [map: verify]
- Steam overlay and achievements need a Steam-launched or `steam_appid.txt` run during development.
- A build that passes in the editor can fail from stripped code (IL2CPP stripping, reflection); keep `link.xml` for anything reflected.
- WebGL: no threading, large first download, audio needs a user gesture to start in browsers. [map]

## Related
- [[unity-performance]] — profile builds, IL2CPP trade-offs
- [[unity-6-project-setup]] — version choice and settings
- [[unity-multiplayer-options]] — transports under WebGL
- [[unity-licensing-and-fees]] — Personal tier limits and Pro price
- [[crash-reports-and-local-logs]] — reading logs on a Windows machine
- [[plugin-testing-formats-and-shipping]] — shipping checklist habits
- [[godot-export-and-steam]] — shipping the Godot version

## Sources (checked 2026-12-03)
- https://partner.steamgames.com/doc/gettingstarted/onboarding ($100, 21 days, 2 weeks, verification)
- https://github.com/rlabrecque/Steamworks.NET (MIT, SDK 1.65)
- https://wiki.facepunch.com/steamworks/ and https://www.nuget.org/packages/Facepunch.Steamworks (via search summary)
- https://docs.unity.com/en-us/engine/current/manual/programming-environment/scripting-backends/intro (via search summary)
- https://docs.unity3d.com/Manual/webgl-technical-overview.html (via search summary)
- https://discussions.unity.com/t/unity-6-6-is-now-available/1735357 ; https://unity.com/blog/unity-6-3-lts-is-now-available
- https://docs.unity3d.com/Packages/com.unity.addressables@2.8/manual/convert-resources-system.html (via search summary)
- https://discussions.unity.com/t/deprecation-announcement-cloud-diagnostics-advanced-cda/1488742/1 ; https://docs.sentry.io/platforms/unity ; https://bugnet.io/blog/sentry-vs-crashlytics-for-unity-games (via search summary)
