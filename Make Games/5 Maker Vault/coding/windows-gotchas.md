---
description: 'Windows dev traps: PowerShell vs Git Bash argument handling, path conversion, long paths, CRLF, git habits. Read before running shell commands, writing scripts or paths on Windows.'
tags: [coding]
updated: 2026-12-03
---
# Windows gotchas

Related: [[safe-persistence]], [[perf-first-desktop]], [[code-style]].

## Recommendations
- Use forward slashes in paths passed to tools (node, npx, git, cargo); Win32 file APIs accept `/` except with the `\\?\` prefix.
- Pick the shell per task: PowerShell for Windows-native tools and `.ps1`; Git Bash for POSIX one-liners. Do not mix quoting styles in one command.

## How-to / examples
PROVEN by hands-on test (Windows 11, 2026-12-03):
1. **PowerShell strips `--`.** Args after a bare `--` do not arrive as written. Microsoft's docs say `--` is only consumed for PowerShell commands (cmdlets/functions/scripts), and is passed through to native executables; the failure seen was likely through `npx`/`npm`, which resolve to `.ps1` shims (scripts) in PowerShell (inference), so do not rely on `--` surviving through PowerShell. Fix: run the command from Git Bash, or use the stop-parsing token for native exes: `tool --% args with -- here`, or quote it as `'--'`.
2. **Git Bash converts `/c` to `C:/`.** An arg that looks like a Unix path is rewritten. Example: `cmd /c dir` becomes `cmd C:/ dir`. Fix: `MSYS_NO_PATHCONV=1 cmd /c dir` (also `cmd //c dir`).
3. **`npx` with backslash paths can lose the backslashes.** Use forward slashes: `npx tool C:/Users/me/Documents/proj`, not `C:\Users\me\...`.

From the docs:
- MSYS2/Git Bash converts arguments that "look like Unix paths" when calling native Windows exes: `--dir=/foo` -> `--dir=C:/msys64/foo`; colon lists become semicolon lists. It can mangle non-paths. Exclude with `MSYS2_ARG_CONV_EXCL='*'` (all) or `MSYS2_ARG_CONV_EXCL='--dir='` (prefix list, `;`-separated). Env vars have `MSYS2_ENV_CONV_EXCL`. (`MSYS_NO_PATHCONV` is the Git for Windows switch; it is proven here but not on the MSYS2 page.)
- PowerShell argument mode metacharacters: space ' " ` , ; ( ) { } | & < > @ # (`< > @ #` only at token start). Quote paths with spaces.
- Stop-parsing `--%`: rest of line is literal, only `%VAR%` env expansion; ends at newline or pipe; no redirection after it.
- PowerShell 7.3+ `$PSNativeCommandArgumentPassing` default `Windows` on Windows: quotes in args are preserved; `.bat/.cmd/cmd.exe/.js/.vbs` still use legacy passing. Passing a batch file raw cmd.exe line: never pass untrusted input.
- End-of-parameters `--` for PowerShell commands only; for external commands the string `--` is passed through (doc example).
- Backtick line continuation breaks with a trailing space; prefer splatting.
- Tilde `~` expands only at the start of a PowerShell path argument.

Long paths:
- MAX_PATH is 260 chars including drive and NUL; creating a directory needs room for an 8.3 name (limit MAX_PATH-12).
- `\\?\` prefix gives ~32,767 chars but then no `/`, no `.` or `..`, no relative paths.
- Win10 1607+: set `HKLM\SYSTEM\CurrentControlSet\Control\FileSystem\LongPathsEnabled` = 1 (DWORD) AND declare `<ws2:longPathAware>true</ws2:longPathAware>` in the app manifest. Value is cached per process at first file call; reboot may be needed.
```powershell
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```
(This changes a system setting and needs admin rights; check with whoever owns the machine first.)

Git line endings:
- Repo-enforced: `.gitattributes` with `* text=auto`; force LF for shell scripts and CRLF for batch:
```gitattributes
* text=auto
*.sh  text eol=lf
*.bat text eol=crlf
*.png -text
```
- Renormalize an existing repo from a clean tree: `git add --renormalize .` then commit.
- `core.autocrlf=true` only normalizes files you add; `text=auto` in `.gitattributes` applies to every contributor.
- `core.safecrlf=warn|true` flags irreversible conversions.

## Gotchas
- A shell that "succeeds" may have received altered args. When a command misbehaves, echo what the program actually received before changing flags.
- Do not pass backslash paths through anything that treats `\` as an escape (npx, bash, JSON strings).
- Files longer than MAX_PATH silently break tools that were not manifest-opted-in even with the registry key set.
- Scripts with CRLF break `#!/bin/sh` shebangs (hence `eol=lf` for `.sh`).
- Git for Windows ships its own bash; PATH order decides whether `bash` is Git Bash or WSL.

## Defaults
- Items 1-3 were reproduced by a hands-on test; everything under "From the docs" comes from the cited pages.

## Related
- [[claude-code-practices]] — hooks and scripts run in these shells
- [[godot4-patterns]] — headless Godot CLI runs from these shells
- [[coding-resources]] — official pages for path and shell behaviour

## Sources
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing
- https://www.msys2.org/docs/filesystem-paths/
- https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation
- https://git-scm.com/docs/gitattributes
- Items marked PROVEN: hands-on tests, 2026-12-03.
