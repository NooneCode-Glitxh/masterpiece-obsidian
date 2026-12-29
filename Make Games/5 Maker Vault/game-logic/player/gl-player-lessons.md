---
description: 'Lessons from playtests about the first-person and top-down player: walking, jumping, stepping up, sitting, body size, leaving a screen, mouse mode, sensitivity and FOV. Read before building or changing any walking controller, camera or "walk up and use" interaction.'
tags: [lessons, game-logic, player, controller, camera, playtest]
updated: 2026-12-03
---
# Player lessons

Rules that came out of walking around real builds. Each one cost a playtest round.

## Check every time
- **A walking body ships with every basic verb on day one: walk, jump, step up onto low things, sit, pass through soft things.** Symptom: on a first walk the player cannot get on a raised platform and cannot jump. Cause: the body only slid on a flat plane; solids had no height data, so every raised floor was a wall. Fix: solids carry a measured height and top (a tool writes a solids data file), feet have a height and a vertical speed, step-up for low tops, jump, sit on benches, bushes are walk-through. Check: one headless steps file per verb that stands on the platform, jumps, sits and walks through a bush, plus a test that every walkable top under step height is reachable.
- **The body is small enough for every gap the level has.** Symptom: the hitbox feels massive and it is hard to fit anywhere. Cause: a body radius sized for open floors, not for corners and doorways. Fix: a smaller radius and the camera near plane kept clear of walls in corners (a big near plane shows through walls). Check: a script walks through the narrowest door and gap of every room; a test asserts near plane < body radius.
- **Leaving a screen puts the player back at the exact spot and facing they had.** Symptom: you back out, it backs you out of the room and then pulls you back in. Cause: the screen's Back reused the door flight, so it flew to the doorway first. Fix: one stored return pose, one move back to it. It recurred when a later merge changed one screen to return to a different spot. Check: steps that open each room's screen, press Back, and compare the camera pose to the pose before opening (position and yaw within a small epsilon).
- **On foot with nothing open, the mouse looks around. No stray cursor mode, and no mouse grab without window focus.** Symptom: the player lands in a random mouse mode. Cause: closing a screen left the cursor free. Fix: on foot with nothing open the mouse always looks. A later review found the opposite bug: the mouse was grabbed on restore while the window had no focus. Check: after every close, assert grabbed == (on foot && nothing open && window focused).
- **Every room has one thing to walk up to and use with E.** Each room needs something to walk up to and start doing stuff at. E goes to the thing in front of the player, before the chair beside it. Check: a test per room that a usable thing exists and is reachable from the door; steps that walk up and press E.
- **Feel settings exist before the first playtest: mouse sensitivity and field of view, live and saved.** Missing sensitivity is a problem on the first walk and missing FOV on the second. Fix: sensitivity in Controls, FOV 60-110 in steps of 5, a default around 70, live on the walking camera, saved, old saves load with the default. Check: steps that change, restart, and confirm the value is still set.
- **Scripted test walkers stand only where a person can.** Steps that teleported to heights nobody could reach passed while real walking failed. Fix: steps stand at reachable heights, presses on low desks look down first. Check: the steps runner refuses a `stand` the walking body could not reach.
- **Top-down walking is continuous and responsive before anything is built on it; only the visible base of a prop blocks.** Symptom: top-down walking feels bad, and you have to go around a chair and cannot get anywhere near it. Cause: one-tile-per-press stepping ported as-is from the original, and whole-cell solids for props. Fix: continuous walking with a small foot box and per-axis slide; only prop and decor bases are solid; the slide is frame-rate independent. If a grid is a deliberate choice, keep steps short (0.10 s or faster). Check: walk-feel tests, and a test that the player can stand within a few px of every prop's drawn base.
- **The player's own first-person hands hold things the way a person does.** Symptom: the hand bends backwards when peeking at cards. Fix: hold with the palm facing you, using the thumb and the pointer and middle fingers; a hand-driven card peek, a wrist limit, an eased peek arc. Check: a wrist-angle limit asserted per pose.
- **A shelved or reverted branch takes feature asks with it; list them before reverting.** A requested feature (clicking side buttons zooms to that side, pushing the mouse toward a screen leans your head that way) was built on a branch that was then shelved, so the live room had no lean. Check: before any revert, diff the asks list against what the revert removes and say so.

## Recommendations
- Explore modes: first-person walking plus a click-to-fly overview; no free-fly camera unless there is a reason.
- Movement: jump, step-up, sit on seats, walk-through foliage, small body.
- Leaving a screen: one move back to the very spot, smooth.
- Control hints live in their own Controls sheet, not on the HUD all the time.
- Settings: for any first-person build, sensitivity and FOV in Controls, saved, no restart needed.
- Going home from a room holds the mouse once it has arrived, not during the flight.
- Top-down movement: continuous movement with slide along walls.
- Talking to an NPC never stops the player from walking (see [[gl-npc-lessons]]).
- The player's light moves with the player.
- A run starts at the home base, not mid-level.

## Related
- [[gl-player-design]] — controller, camera and respawn design this note adds real failures to
- [[gl-player-by-engine]] — engine recipes for the same controller
- [[gl-input-lessons]] — presses, keys and cursor rules that sit under the player
- [[gl-world-lessons]] — clipping, doors and props the body walks into
- [[game-feel]] — feel vocabulary for movement and camera
- [[feel-vocabulary]] — plain words for feel
- [[unity-lessons]] — the port where the walk was rebuilt
- [[gl-npc-lessons]] — talk reach and walking during dialogue
