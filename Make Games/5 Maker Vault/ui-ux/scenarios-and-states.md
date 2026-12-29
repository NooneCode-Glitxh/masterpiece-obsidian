---
description: 'How moments should feel in any app: first run, empty, loading, success, errors, destructive actions, autosave/restore, offline, long tasks, notifications, no-results, permissions, updates. Lookup by situation with thresholds.'
tags: [ui-ux]
updated: 2026-12-03
---
# Scenarios and states

Lookup by moment. Timing numbers are in [[responsiveness-and-latency]]; per-app tone in [[software-by-type]]; game-specific onboarding in [[game-onboarding-and-accessibility]].

## Recommendations
- Default: the app works the second it opens. No account wall, no tour, no modal before the first useful action.
- Default: errors say what happened and what to do, in plain words, inline where it happened. No codes on the surface (put them behind a "Copy details" link).
- Default: undo over confirm for anything reversible. Confirm only for the irreversible, and name the thing being destroyed.
- Default: state persists (window, view, drafts, unsaved work) and restores exactly after a crash or relaunch.
- Default: never block the UI on a background task; show it in a corner/status area, let the user keep working.
- Every state in this note is designed, not left to the framework default: empty, loading, error, disabled, offline.

## Quick lookup
| Moment | Pattern | Avoid |
|---|---|---|
| First run | Land in the working screen with sample/starter state; 1-3 contextual hints | Multi-step tour, forced signup, wall of settings |
| Empty list/screen | What goes here + one primary action (+ drop zone/import) | Blank panel, "No data" |
| Load <1 s | Nothing | Spinner flash |
| Load 1-10 s | Skeleton (page/list) or spinner (single module) + short text | Static "Loading..." |
| Load >10 s | Percent-done + estimate + cancel | Indeterminate spinner forever |
| Success | Quiet inline confirmation at the point of action | Modal "Success!" |
| Field error | Inline under the field, on blur/submit | Toast only |
| Action failed | Inline banner at the action + retry | Silent failure |
| App-level failure | Persistent banner with retry; modal only if work is blocked | Modal for recoverable issues |
| Destructive, reversible | Do it + Undo toast (5-10 s) | Confirm dialog |
| Destructive, irreversible | Confirm naming the item, verb-labeled button | "Are you sure? OK/Cancel" |
| Offline | Keep working locally, small status chip, queue + sync | Blocking "no connection" screen |
| No search results | Echo the query, suggest fix, keep filters visible and clearable | Empty list with no explanation |
| Permission | Ask at point of need with a one-line reason; handle denial | Ask all up front on launch |
| Update | Download in background, apply on next launch, small "Restart to update" | Interrupting modal mid-task |

## First run / onboarding
- Show the product working in the first screen; teach by doing. Learn-by-use hints dismissed once and never shown again (persist the flag).
- Ask only what the app cannot function without (a folder to scan, a game path, a MIDI/audio device). Auto-detect first (common install paths, registry, default audio device), ask second, with a Browse fallback.
- Setup wizards only for installers and one-time machine setup; 3-5 steps max with a visible step count and Back (see [[software-by-type]] installers).
- Examples: Linear (new workspace arrives with sample issues so the UI is not empty), Raycast (works immediately after hotkey; extras discovered inside), Obsidian (opens a vault picker once, then your notes).
- Games: skip tutorials that block play; see [[game-onboarding-and-accessibility]].
- Gotcha: a "Skip" that is hard to find, or a tour that re-appears after update, reads as nagging.

## Empty states
Three kinds, three treatments:
| Kind | Content | Example |
|---|---|---|
| First-use empty (nothing created yet) | Short line on what lives here + primary button + optional import/drag target | "Drop a mod folder or click Add" |
| Cleared/user-emptied (inbox zero, queue done) | Brief positive confirmation, no CTA pressure | "All caught up" |
| No results / filtered empty | Say why, show the active filter, offer "Clear filters" | see search below |
- Keep the layout skeleton (header, columns, toolbar) so the screen does not change shape when data arrives.
- An illustration is optional and must fit the product's own identity (see design-identity); text + action is the minimum.
- Error-empty (failed to load) is a different state from empty: show the error and retry, never "nothing here".

## Loading
- Thresholds (NN/g): <1 s nothing; 1-10 s skeleton for whole-page/list loads, spinner for one module; >10 s progress bar with estimate. Percent-done is allowed under 10 s when processing N known items.
- Skeleton: match the real layout (same row heights, column widths) so content does not jump when it arrives. Use a slow, subtle shimmer or a plain pulse (pulsing/shimmer can distract or cause accessibility problems; respect reduced motion). Do not use header/footer-only "frame" skeletons for long waits.
- Show stale data with a subtle "updating" mark instead of replacing it with a skeleton on refresh.
- Progress text says what is happening ("Scanning mods... 120 of 340"), not "Please wait".
- Load in priority order: shell and chrome, then visible viewport content, then off-screen.
- Delay showing any indicator ~300-1000 ms and keep it up >= 500 ms once shown to avoid flicker (rule of thumb).
- Skeleton over spinner for content (TikTok lesson, 2026-12-03): a spinner only says "wait"; a skeleton shows what is coming, so waiting feels shorter. Three details: shapes match the real content (circle for the avatar, short bar for the name, long lines for text); the shimmer moves left to right, the way people read (reversed feels broken); no layout jump when data lands, every block fills its exact slot.
- Optimistic UI for small actions: show the like, follow or check instantly and quietly roll it back with a message if the server fails.

## Success
- Match weight to stakes. Low stakes (saved, copied, toggled): the control itself changes (check mark, "Saved" in place for ~2 s) or nothing at all.
- High stakes (published, purchased, exported): persistent confirmation with a next step (Open folder, View).
- Never a modal for success. Never require a click to dismiss it.
- Add a tiny, fast signature moment where it fits the product (a button morphing to a check in ~200 ms).

## Errors
| Type | Where | Behavior |
|---|---|---|
| Validation | Inline under the field | Validate on blur, not each keystroke; clear as soon as fixed; keep user input; focus first invalid field on submit |
| Action failed (save, install, network) | Inline at the action, or a banner in the affected panel | Plain cause + one next step (Retry / Open settings); keep Retry enabled |
| Transient/background (sync, update check) | Quiet status chip or toast, auto-dismiss only if non-critical | Log silently; surface only if it persists |
| Blocking/fatal (cannot start, data at risk) | Modal or full-panel | Say what is safe ("Your project was saved"), offer Restart/Open log/Copy details |
- Message formula: what happened + why if known + what to do. "Couldn't download Fabric 1.21.1. Check your connection and try again." Not "Error 0x80072EE7".
- Toasts vanish; do not put errors the user must act on in one. Errors that need action persist until resolved or dismissed.
- Never blame the user. Never show a stack trace as the primary message; put it behind "Details".
- Crash recovery: on next launch say what was restored, no scary dialog (see autosave).
- Disabled controls explain why on hover/focus tooltip ("Select a profile first").

## Destructive actions
| Reversibility | Pattern |
|---|---|
| Reversible (delete to bin, archive, remove from list, edit) | Do it immediately + Undo (toast 5-10 s, or Ctrl+Z). Gmail "Undo" after delete/send is the model |
| Reversible but bulk (delete 200 items) | Do it + Undo, and state the count in the toast |
| Irreversible, small (remove a saved preset) | Inline two-step: button turns into "Click again to delete" for ~3 s |
| Irreversible, large (wipe instance, delete world, overwrite save, publish) | Modal naming the exact object and consequence, destructive button labeled with the verb ("Delete world"), Cancel default-focused; optionally type-the-name for the worst cases (GitHub repo delete) |
- Never "Yes/No" or "OK/Cancel" labels on a confirm; label by verb.
- Make backups before any write to the user's data (saves, DAW projects, worlds, configs) and say where the backup is.
- Offer Undo history for editors (multi-level) and keep it through autosave.
- Do not confirm what Undo can cover; confirmation fatigue trains users to click through.

## Saving, autosave, restore
- Default: autosave continuously (debounced 1-2 s after the last change, plus on blur/close), no Save button for app state; explicit Save only for document-model editors where files matter, and then still autosave a recovery copy.
- Show a quiet saved indicator ("Saved" / "Saving...") in a fixed place; never a modal. Show failure to save loudly and persistently.
- Write atomically: write temp file then rename, keep last-good copy; a crash mid-write must never corrupt the original.
- Restore on launch: window position/size/monitor (validate it is still on screen after a monitor change), last view, scroll, selection, open tabs, unsent drafts. Offer "Restore previous session?" only if the last exit was unclean.
- Settings apply live and persist immediately; no Apply button unless a change can break the session (then Apply + auto-revert in 15 s like Windows display settings).
- Version/migrate persisted state; an old file loads, an unknown field is ignored, a corrupt file is moved aside (not deleted) and the app starts clean with a message.

## Offline / disconnected
- Design local-first: everything that can work offline does; only network features degrade.
- Status: small persistent chip in the status area ("Offline - changes will sync"). Not a modal, not a toast loop.
- Queue writes, retry with backoff, flush on reconnect, tell the user once when sync completes if it was long.
- Disable only network-dependent controls, with reason text. Keep cached data readable.
- Distinguish: no internet vs server down vs auth expired; each has a different action.
- Examples: Spotify downloads (explicit offline mode), Obsidian (local files; sync is optional), Discord (reconnect banner at top, keeps showing history).

## Long operations and background tasks
- Under 10 s and blocking: inline progress on the triggering control. Longer: move to a task area (status bar, Downloads-style popover, taskbar progress) so the user can keep working.
- Always: what is happening, progress (percent or n of N), cancel (and cancel must work fast), and on finish a result with a next action.
- Windows taskbar progress: use the taskbar button progress overlay (`ITaskbarList3`; WPF `TaskbarItemInfo.ProgressState/ProgressValue`) so progress is visible when minimized.
- Pause/resume for downloads and installs (Steam downloads, browser downloads).
- Make them survive window close where sensible (tray); warn only if closing would lose work.
- Multiple tasks: a list with per-item progress; collapse to one aggregate when idle.
- Estimates: allow slack, and never show a time that jumps wildly; show speed or items/s instead if unstable (NN/g: lower the percent-done cutoff when estimates vary).

## Notifications
- Tiers: in-app inline (default) > toast in the app corner > Windows toast/Action Center. Use OS notifications only when the app is not focused and the event matters (download done, mention, build finished).
- Never notify for the user's own just-completed action while they watch the app.
- Group and rate-limit; a burst becomes one summary. Provide per-category mute.
- Toast: 4-6 s auto-dismiss for info, longer or persistent when it has an action; hover pauses the timer; max ~3 stacked; position consistent (bottom-right of the app for Windows tools).
- Windows toast content rule of thumb: title + one line + one action; clicking opens the exact relevant screen.
- Badge counts on tray/taskbar icons only for things that need the user.
- Respect Focus Assist / Do Not Disturb and fullscreen games: suppress or queue (a launcher must not pop over a running game).

## Search with no results
- Echo the query ("No results for 'fabrc'"). Suggest a correction or nearest match when cheap (fuzzy match, did-you-mean).
- Show the active filters as removable chips and a "Clear filters" action; most empty results are caused by a forgotten filter.
- Offer the next step: create it, search elsewhere/all, import.
- Keep the search field focused and the query editable; do not clear it.
- In a command palette, show nearest commands or "Search the web/files for 'x'" instead of blank (Raycast, Windows Search).
- Instant search: keep the previous results visible until new ones arrive; do not flash an empty state between keystrokes.

## Permission prompts
- Ask in context, at the moment the capability is needed, with a one-line reason ("Microphone access lets the tuner hear your input"). Pre-explain in your own UI before the OS prompt, because an OS denial is hard to recover from.
- Do not request at launch. Do not request what you do not use.
- On denial: the feature degrades gracefully, and a persistent inline note links to the right Windows settings page (`ms-settings:` URI).
- Elevation (UAC): avoid it; if needed, only for the specific action, label the control with the shield, and explain why. Never run the whole app elevated.
- Make privacy-relevant behavior visible (a mic-in-use indicator when recording).

## Updates
- Check in the background; download silently; apply on next launch or an explicit "Restart to update" in a non-modal spot. Never interrupt active work (mid-edit, mid-game, mid-recording).
- Show version + short plain-language changelog on first launch after update, dismissible, not blocking.
- Updater must be resilient: verify signature/hash, keep the old version for rollback, resume partial downloads, fail without breaking the installed app.
- Provide a manual "Check for updates" and an off switch for auto-check (users with metered connections).
- Forced updates (protocol/security) only when the old version truly cannot work; say why.
- Examples: Chrome/VS Code (background, restart indicator), Steam (updates on launch and shows a download queue), Squirrel/Velopack-style installers (apply on restart, delta updates).

## Real-life interruptions test list (TikTok lesson, 2026-12-03)
People use apps in messy moments. Test these before calling a phone or desktop app done (network cases: [[eng-failure-and-resilience]]):
- A call comes in right as they hit pay.
- A text banner pops up over the pay button.
- Face ID / fingerprint fails and there is no passcode fallback.
- They swipe back by accident in the middle of sign-up (keep what they typed).
- They leave the app to copy a 2FA code and come back.
- They switch apps during an upload.
- The OS kills the app in the background.
- Screen Time (or a parental limit) locks the app.
- Headphones die and the video keeps playing out loud (pause on audio-route change).
- An alarm goes off while they are recording.
- Low power mode turns on.
- The phone dies at 1% in the middle of a save (no half-written data).
- They come back three days later to the same screen (stale data, expired login).
Desktop versions of the same: sleep/hibernate mid-task, the window minimized during a long job, Windows update restart, the laptop lid closing.

## Weird input and device settings test list (TikTok lesson, 2026-12-03)
Third list beside the interruptions above and the bad Wi-Fi list in [[eng-failure-and-resilience]]:
- Back button during checkout (no double charge, cart kept).
- Sign-up tapped twice (one account, not two).
- Email left blank; password that is just a space; emoji in the username.
- Sign in with Apple using "Hide My Email" (a relay address, not their real one).
- Quitting halfway through onboarding, then coming back.
- Denying every permission (the app still works, says what it can't do).
- Pasting a 5,000-word bio (length limits, layout holds).
- Rotating the phone; system text size set huge.
- Phone language set to Arabic (right-to-left layout).
- Dark mode on; time zone changed (dates and reminders still right).
- A foldable phone (screen size changes while open).
- Logged in on two phones at once.
- Deleting the account and signing up again with the same email.
- A banned account signing up again.

## Five "feels vibe coded" tells (TikTok lesson, 2026-12-03)
Run before calling any app done:
- [ ] **Buttons wait on the server** before anything changes → optimistic UI (see Loading).
- [ ] **Blank screen or lone spinner** while loading → skeletons shaped like the real content (see Loading).
- [ ] **Screens open empty, then fill in** → show the cached last state at once, refresh in the background, swap in the new data quietly (stale-while-revalidate); preload the next likely screen.
- [ ] **Taps do nothing visible** → instant press feedback on every tappable thing (press state or small scale/color change within one frame, see [[motion-and-timing]]).
- [ ] **No offline support** → queue actions while offline and send them when the connection returns (see Offline).

## Gotchas
- Loading, empty, and error look similar when unstyled; make them visibly different and test each.
- Confirmation dialogs that default to the destructive button, or whose focused default is "Yes".
- Toasts that cover the thing they describe, steal focus, or cannot be reached by keyboard.
- Timers that auto-dismiss errors users have not read; screen readers need live regions (`role=status`/`aria-live=polite`, UIA notification events in WPF/WinUI).
- Restoring a window to a monitor that no longer exists (starts off-screen). Clamp to the visible work area on load.
- Autosave overwriting a good file with a bad state; keep a rolling backup.
- First-run assumptions: test with an empty profile, no network, a non-default DPI and a non-admin account.

## Related
- [[safe-persistence]] — the write pattern behind autosave and restore
- [[data-and-saving]] — save failure handling on Roblox
- [[motion-and-timing]] — loading and success animation timings
- [[lt-component-spacing-specs]] — sizes for empty-state, toast and dialog components
- [[polish-and-quality-bar]] — how much polish each state deserves
- [[eng-failure-and-resilience]] — what the code does when things fail
- [[ui-ux-lessons]] — real screen bugs from empty and changing states

## Sources
- https://www.nngroup.com/articles/progress-indicators/
- https://www.nngroup.com/articles/skeleton-screens/
- https://www.nngroup.com/articles/response-times-3-important-limits/
- General practice items marked above were not tied to a fetched source and are rules of thumb.
- TikTok by ryannaghib, "Your vibe coded app vs real life", auto-captions read 2026-12-03.
- TikTok by ryannaghib, "Vibe code safely", auto-captions read 2026-12-03.
- TikTok by designmotionhq, "Stop using spinners. Show the shape instead", auto-captions read 2026-12-03.
- TikTok by lincolndev, "5 Tells Your App Was Vibe Coded", auto-captions read 2026-12-03. Its "half of installed apps are deleted within 30 days" claim was not checked.
