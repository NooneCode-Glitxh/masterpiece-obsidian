---
description: 'Saving state without corrupting it on Windows: temp-file + replace, flush to disk, backups, .NET File.Replace and ReplaceFile failure modes. Read before writing any save, settings or config file code.'
tags: [coding]
updated: 2026-12-03
---
# Safe persistence

Related: [[windows-gotchas]], [[perf-first-desktop]], [[code-style]].

## Recommendations
- Priority 2 in [[code-style]]: state persists between sessions, saves and restores fast and exact, and failures leave data intact.
- Never overwrite the live file in place. Write a temp file in the same folder, flush it, then replace.

## How-to / examples
Pattern: write `save.json.tmp` (same directory = same volume), flush to disk, swap in with a backup.
```csharp
static void SaveAtomic(string path, byte[] bytes)
{
    var tmp = path + ".tmp";
    using (var fs = new FileStream(tmp, FileMode.Create, FileAccess.Write, FileShare.None))
    {
        fs.Write(bytes);
        fs.Flush(true);                     // flushToDisk: clears intermediate OS buffers
    }
    if (File.Exists(path))
        File.Replace(tmp, path, path + ".bak");   // keeps previous version as .bak
    else
        File.Move(tmp, path);
}
```
- `File.Replace(source, dest, backup)`: source replaces dest, dest is kept as backup (existing backup is overwritten). Pass `null` for no backup. Source, dest (and backup) must be on the same volume: different volumes raise an exception, and a backup on another volume is deleted.
- Underlying Win32 `ReplaceFile` preserves creation time, short name, object ID, DACLs, encryption, compression, named streams of the original.
- `FileStream.Flush()` also flushes the OS buffer; `Flush(true)` additionally clears all intermediate file buffers. Use `true` for save files.
- Startup recovery: if `path` is missing or fails to parse, try `path.bak`, then a stray `path.tmp` only if it parses. Log which was used.
- Run saves off the UI thread ([[perf-first-desktop]]); debounce frequent saves and serialize writes through one queue so two saves never race.

ReplaceFile failure results (Microsoft): `ERROR_UNABLE_TO_REMOVE_REPLACED` (1175): both files keep original names, so nothing lost. `ERROR_UNABLE_TO_MOVE_REPLACEMENT` (1176): with a backup name given, both keep their original names; without one, the replaced file is gone and the replacement exists under its temp name. `ERROR_UNABLE_TO_MOVE_REPLACEMENT_2` (1177): the replacement exists under its temp name but took over the old file's streams/attributes; the old file survives under the backup name. Lesson: always pass a backup name, and recovery must look at `.tmp` and `.bak`.

Convention (engineering practice, not from a cited source): put an integer `schemaVersion` in every save file, migrate older versions on load step by step, never mutate the file until the new one is fully written, keep one rolling backup before each migration.

## Gotchas
- Another process (antivirus, indexer, the app's own second instance) holding the file can make `Replace` fail with `IOException`; retry a few times with short delays, then surface the error without deleting anything.
- `File.Replace` throws `UnauthorizedAccessException` when a file is read-only; also if paths are directories.
- `StreamWriter` with AutoFlush does not flush encoder state (UTF-8 partial chars); dispose or `Flush()` the writer before closing.
- No true multi-file atomicity: if state spans several files, write one manifest last or use a single file.
- The `.tmp` must live next to the target, not in `%TEMP%` (possible cross-volume).

## Defaults
- Default save routine = temp + `Flush(true)` + `File.Replace` with `.bak`. Tauri/Rust equivalent not verified in this pass (not covered by sources read).

## Related
- [[scenarios-and-states]] — autosave and restore UX on top of the write pattern
- [[data-and-saving]] — same never-corrupt rules for Roblox player data
- [[coding-resources]] — official File.Replace and flush docs
- [[eng-failure-and-resilience]] — degrade gracefully when a write fails
- [[pcwin-backups-and-recovery]] — the user-side backups that sit above atomic writes
- [[desktop-auto-updates]] — migrating saved state across app updates
- [[juce-parameters-state-and-presets]] — the same never-corrupt rules for plugin state
- [[gl-save-and-load-design]] — versioned, atomic saves for games

## Sources
- https://learn.microsoft.com/en-us/dotnet/api/system.io.file.replace
- https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-replacefilew
- https://learn.microsoft.com/en-us/dotnet/api/system.io.filestream.flush?view=net-9.0
