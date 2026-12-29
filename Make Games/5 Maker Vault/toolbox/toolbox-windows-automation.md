---
description: 'Windows automation repos: PowerToys, AutoHotkey v2 and its libraries, winget and winget-dsc, Scoop, Chocolatey, PowerShell tooling (PSScriptAnalyzer, Pester), tiling window managers, text expanders, UI automation libraries, with license, stars and freshness. Read when scripting the PC, setting up a machine or picking a hotkey tool.'
tags: [toolbox, windows, autohotkey, powershell, winget]
updated: 2026-12-03
---
# Toolbox: Windows automation

Read from the GitHub API on 2026-12-03 [src]. Nothing installed or run. Safe system tweaks live in [[pcwin-safe-windows-tuning]]; app-side tray and hotkey code in [[tray-hotkeys-and-autostart]].

## Recommendations
- Good rules for automation: do not pop console windows on the user's desktop, and ask before changing system or security settings. Prefer tools that run hidden and undoable.
- Debloat scripts (below) change system settings. Read the script, make a restore point first, never run one blind.

## How-to / examples
### Utilities and scripting
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Keyboard Manager, FancyZones, Run launcher, Awake and more | MIT | 141748 / 2026-12-03 | Best first install for hotkeys without code |
| [AutoHotkey/AutoHotkey](https://github.com/AutoHotkey/AutoHotkey) | Macro and automation language | GPL-2.0 | 13592 / 2026-11-29 | Use v2 only; v1 syntax differs |
| [AutoHotkey/Ahk2Exe](https://github.com/AutoHotkey/Ahk2Exe) | Compile a script to an exe | WTFPL | 831 / 2026-03-19 | Compiled exes can trip antivirus |
| [thqby/vscode-autohotkey2-lsp](https://github.com/thqby/vscode-autohotkey2-lsp) | VS Code language support for v2 | LGPL-3.0 | 314 / 2026-11-29 | |
| [Descolada/AHK-v2-libraries](https://github.com/Descolada/AHK-v2-libraries) | UIA, OCR, Misc libraries | MIT | 199 / 2026-07-05 | UIA lib = read and click app controls |
| [thqby/ahk2_lib](https://github.com/thqby/ahk2_lib) | Large v2 library set | MIT | 559 / 2026-05-20 | |
| [G33kDude/cJson.ahk](https://github.com/G33kDude/cJson.ahk) | Fast JSON | 0BSD | 122 / 2025-10-01 | |
| [TheArkive/JXON_ahk2](https://github.com/TheArkive/JXON_ahk2) | JSON in pure v2 | MIT | 72 / **2022-12-18** | Stale; works but unmaintained |
| [espanso/espanso](https://github.com/espanso/espanso) | Text expander | GPL-3.0 | 14875 / 2026-11-30 | |
| [gerardog/gsudo](https://github.com/gerardog/gsudo) | sudo for Windows | MIT | 6089 / 2026-11-30 | Elevation per command; keep elevated installs deliberate |
| [sharkdp/hyperfine](https://github.com/sharkdp/hyperfine) | Command benchmarking | Apache-2.0 | 29453 / 2026-11-01 | Time a startup script |
| [WinMerge/winmerge](https://github.com/WinMerge/winmerge) | Diff and merge | GPL-2.0 | 9433 / 2026-12-02 | |
| [microsoft/terminal](https://github.com/microsoft/terminal) | Windows Terminal | MIT | 105588 / 2026-12-03 | |

### Package managers and machine setup
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [microsoft/winget-cli](https://github.com/microsoft/winget-cli) | winget | MIT | 26671 / 2026-12-03 | |
| [microsoft/winget-pkgs](https://github.com/microsoft/winget-pkgs) | Manifest repo | MIT | 11410 / 2026-12-03 | Search a package id here |
| [microsoft/winget-dsc](https://github.com/microsoft/winget-dsc) | DSC resources for `winget configure` files | MIT | 161 / 2026-12-02 | A YAML file that rebuilds the machine; the repo has no description, so check docs before relying on it |
| [microsoft/winget-create](https://github.com/microsoft/winget-create) | Manifest creator for publishing | MIT | 672 / 2026-11-11 | For publishing your own apps |
| [ScoopInstaller/Scoop](https://github.com/ScoopInstaller/Scoop) | Per-user installer, no admin | NOASSERTION | 24855 / 2026-12-02 | Portable, easy to remove |
| [ScoopInstaller/Main](https://github.com/ScoopInstaller/Main) | Default bucket | Unlicense | 1891 / 2026-12-03 | |
| [ScoopInstaller/Extras](https://github.com/ScoopInstaller/Extras) | GUI apps bucket | Unlicense | 2185 / 2026-12-03 | |
| [chocolatey/choco](https://github.com/chocolatey/choco) | Chocolatey | NOASSERTION | 11583 / 2026-12-03 | Admin needed; winget plus Scoop covers it |
| [Raphire/Win11Debloat](https://github.com/Raphire/Win11Debloat) | Removes apps, changes settings | MIT | 64250 / 2026-12-02 | Gate-list territory: system settings |
| [ChrisTitusTech/winutil](https://github.com/ChrisTitusTech/winutil) | Install and tweak GUI | MIT | 67098 / 2026-12-01 | Same warning |

### PowerShell and UI automation
| Repo | What | License | Stars / push |
|---|---|---|---|
| [PowerShell/PowerShell](https://github.com/PowerShell/PowerShell) | PowerShell 7 | MIT | 56406 / 2026-12-03 |
| [PowerShell/PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer) | Lint for .ps1 | MIT | 2202 / 2026-11-23 |
| [pester/Pester](https://github.com/pester/Pester) | Test framework for PowerShell | NOASSERTION | 3390 / 2026-12-03 |
| [FlaUI/FlaUI](https://github.com/FlaUI/FlaUI) | .NET UI automation (UIA2/UIA3) | MIT | 3237 / 2026-08-13 |
| [pywinauto/pywinauto](https://github.com/pywinauto/pywinauto) | Python GUI automation | BSD-3-Clause | 6484 / 2026-11-08 |

### Window managers
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [LGUG2Z/komorebi](https://github.com/LGUG2Z/komorebi) | Tiling WM | NOASSERTION | 15445 / 2026-11-29 | License is custom; read it for commercial use |
| [glzr-io/glazewm](https://github.com/glzr-io/glazewm) | Tiling WM | GPL-3.0 | 13075 / 2026-06-20 | Lower activity this year |

## Gotchas
- Scheduled tasks: no helper repo with traction turned up in a GitHub search. Built-in `Register-ScheduledTask` and `schtasks` are enough; run hidden with `-WindowStyle Hidden` or a `pwsh` launcher rather than a console.
- Project `.ps1` scripts run prompt-free only through the allowed forms in the global agent rules (build.ps1, verify.ps1, and so on).
- HN had one 2026 AutoHotkey post (v1 vs v2 wiki page, 2 points) [community]; no deeper signal.
- UI automation libraries are for testing your own apps (FlaUI) or scripting; automating other people's apps may break their terms.

## Related
- [[pcwin-safe-windows-tuning]] — which tweaks are safe
- [[pcwin-useful-free-tools]] — end-user tool list
- [[tray-hotkeys-and-autostart]] — app-side hotkeys
- [[toolbox-desktop-and-windows]] — WPF and Tauri repos
- [[toolbox-dev-utilities]] — CLI helpers

## Sources
- GitHub API repository endpoints — all rows, checked 2026-12-03
- https://hn.algolia.com/api/v1/search?query=AutoHotkey — HN activity, checked 2026-12-03
