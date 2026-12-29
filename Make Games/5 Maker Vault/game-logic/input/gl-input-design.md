---
description: 'Engine-independent design of the input system: actions versus keys, rebinding, buffering, coyote time, controller/touch/mouse parity and input latency, with data shapes, numbers, pitfalls and a checklist. Read before designing controls or when a game feels unresponsive.'
tags: [game-logic, input, design, rebinding, buffering, latency]
updated: 2026-12-03
---
# Input system: design

Recipes per engine: [[gl-input-by-engine]].

## Recommendations
- Instant input feedback is the top priority. Every press must show a visible or audible response on the next frame, even if the real result (a server hit) arrives later.
- Roblox games are mass-produced, so input is one shared kit (action table plus a touch layout). Do not hand-wire keys per game.
- Outside Roblox: full bar, meaning rebinding, controller parity and a saved bindings file.

## What the system is responsible for
Translate hardware events into **game actions** the rest of the code listens to, with timing rules that forgive human error. Sub-parts:
1. **Actions vs keys**: code asks "was Jump pressed", never "was Space pressed". One action maps to many bindings across keyboard, mouse, gamepad, touch.
2. **Rebinding**: player edits bindings; they persist; conflicts are detected; defaults can be restored.
3. **Buffering**: remember a press for a short window so it fires when the game becomes ready (landing, end of an attack animation).
4. **Coyote time**: allow a jump for a short window after leaving a ledge.
5. **Parity**: gamepad, touch and mouse all reach every function, with sensible dead zones and aim assist.
6. **Latency**: the budget from press to pixel.
7. **Context stack**: UI, gameplay and menus own input in priority order; a menu eats the click it handled.

## Data shapes
```
Action   { id, kind: button|axis|vector2, bindings[] }
Binding  { device, control, modifiers[], scale, deadzone }
Profile  { version, overrides: { actionId: [Binding] } }   // only differences from defaults
InputBuffer { actionId -> pressedAt }                      // consumed on use
```
- Save only overrides plus a `version`, so new default actions appear after an update and old saves still load ([[gl-save-and-load-design]]).
- Client owns input entirely. The server only sees validated intents (`fire`, `use`), never key states, and rate limits them ([[networking-and-security]]).

## Feel rules (numbers)
- **Latency**: keep press-to-photon as low as the engine allows; read input at the start of the frame you act on it, not the previous one. Perception limits: [[time-perception-and-sync-thresholds]], [[responsiveness-and-latency]].
- **Coyote time**: a common range is about 0.05 to 0.15 s (roughly 3 to 9 frames at 60 fps). One developer report cited 0.1 s; the Celeste 6-frame figure could not be confirmed, so treat it as folklore. [rule] start at 0.1 s and tune per game.
- **Jump buffer**: similar order, 0.1 to 0.15 s [rule]. If the buffer is too long, the game uses presses the player no longer wanted (a reported complaint about long buffers in Smash Ultimate).
- **Replace booleans with timers**: a `grounded` flag becomes `timeSinceGrounded`, and a pressed flag becomes `timeSincePressed`.
- **Dead zones**: radial, not per-axis; scale the remainder so full range is still reachable. [rule] 0.15 to 0.25 inner, larger if the stick is worn.
- **Aim**: mouse is raw delta; stick needs acceleration curves and optional aim assist; touch needs a generous drag area.
- **Hold vs toggle**: offer toggle for sprint and crouch (accessibility, [[game-onboarding-and-accessibility]]).
- **Haptics and rumble** reinforce hits: [[multisensory-feedback-and-haptics]].

## Gotchas
- Game-processed flag: text boxes and menus must swallow keys, or typing chat moves the character.
- Stuck keys after focus loss or alt-tab: clear held state on focus lost.
- Axis from two sources (keyboard plus stick) summing past 1.0: clamp the vector length.
- Rebinding that lets two actions share a key silently: detect and ask to swap.
- Touch: multi-touch ids, buttons under thumbs, safe areas, and the on-screen jump button sitting under the thumb that is also steering.
- Input read in a fixed or physics step misses presses between steps; latch presses in the frame step and consume them in the physics step.
- Frame-rate-dependent sensitivity: scale stick look by delta time, never mouse delta.

## How it plugs into other systems
- Player: the controller consumes actions and the buffer ([[gl-player-design]]).
- Visual: press feedback and button hints per device ([[gl-visual-design]]); prompts must change glyphs with the active device.
- World: interactables request the "interact" action with priority over attack ([[gl-world-design]]).
- Core: input context stack lives in the app shell ([[gl-system-and-core-design]]); settings persistence in [[gl-save-and-load-design]].

## Checklist
- [ ] All game code reads actions, none read keys
- [ ] Every action reachable on keyboard, gamepad and touch (or deliberately excluded)
- [ ] Coyote and buffer windows are named constants, easy to tune
- [ ] Bindings saved as overrides with a version; reset to default works
- [ ] UI swallows input it handled; focus loss clears held keys
- [ ] Press feedback appears on the next frame
- [ ] Glyphs match the active device

## Related
- [[gl-input-by-engine]] — ContextActionService, InputMap, Input System
- [[gl-player-design]] — the main consumer
- [[unity-input-and-ui]] — Unity input depth
- [[responsiveness-and-latency]] — latency budget for UI and input
- [[genre-fighting-platform-fighter]] — the genre where buffer windows are strictest
- [[game-menus-and-hud]] — controller navigation in menus
- [[genre-platformer]] — coyote time and variable jump in practice

## Sources
- Coyote time and buffering: gamedev.net "your players hate missed jump inputs", GameSpot Celeste feature (no frame count given), Roblox DevForum coyote/buffer thread (all via search, 2026-12-03).
