---
description: 'Lessons from real builds about input: lost or late presses, skip presses that leak, Esc and Enter rules, duplicate control names, Tab order, stuck keys, AltGr and global shortcuts, pop-out key ownership, screen-distortion picking. Read before wiring keys, mouse, menus or a scripted test driver.'
tags: [lessons, game-logic, input, controls, testing]
updated: 2026-12-03
---
# Input lessons

Input bugs that reached players or broke test scripts.

## Check every time
- **A press is acted on in the frame it arrives, in order, and never dropped.** Symptom: a map screen did not open immediately on click. Cause: presses were read once per state change and some fell between frames. Fix: presses queued in arrival order and never lost; navigation screens are there on the press frame. Check: a step that presses Map and asserts it is visible on the next frame; a test that feeds 3 presses in one frame and expects 3 actions in order.
- **The press that skips, opens or starts something does nothing else.** Symptom: the key that skipped a startup screen also clicked whatever was under it; the click that opened a remote view was also sent into it. Fix: a skipping press reaches no one; the starting press is swallowed. Check: steps that skip with a click over a control and assert the control did not fire.
- **Esc takes exactly one step back.** First Esc leaves a text field, second closes the dialog, third leaves the room. Two Esc in one script step left the room by accident; a click behind a dialog hits the veil and cancels. Default: one Esc = one step, written in the shared kit so every screen behaves the same. Check: steps press Esc one at a time and assert where they are after each.
- **Enter never approves or deletes.** An Enter arm that approved a change was removed. A long text field takes Enter as a newline, so it needs a Send key. Check: a test per screen that Enter on any focused state does not reach an approve or delete action.
- **Every control on a screen has a unique name, and none uses a reserved word.** Duplicate names made the script click the first match; a pane key named "Close" was the window's close, so the run died with no panic and no report. Check: a debug assert when a screen is built: no two controls with one name, no control named Close, Minimize or Full screen except the window keys.
- **Moving or removing a control changes Tab order; re-run the keyboard script after any layout change.** A keyboard script broke every time a control moved. Default: a control that does something is moved, never deleted; Tab order follows the layout. Check: keyboard steps in verify for every screen.
- **Global shortcuts are reserved app-wide.** `/` and Ctrl+F open a global search everywhere, so a screen cannot use them for its own; a screen search is a field you click. Check: a table of global keys and a test that no screen binds one.
- **A held key is released when focus, target or state changes.** A remote-desktop view kept a key down on the remote machine after the target changed. Fix: release the old name on change. Check: a test that switches target with a key down and asserts a key-up went to the old target.
- **Arrow keys browse; they never end a running thing.** Up/Down on a list ended a running session; now arrows only move the selection, and click or Enter switches.
- **AltGr is not Ctrl+Alt on winit.** winit drops AltGr's Ctrl, so a `ctrl && alt` shortcut never matches on keyboards with AltGr. Check: do not bind shortcuts to Ctrl+Alt; test with a non-US layout.
- **Text sent into a live terminal goes as one bracketed paste, never typed key by key.** A typed guard stopped Enter but not menu digits, so a prompt could be answered by accident.
- **Script presses stay inside the control, clear of the focus lift.** A focused control lifts a couple of pixels; presses aimed at the edge missed. Fix: presses inset under the lift, within a pixel of the edge.
- **Only one thing owns the keyboard at a time; a closing pop-out is freed only after the pause menu has polled that frame.** Symptom: Esc at a pop-out also opened pause, and the probe failure was intermittent. Cause: the pop-out was `queue_free`d on Esc, the delete flushed on the next physics step, and pause then saw the same Esc with no owner. Fix: the open pop-out reads Esc, Enter, arrows and Tab first, and frees itself only after the poll. Check: a matrix probe with real keys and clicks over many physics ticks (double Esc on consecutive frames, reopen during the close frame). Probes must send a real Esc event: a real Esc is both `ui_cancel` and `pause`, and `Input.action_press()` sends no event at all.
- **When one key is both a game action and the UI's Cancel, decide the game action after the UI has had it.** Unity: Esc never paused because UI Toolkit's Cancel closed the new pause menu in the same frame; fixed by reading pause in LateUpdate (details in [[unity-lessons]]).
- **Held-key repeats and stray focus never act.** Key repeat skipped an intro (`event.echo` not checked); a clicked drop-down kept focus and took Space as accept, so Space after a click sold the next item. Fix: echo keys ignored; drop-downs set `gui_keys = false`. Check: the matrix probe clicks each verb then presses keys.
- **A screen-distortion shader bends picking the same way.** Symptom: with a fisheye effect on, you have to click where things were before the distortion. Cause: the shader moved pixels, not colliders; at full effect the ray aimed far off target. Fix: the overlay owns 3D picking and raycasts from the bent UV. Check (suggested): a click probe at maximum effect that hits the centre of every key.
- **Movement keys are bound by physical key in exports** so WASD, E and Space work on any layout.

## Recommendations
- Startup skip: any key or mouse button skips, with no on-screen words saying so.
- Navigation screens (map, directory, controls) open at once with the press and never wait for a load.
- Decide mouse-and-keyboard only versus controller early; a desktop tool may have no controller plan, a released game should.
- Esc closes the open thing first: it closes the top pop-out, and pause opens only when nothing is open.
- If side buttons are on screen, consider letting a click lean the view to that side (see [[gl-player-lessons]]).

## Related
- [[gl-input-design]] — input mapping and buffering design
- [[gl-input-by-engine]] — engine input APIs
- [[gl-player-lessons]] — mouse mode and walking rules built on these
- [[ui-ux-lessons]] — Tab order, toasts and layout checks on screens
- [[responsiveness-and-latency]] — why a press must answer at once
- [[unity-lessons]] — UI Toolkit Cancel and batchmode input traps
- [[godot-lessons]] — Godot input events in probes
