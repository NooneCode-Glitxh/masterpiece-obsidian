---
description: 'Numbers and rules for 3D space: player and room metrics per engine, hallway and door widths, stairs, cover heights, verticality, ceiling height and mood, first versus third person scale, and Roblox stud sizes (avatar 5 to 6.5 studs, jump 7.2, greybox 10-stud doors). Read before sizing any room, door, jump or cover.'
tags: [level-design, scale, metrics, roblox, 3d]
updated: 2026-12-03
---
# 3D spaces and scale

## Recommendations
- Size from the character, not from real-world feet. Pick one unit (metre in Godot and Unity, stud in Roblox), snap to a grid, and never mix.
- Make rooms more spacious than real architecture; the camera needs room [community, Unreal forum].
- Verify jump gaps against jump physics ([[roblox-lessons]]), never by eye.

## How-to / examples

**Player and architecture metrics** (Level Design Book, 2026 page) [src]
| Engine | Player w x h | Eye | Hall min | Door w x h | Step h x d |
|---|---|---|---|---|---|
| Unity | 1.0 x 1.8 m | 1.5-1.7 m | 2.0 m | 1.25 x 2.5 m | 0.1 x 0.15 m |
| Unreal | 60 x 176 cm | 152 cm | 150 cm | 110 x 220 cm | 15 x 25 cm |
| Source | 32 x 72 in | 64 in | 64 in | 56 x 112 in | 8 x 12 in |
Godot has no table there; use the Unity column (1 unit = 1 m) as the start.
- Collision boxes are bigger than the visible model so movement is stable [src].
- Hall at least double player width, and it still feels tight [src]. Door narrower than the hall.
- Stairs: landing every 12-16 steps; slope 30 to 35 degrees; long tall stairs feel industrial or monumental [src].

**Roblox studs** (docs and tutorials)
- Avatar height: classic style about 5 studs; humanoid style about 6 to 6.5 studs [src, Avatar Settings]. Body-scale mannequins quoted at about 4.75 (Classic), 5.25-6.25 (Slender), 5.75-6.5 (Normal) studs [src].
- Defaults: WalkSpeed 16, JumpPower 50 (UseJumpPower), JumpHeight 7.2 [src for the first two; 7.2 from a mirror of the API reference, secondary]. Measured reach in test obbies: 8.15 studs flat, 6.56 at +4, ceiling +6.37 ([[roblox-lessons]], own measurement).
- Roblox greybox tutorial: snap 5 studs and 90 degrees; doorways and halls at least 10 studs wide so two players pass; walls at least 10 studs tall so a default jump (5 studs, their figure) cannot clear them and the camera does not clip [src].
- Cover: anything from 3 studs high counts as cover [community, Mad Studio guide].
- If you allow varied avatar sizes, test door, ceiling and gap with the tallest and shortest. Consistent Gameplay or Single Collider settings level the field [src, Avatar Settings]. The stud-to-metre ratio is disputed in the community (one post says 20 studs per metre, another 0.28 m per stud), so size by the avatar only.
- Map footprints for about 16 players: lobby 80x80 to 120x120, free-for-all 180x180 to 240x240, rule of thumb 200x200 per 16 [community, Mad Studio guide]. Buildings 2 to 3 levels high; first person cannot zoom out to judge height [community].

**Cover metrics** (Uncharted 4, book page) [src]: high cover 1.75 m or more, low 1.0 to 1.25 m, knee height 0.5 m or less is not cover. Corners of 90 degrees or sharper protect; rounded corners expose. Fewer, less dense cover beats a maze of tall objects.

**Verticality.** Height gives advantage that depends on the angle of attack [src]. Team Fortress 2 units: most drops 256, rare 512 [src]. For Roblox keep drops under what your fall rule allows and make the first jump up a step the player can read.

**Ceiling height and mood**
- Low ceiling plus narrow hall reads as trapped; Still Wakes the Deep did this on purpose in its engineering decks [secondary, PlayStation Blog quote from the team].
- A forum starting point for a horror house is 3.5 to 4 m ceilings, adjusted to setting [community, one post].
- Tight walls give hurry and claustrophobia (P.T. analysis) [secondary].
- Tall ceilings read as grand, public, safe. Use them for hubs and casino floors ([[ld-hubs-and-social-spaces]]).

**First versus third person**
- First person: players cannot see their own width, so give extra clearance and avoid fiddly gaps. Low cameras exaggerate height.
- Third person: the camera needs room behind the player; ceilings low relative to avatar plus camera distance clip the camera [est, my reasoning]. The Roblox 10-stud wall rule exists for this.
- Interaction prompts about 2 to 4 m in third person ([[gl-world-design]]).

## Gotchas
- Scale is the most common blockout mistake [src]. Put a scale figure in every screenshot.
- Players walking the editor camera do not feel scale; walk with the real controller.
- Height difference changes reach (6.56 at +4 versus 8.15 flat in that measurement): a gap that works flat can fail uphill.
- Mixed unit scale from imported assets. Roblox imports and generated meshes arrive at odd sizes; resize against the avatar.
- Doors sized for one avatar break when a size-changing item or gamepass is added.

## Related
- [[ld-fundamentals]] — why metrics come first
- [[ld-process-and-tools]] — snapping and grids
- [[rbx-character-and-camera]] — camera and speed
- [[game-feel]] — jump and coyote time, the numbers behind reach
- [[genre-platformer]] — jump forgiveness
- [[moody-3d-look-godot]] — lighting for tight spaces
- [[rbx-npc-ai-and-pathfinding]] — agent size limits for doors

## Sources
- https://book.leveldesignbook.com/process/blockout/metrics — engine tables, stairs, checked 2026-12-03
- https://book.leveldesignbook.com/process/combat/cover — cover heights, checked 2026-12-03
- https://create.roblox.com/docs/studio/avatar-settings — 5 and 6-6.5 stud heights, checked 2026-12-03
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment — 10-stud rules, checked 2026-12-03
- https://create.roblox.com/docs/reference/engine/classes/Humanoid/JumpPower — defaults, via search summary
- https://devforum.roblox.com/t/mad-studio-map-layout-design-guidebook/1246963 — footprints, cover, checked 2026-12-03
