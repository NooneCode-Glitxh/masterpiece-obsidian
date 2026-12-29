---
description: 'Keep the UI thread free in WPF, Tauri and Electron: which thread runs what, what blocks, snippets. Read before writing any desktop app code that does I/O, parsing or long work.'
tags: [coding]
updated: 2026-12-03
---
# Perf-first desktop

Related: [[safe-persistence]], [[windows-gotchas]], [[code-style]].

## Recommendations
- Input feedback must feel instant: nothing slow on the UI thread. Measure before optimizing (profile, do not guess).
- Do file/network/parse work off the UI thread, deliver small results back in small steps.
- Defer heavy startup work; show the window first.

## How-to / examples
### WPF
- UI objects derive from `DispatcherObject` and may be touched only by the thread that created them. A background thread asks the UI thread to act via `Dispatcher`.
- Throughput rule from Microsoft: keep Dispatcher work items small so they never go stale in the queue.
- Marshal back with `Dispatcher.InvokeAsync` (does not block the caller); queue has 10 priority levels. Use `DispatcherPriority.SystemIdle` for background chores that should yield to input (Microsoft's prime-search sample does this).
```csharp
// off-thread work, UI update stays tiny
var data = await Task.Run(() => LoadAndParse(path));   // worker thread
Results = data;                                        // back on UI context after await
// from a non-UI thread:
Application.Current.Dispatcher.InvokeAsync(() => Status.Text = "done");
// chunked idle work on the UI thread:
Dispatcher.InvokeAsync(NextChunk, DispatcherPriority.SystemIdle);
```
- Windows sharing one UI thread freeze together; a separate dispatcher thread per window keeps others responsive (Explorer model). Only worth it for isolated heavy windows.

### Tauri (v2)
- Commands without `async` run on the main thread. Use `async` commands for heavy work so the UI does not freeze. (`#[tauri::command(async)]` also moves a sync command off the main thread.)
```rust
#[tauri::command]
async fn load(path: String) -> Result<String, String> {     // owned args, Result return
    tokio::fs::read_to_string(path).await.map_err(|e| e.to_string())
}
```
- Async commands cannot take borrowed args (`&str`, `State<'_, T>`) directly: use owned types or return `Result`.
- Errors: return `Result<T, E>`, `E` must be `serde::Serialize`; `Err` rejects the JS promise.
- Stream large or chunked data with `tauri::ipc::Channel`; events are JSON-only, always async, cannot return values. Call `unlisten()` on unmount (await `listen` first).
- Commands use a JSON-RPC-like protocol: all args and returns must be JSON-serializable.

### Electron
- Never block the main process: long CPU work -> worker thread, a BrowserWindow, or a dedicated process (last resort). Avoid sync IPC and `@electron/remote`. Use async `fs`/`child_process`.
- Renderer: `requestIdleCallback()` for small low-priority work, Web Workers for sustained CPU work.
- Startup: check a module's `require()` cost (`node --cpu-prof --heap-prof -e "require('module')"`), defer heavy requires, bundle into one file, bundle fonts/images instead of CDN fetches.
- `Menu.setApplicationMenu(null)` before `app.on("ready")` if using a custom menu or frameless window.
- Do not polyfill what bundled Chromium has (`process.versions.chrome`).

## Gotchas
- A sync Tauri command that reads a big file freezes the window: this is the default for commands without `async`.
- Touching a WPF control from `Task.Run` throws a cross-thread exception.
- Chatty `InvokeAsync` per item (thousands) floods the queue; batch updates.
- Electron sync IPC blocks the renderer until the main process answers.

## Defaults
- Responsiveness comes first (see [[code-style]]); when async adds complexity, still choose async for anything that touches disk or network.

## Related
- [[responsiveness-and-latency]] — the input-to-feedback budgets a free UI thread protects
- [[software-by-type]] — how launchers, tray apps and editors should feel
- [[coding-resources]] — official threading docs for WPF, Tauri and Electron
- [[eng-concurrency-mental-models]] — threads vs async model behind the UI-thread rule
- [[eng-measure-first-performance]] — measure before moving work off the UI thread

## Sources
- https://learn.microsoft.com/en-us/dotnet/desktop/wpf/advanced/threading-model
- https://v2.tauri.app/develop/calling-rust/
- https://v2.tauri.app/concept/inter-process-communication/
- https://www.electronjs.org/docs/latest/tutorial/performance
