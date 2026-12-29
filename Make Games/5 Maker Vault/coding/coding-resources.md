---
description: 'Curated primary-source links for desktop performance, file safety and Windows shell behavior. Read when you need the official page behind a coding rule.'
tags: [coding]
updated: 2026-12-03
---
# Coding resources

## Recommendations
- Official docs first (Microsoft Learn, Tauri, Electron, git-scm, MSYS2). Re-read the exact version's page before using an unfamiliar API.

## How-to / examples
| Question | Read |
|---|---|
| WPF Dispatcher, UI thread rules | https://learn.microsoft.com/en-us/dotnet/desktop/wpf/advanced/threading-model |
| Tauri async vs sync commands, state, channels | https://v2.tauri.app/develop/calling-rust/ |
| Tauri IPC model | https://v2.tauri.app/concept/inter-process-communication/ |
| Electron performance checklist | https://www.electronjs.org/docs/latest/tutorial/performance |
| Atomic replace in .NET | https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace |
| Win32 ReplaceFile errors and guarantees | https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-replacefilew |
| Flush to disk | https://learn.microsoft.com/en-us/dotnet/api/system.io.filestream.flush?view=net-9.0 |
| Long paths | https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation |
| PowerShell native arg parsing, `--`, `--%` | https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing |
| MSYS2 path conversion | https://www.msys2.org/docs/filesystem-paths/ |
| Line endings | https://git-scm.com/docs/gitattributes |

Notes built from these: [[perf-first-desktop]], [[safe-persistence]], [[windows-gotchas]].

## Gotchas
- The MSYS2 page does not document `MSYS_NO_PATHCONV` or the `//c` trick; those rest on a hands-on test (see [[windows-gotchas]]).
- Not covered by sources read: JUCE, Godot, Luau, Fabric, Rust file-write equivalents.

## Related
- [[code-style]] — the priorities these sources support
- [[ai-workflow-resources]] — sibling source list for Claude Code rules

## Sources
- Links in the table, fetched 2026-12-03.
