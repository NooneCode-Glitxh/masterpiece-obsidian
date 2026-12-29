---
description: 'GitHub repos for Windows desktop apps in WPF, .NET, Tauri and Electron: WPF UI libraries, tray icons, Velopack, installers, hotkeys, benchmarking and logging, with license and freshness. Read when choosing a UI kit, updater or helper library for a desktop tool.'
tags: [toolbox, desktop, wpf, tauri, electron]
updated: 2026-12-03
---
# Toolbox: desktop and Windows apps

Stars and last push from the GitHub API on 2026-12-03. Nothing was run.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [velopack/velopack](https://github.com/velopack/velopack) | Installer and delta auto-update for .NET, Rust, Electron and others | MIT | 2511 / 2026-12-03 | Shipping updates without writing an updater |
| [lepoco/wpfui](https://github.com/lepoco/wpfui) | Fluent/Windows 11 look for WPF (Mica, nav view) | MIT | 9790 / 2026-11-17 | WPF tool that should look native on Win 11 |
| [MaterialDesignInXAML/MaterialDesignInXamlToolkit](https://github.com/MaterialDesignInXAML/MaterialDesignInXamlToolkit) | Material theme and controls for WPF | MIT | 16311 / 2026-11-23 | Only if the identity is Material; heavy |
| [Kinnara/ModernWpf](https://github.com/Kinnara/ModernWpf) | Light-weight modern styles | MIT | 4970 / 2026-11-16 | Quick restyle of stock controls |
| [CommunityToolkit/dotnet](https://github.com/CommunityToolkit/dotnet) | MVVM source generators (ObservableProperty, RelayCommand) | custom (MIT per project, not checked here) | 3777 / 2026-03-25 | Less boilerplate in WPF view models |
| [HavenDV/H.NotifyIcon](https://github.com/HavenDV/H.NotifyIcon) | Tray icon for WPF, WinUI and more | MIT | 773 / 2026-11-30 | Background tools; actively maintained |
| [HavenDV/H.Hooks](https://github.com/HavenDV/H.Hooks) | Global keyboard and mouse hooks | MIT | 58 / 2026-11-16 | Global hotkeys beyond RegisterHotKey |
| [Tyrrrz/CliWrap](https://github.com/Tyrrrz/CliWrap) | Run child processes with async output and no console window pops | MIT | 5020 / 2026-12-03 | Launching ffmpeg, git, java from a tool |
| [dotnet/BenchmarkDotNet](https://github.com/dotnet/BenchmarkDotNet) | Real micro-benchmarks | MIT | 11537 / 2026-12-01 | Proving a hot path is fast |
| [Cysharp/ZLogger](https://github.com/Cysharp/ZLogger) | Zero-allocation logging | MIT | 1795 / 2026-11-18 | Logging on a hot path |
| [serilog/serilog](https://github.com/serilog/serilog) | Structured file logging, rolling files | Apache-2.0 | 8058 / 2026-12-02 | Local crash logs and session logs |
| [Fody/Costura](https://github.com/Fody/Costura) | Embed DLLs into one exe | MIT | 2546 / 2026-11-26 | Single-file .NET Framework apps; .NET 8+ has its own single-file publish |
| [tauri-apps/tauri](https://github.com/tauri-apps/tauri) | Rust + webview desktop apps | Apache-2.0 | 113491 / 2026-12-03 | Small, fast web-UI tools |
| [tauri-apps/awesome-tauri](https://github.com/tauri-apps/awesome-tauri) | Plugins, templates, real apps to read | MIT | 8203 / 2026-11-26 | Before writing a Tauri feature |
| [tauri-apps/plugins-workspace](https://github.com/tauri-apps/plugins-workspace) | Official plugins (updater, autostart, single-instance, global-shortcut) | Apache-2.0 | 1858 / 2026-12-03 | Tray-style tools |
| [electron-userland/electron-builder](https://github.com/electron-userland/electron-builder) | Packaging and auto-update for Electron | MIT | 14733 / 2026-12-03 | Electron tools |
| [AvaloniaUI/Avalonia](https://github.com/AvaloniaUI/Avalonia) | Cross-platform .NET UI | MIT | 31908 / 2026-12-03 | If a tool must leave Windows |
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Large real WPF/C++ app; look at Keyboard Manager, FancyZones | MIT | 141747 / 2026-12-03 | Reading how Microsoft handles hooks and shell stuff |
| [Flow-Launcher/Flow.Launcher](https://github.com/Flow-Launcher/Flow.Launcher) | Open C# launcher with plugin system | MIT | 16158 / 2026-12-03 | A reference for a summon-by-hotkey tool |
| [files-community/Files](https://github.com/files-community/Files) | WinUI file manager | MIT | 46957 / 2026-12-02 | A reference for a big native-feeling app |
| [wixtoolset/wix](https://github.com/wixtoolset/wix) | MSI installers | custom (not checked) | 1189 / 2026-11-30 | Only when an MSI is required |

Skip: `hardcodet/wpf-notifyicon` (last push 2024-10-16, H.NotifyIcon is the active one).

## Gotchas
- Pick one UI kit per app and keep the design identity; kits give a default look.
- Global hooks trip antivirus. Use RegisterHotKey first.
- Unsigned installers hit SmartScreen no matter which updater is used.
- Updater code is high-risk code: read it, pin it, and never fetch from an unsigned location.

## Related
- [[desktop-stack-picker]] — which stack to start in
- [[desktop-auto-updates]] — Velopack vs others
- [[desktop-packaging-and-installers]] — shipping
- [[tray-hotkeys-and-autostart]] — tray and hotkey tools
- [[desktop-startup-speed]] — keep libraries light
- [[crash-reports-and-local-logs]] — logging choices
- [[code-signing-and-smartscreen]] — signing
- [[perf-first-desktop]] — performance rules
- [[app-updater-and-supply-chain-security]] — review rules

## Sources
- https://github.com/velopack/velopack
- https://github.com/tauri-apps/awesome-tauri
- https://github.com/lepoco/wpfui
- GitHub API per repo, read 2026-12-03
