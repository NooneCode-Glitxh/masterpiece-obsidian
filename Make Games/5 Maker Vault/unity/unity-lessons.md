---
description: 'Unity 6 and porting traps from a Godot-to-Unity port: Esc that paused nowhere, batchmode tests blind to UI Toolkit keys, USS pseudo-classes that do not exist, UI Toolkit layout traps, execution order, test-harness and player-build traps, plus port rules (code beats docs, doubles for Godot floats, no rows Godot lacks). Read before any Unity UI Toolkit work, Unity test or engine port.'
tags: [lessons, unity, porting, ui-toolkit, testing, input]
updated: 2026-12-03
---
# Unity lessons

Traps that reached the first playtest or cost a review round.

## Check every time
- **Have a human play the build as soon as the core loop runs; green milestones are not a playtest.** Symptom: every milestone was marked delivered without anyone playing; the first playtest found the game felt wrong and turned up real bugs (Esc paused nowhere, saving failed on close). Cause: every check was headless, batchmode or render-texture, so real input and feel were never seen. Check: a milestone plan with a "someone plays it" gate after the first playable loop.
- **When one key is both a game action and the UI's Cancel, read the game action in LateUpdate.** Symptom: Esc never paused anywhere; the pause tests had all passed. Cause (proven): pause opened in Update, then UI Toolkit sent the same Esc as Cancel to the newly focused RESUME, which closed it that frame. Measured order: Update, panel scheduled items, Cancel dispatch, LateUpdate. Fix: `TickPauseKey` in LateUpdate, GameBootstrap at `[DefaultExecutionOrder(-50)]`, every `Ui.CancelFrame` check moved to LateUpdate.
- **Batchmode tests never see UI Toolkit keyboard Submit or Cancel; any UI key test must force the event system on.** Cause: `DefaultEventSystem` drops input while the app is unfocused, which is why such tests pass without exercising the keys. Fix: set the internal `DefaultEventSystem.IsEditorRemoteConnected = () => true` in the test and restore it in TearDown; for virtual keyboards also `backgroundBehavior = IgnoreFocus` and `AllDeviceInputAlwaysGoesToGameView`. Check: a test with the fix reverted must fail.
- **USS has no `:first-child` or `:last-child`; lint for unsupported pseudo-classes.** Recurs easily: the player logs "Unknown pseudo class" and verify fails. Fix: classes on the specific elements. Check: a grep of `.uss` files for `:first-child|:last-child|:nth-` in verify.
- **Strip the default theme's `.unity-button` styles from custom rows; one lit row per board, every clickable at least 44 px.** Symptom: buttons feel unintuitive to click, not because of the look but because of the clickability. Cause: Unity's default `.unity-button:hover` slab outranked the custom CSS. Fix: one `Ui.Pointable` primitive with a pressed look on mouse-down. Check: a UI test over every screen at both sizes, asserting exactly one highlight.
- **Never read a property that does work every frame.** a getter that ran a seeded spin on every read failed the zero-allocation per-frame test; moving a prompt with style.left/top forced layout and allocated. Fix: cache on refresh; move with `style.translate`. Check: the zero-GC per-frame test.
- **Big negative `DefaultExecutionOrder` on scripts that touch UIDocument breaks Awake.** At -1000 a bootstrap script ran before UIDocument's OnEnable, so `rootVisualElement` was null. Fix: -50 (after UIDocument at -100).
- **UI Toolkit coordinates are y-down; Input and the camera are y-up.** A card pick that never flipped y missed its target. Fix: one shared click-to-world path for table clicks.
- **UI Toolkit layout traps, each proven:** a percent translate does not refresh when height changes; a fold and a reset in one layout pass send no GeometryChanged; Label letter-spacing is not px (`4px` gave about 1 px) and letter-spaced text is under-measured; a row disabled or detached under the pointer gets no PointerLeave; pointer state is global across tests; UI Toolkit layout runs in PreLateUpdate, before script LateUpdate.
- **Test-harness traps:** PlayMode tests can pass against the previous test's scenes (wait for a new GameBootstrap); WaitForEndOfFrame hangs batchmode; any `Camera.Render()` in a test poisons later tests with a URP shadowResolution warning (cause never found); verify fails skipped tests, so opt-in tests cannot `Assert.Ignore`.
- **Player-build traps:** a Development player opens a listener that raises the Windows firewall prompt (use a normal build with a scripting define for dev tools); a warm Library skips csc and hides warnings; `AudioMixer.SetFloat` in Awake is ignored in the player (use Start); a batchmode player never renders; a paused AudioListener fills the source pool, so mute is volume 0 only.

## Porting rules (Godot to Unity)
- **Code beats docs: check every number in the old docs against the old code before porting.** In one port the docs gave a payout rate the code did not use; the docs also listed pools, a draw rule and perks the code did not have. Fix: port the code, pin it with a test that asserts the exact return.
- **Godot floats are 64-bit; port float math as double.** A float32 port flipped a threshold in the odds paths. Check: parity tests on threshold values.
- **Port every guard on async play, not just the happy path.** A card game's Update kept playing after a mid-round table close until the original's `releasing` guard was ported.
- **Do not add menu rows, toasts or flows the original lacks, and do not accept a deviation without explicit approval.** A CONTINUE button resumed directly while the original opens a picker; a SAVED RUNS row duplicated CONTINUE; a port-only CLOSED prompt appeared. All were removed. Check: compare each menu row to the source scene in review.
- **Faithful is not the same as good: playtest ported movement before building on it.** The one-tile-per-press step was ported exactly and walking still felt bad (see [[gl-player-lessons]]).
- **When art is redone from scratch, list every runtime behaviour of the old visuals and port it.** A spawn light pool was baked into backgrounds while the original's player carried the light; it should move with the player.

## Recommendations
- Port art. Default for a port: logic ported, art made fresh for the new engine rather than converted.
- Set a frame budget early and test it: for example 60 fps, 16.6 ms p95, 0 GC allocations per frame.
- Mute audio on every automated launch so unattended runs make no sound.

## Related
- [[unity-input-and-ui]] — Input System and UI Toolkit basics
- [[unity-architecture-patterns]] — bootstrap and execution order
- [[unity-performance]] — the zero-GC per-frame budget
- [[unity-build-and-ship]] — player builds
- [[godot-to-unity-map]] — the API map used for the port
- [[godot-lessons]] — the Godot side of the same game
- [[gl-input-lessons]] — Esc and Cancel rules for any engine

