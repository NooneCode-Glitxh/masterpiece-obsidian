---
description: 'Exporting a Godot 4 game: templates, presets, feature tags, Windows signing and PCK limits, shader baker, web export limits (threads, Compatibility only, audio), Android notes, and GodotSteam (GDExtension, repo moved to Codeberg, overlay/appid gotchas). Read before shipping a build or integrating Steam.'
tags: [game-dev, godot, export, steam]
updated: 2026-12-03
---
# Godot export and Steam

Docs version 4.7 (stable 4.7.2, 2026-08-18). Steam and Android parts are thinner than the rest; unverified items are listed at the end.

## Recommendations
- Windows desktop first; `export_presets.cfg` committed; icon + version in `project.godot` Steam spending (app fee) is a money step, so decide it deliberately.
- Done = the exported build runs: export, run the exe, screenshot, not "exports without error".

## How-to / examples
**Export basics (docs `exporting_projects`).**
- Install templates via Editor > Manage Export Templates (pick platform and architecture; or install from a `.tpz`). 4.7 adds a downloader that fetches templates per platform/architecture. Templates are version-keyed: the godot-ci image keeps them under `~/.local/share/godot/export_templates/<version>.stable`, so a project locked to 4.7.1 needs 4.7.1 templates (matching rule not stated on the docs page I read).
- Resource modes: all, selected scenes + deps, selected resources + deps, all except checked, dedicated server (placeholders for visual resources). Include non-resource files (json/csv/txt) with the non-resource filter. Names starting with `.` are never exported.
- PCK (default, uncompressed, fast reads) vs ZIP (smaller, slower, readable by any tool). 4.6 adds delta-encoded patch PCKs (patches hold only changed resource data).
- `.godot/export_credentials.cfg` holds passwords/keys: never commit ([[godot4-patterns]]). Export All fails if any preset has no Export Path. Preset names are quoted in CLI: `godot --headless --path . --export-release "Windows Desktop" build/game.exe` (directory must exist).
- Test the **exported** build, not only the editor: `res://` is packed, `user://` paths, `.remap` filenames, and shader first-run hitches show up only there ([[godot-3d-performance]]).

**Feature tags (docs `feature_tags`).** Built-in: `debug`, `release`, `template`, `editor`, platforms (`windows`, `web`, `pc`, `mobile`...), `dedicated_server`, `shader_baker`, `movie`, `threads`/`nothreads`. `OS.has_feature("debug")` at runtime. Custom tags go in the export preset's features field (ignored when running from the editor). Per-feature settings override: `setting.feature = value` in project settings, read with `ProjectSettings.get_setting_with_override()` (plain `get_setting()` ignores tags). Use for debug overlays: gate on `OS.has_feature("debug")` so release builds drop cheats/FPS overlay.

**Windows (docs `exporting_for_windows`).**
- x86_64 default; `arm64` builds do not run on x86_64 PCs; avoid `x86_32`.
- Project icon auto-converts to ICO; make an ICO by hand for sharp small sizes. 4.5 release notes: Windows metadata editing no longer needs rcedit.
- **Code signing:** needs `SignTool.exe` (Windows SDK) or `osslsigncode` plus a package-signing certificate; Editor Settings > Export > Windows > Sign Tool; preset Options > Codesign > Enabled + Identity. Environment variables override the menu: `GODOT_WINDOWS_CODESIGN_IDENTITY_TYPE`, `GODOT_WINDOWS_CODESIGN_IDENTITY`, `GODOT_WINDOWS_CODESIGN_PASSWORD` (and `GODOT_SCRIPT_ENCRYPTION_KEY`). They silently win over the menu. Never put the password in a script or repo ([[secrets-in-code-and-leak-response]]). SmartScreen reputation and certificate types: [[code-signing-and-smartscreen]].
- Embedded PCK: exe + PCK must stay under about 3.89 GB (PCK itself about 3.75 GB). Otherwise ship `.pck` beside the exe.
- Installer/packaging: [[desktop-packaging-and-installers]].

**Shader baker (4.5+).** Export preset > Shader Baker > Enabled: bakes intermediate shader format into the PCK to cut first-launch load (mostly D3D12/Metal). Not for web, headless exports or Compatibility. Does not remove in-game compile hitches ([[godot-3d-performance]]). Remember 4.6 made D3D12 default only for **new** Windows projects.

**Web export (docs `exporting_for_web`) - likely the wrong target for a 3D card-table game.**
- **Only the Compatibility renderer** works (Forward+/Mobile not supported); a Forward+ look (SSR, SDFGI, volumetric fog...) will not carry over. C# projects cannot export to web in Godot 4.
- Threads need `SharedArrayBuffer`: HTTPS plus `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp` headers. Since 4.3 the default is single-threaded (works on itch.io, Poki, CrazyGames, at some performance cost).
- Audio: 4.3+ default Sample playback (low latency, no effects/reverb/Doppler); Stream playback restores them but adds latency. Autoplay blocked until a click ([[godot-audio]]).
- Serve `.wasm`/`.pck` compressed (wasm gzips to about a quarter); itch.io does not compress for you. `user://` needs IndexedDB/cookies (not in private mode). Only HTTP, WebSocket client and WebRTC networking ([[small-multiplayer-netcode]]). Background tabs pause. Gamepads appear only after a button press.

**Android (not researched in depth).** 4.6-4.7 release notes: Gradle builds from the Android editor via the GABE companion app, GABE stable in 4.7, 4.7 splash-screen option, 4.5 edge-to-edge and 16 KB page support. godot-ci stores the keystore Base64-encoded with alias/password as CI secrets for release builds. Read `exporting_for_android` before any Android work.

**GodotSteam.**
- **Repo moved:** `github.com/godotsteam/godotsteam` is **archived** (archived by the owner 2026-11-10 per the page; API shows `archived: true`, last push 2026-11-08, tag v4.24) and points to `codeberg.org/godotsteam/godotsteam`. Use Codeberg releases, the Godot Asset Library or the Godot Asset Store; pin the version in the project file. Whether Asset Library copies track Codeberg was not checked.
- Codeberg README: Godot 4.x Community Edition, current build 4.24, Steamworks SDK 1.65 (4.21 or newer supports it). Install as **GDExtension** (or a custom engine build / precompiled editor). Releases have broken compatibility before (4.21 renamed the ControllerPad enum to SteamControllerPad), so read the compatibility table before upgrading.
- Do **not** mix GDExtension with the module builds, and for the GDExtension use the **standard** Godot export templates (GodotSteam's own templates are for the module route) - from the GitHub README text quoted in search results; verify on Codeberg. A GDExtension built for Godot 4.4.1 will not load in 4.4.0 (forum report): match versions exactly.
- Overlay: does not work when running from the editor with Forward+ (works with Compatibility); should work in exports launched through Steam (GodotSteam README, search-result quote). Plan Steam testing on an export.
- Steam-installed Godot on Windows may ship an outdated `steam_api64.dll`; replace with GodotSteam's copy or the plugin may fail to load (Codeberg README).
- Dev loop: `steam_appid.txt` with your app id (480 is Valve's public Spacewar test id; well known, not from a source I read) next to the exe/project for local runs; **do not ship it in the release depot** (third-party tutorial, bugnet.io; verify). Print `Steam.steamInitEx()` result when init fails; common causes listed there: Steam not running/logged in, no app id, GodotSteam build mismatching Godot version.
- Money/accounts: the Steamworks app fee, tax forms and SteamPipe upload are the developer's own steps (not researched here); a Steam build is a spending decision.
- Verify in an export: Steam running, init returns OK, overlay opens, achievement call round-trips. Overlay behavior must be confirmed by eye on a real screen.

## Gotchas
- An unsigned exe plus a fresh download = SmartScreen warning ([[code-signing-and-smartscreen]]).
- CLI export fails silently if the preset name is misspelled: check the exit code and that the output file exists.
- Custom feature tags do not apply in the editor, so `OS.has_feature("my_tag")` is false while testing there.
- Dedicated-server export strips visuals; do not use it for the normal game.
- If you later need a patch workflow, 4.6 patch PCKs are new; test applying them before relying on them.

## Related
- [[godot-testing-and-ci]] — headless export in GitHub Actions
- [[godot-3d-performance]] — shader baker, pipeline hitches, profile exported builds
- [[code-signing-and-smartscreen]] — certificates and reputation
- [[desktop-packaging-and-installers]] — installers vs zip, if not Steam
- [[mod-and-game-pages]] — store/itch page content once there is a build
- [[unity-build-and-ship]] — shipping the Unity version

## Sources
- https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html, exporting_for_windows.html, exporting_for_web.html, feature_tags.html (checked 2026-12-03)
- https://godotengine.org/releases/4.5/ , /4.6/ , /4.7/ ; https://godotengine.org/download/archive/
- https://github.com/godotsteam/godotsteam (archived notice); https://codeberg.org/godotsteam/godotsteam (README via fetch 2026-12-03); godotsteam.com returned 403 to fetch
- https://github.com/abarichello/godot-ci
- https://bugnet.io/blog/fix-godotsteam-not-initializing (third-party, unverified)
