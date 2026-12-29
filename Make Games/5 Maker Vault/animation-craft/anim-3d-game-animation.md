---
description: '3D game animation from Blender to Godot and Unity: root motion versus in-place, blend spaces and state machines, IK basics, retargeting, animation compression, loop setup, and the stylized low-poly or PSX stepped look. Read before building a character controller around animations.'
tags: [animation-craft, 3d, godot, unity, root-motion, state-machine]
updated: 2026-12-03
---
# 3D game animation

Rigging, bone limits and exporting clips from Blender: [[blender-rigging-and-animation-export]]. Export dialogs: [[blender-export-to-engines]]. Low-poly look: [[blender-lowpoly-and-psx-modeling]], [[unity-urp-look-and-psx]].

## Recommendations
- Default to **in-place** animation driven by code speed for a gameplay character (responsive, simple). Use root motion only when the animation must match the world exactly (climbing, vaulting, big melee lunges, cutscene-like moves).
- Few clips, good blending. Idle, walk, run, jump, land, one attack, one hit reaction covers a prototype.

## How-to / examples
**Root motion vs in-place**
| | In-place | Root motion |
|---|---|---|
| Who moves the character | Your code (speed x direction) | The animation's root bone |
| Feet sliding | Possible if speed and clip disagree | Matches by design |
| Control feel | Instant, easy to tune | Slower to respond; harder to tune |
| Use for | Locomotion, shooters, platformers | Attacks with lunges, climbs, vaults, interactions |
- Godot 4: pick the root bone as the root motion track on the AnimationTree; the pose then plays in place and you read `get_root_motion_position()` / `_rotation()` / `_scale()` each frame and feed it to `move_and_slide` [src: Godot AnimationTree docs]. `RootMotionView` previews it on a floor grid.
- Unity: Animator "Use Root Motion"; the root transform is the body's projection on the Y plane. Bake Into Pose: Rotation for straight walks/runs, Position Y off for jumps, Position XZ on for idles to stop drift [src: Unity root motion docs]. Y movement uses gravity when Position Y is baked; that needs a Character Controller or Rigidbody.

**Blend spaces and blend trees** (blend several clips by a number)
- Godot: `AnimationNodeBlendSpace1D` (speed: idle-walk-run) and `BlendSpace2D` (move direction for strafing); sync modes None, Independent, Cyclic Mutable, Cyclic Constant [src]. Use `Blend2/Blend3` with track filters to layer upper body over lower body. `OneShot` plays an attack once, then returns; `TimeScale` changes speed [src].
- Unity: blend trees in the Animator window (same idea). Not re-read here beyond the root motion page.
- Keep walk and run on the same foot phase (both start left foot down) so blending does not cross-step. Use "Cyclic" sync modes for that in Godot.

**State machines**
- Godot `AnimationNodeStateMachine`: transitions Immediate, Sync or At End; auto-advance with an Advance Condition or Expression; call `travel("attack")` on the playback object from `parameters/playback` and it finds a path through transitions (A* search) [src].
- Rule: **the game state decides, the animation follows.** Keep real state (attacking, stunned) in your code state machine and set animation from it. Do not read "is the attack animation finished" as gameplay truth when you can avoid it; use timers or animation signals/events only for hit-box windows and sounds.
- Transition blend time: 0.05-0.15 s for most moves; instant (0) for attacks and hit reactions so input feels immediate [rule of thumb].

**IK basics**
- FK: rotate joints from the root down (animator's way). IK: set a target for the hand/foot and solve the joints back. Use IK for foot planting on uneven ground, hands on a weapon or ledge, head look-at. Use FK for most body motion.
- Godot 4 has `SkeletonModifier3D`-based IK nodes (e.g. look-at, two-bone); API names not re-checked here. Unity Humanoid has Animator IK (`OnAnimatorIK`) [secondary]. Check the exact pinned version before writing code.

**Retargeting**
- Unity Humanoid avatars map any humanoid skeleton to a shared muscle space so clips move between characters [secondary; page not re-read].
- Godot 4: BoneMap + SkeletonProfileHumanoid on import does the same job [secondary; not re-checked here]. Mixamo route and license: [[blender-rigging-and-animation-export]].
- Retargeting breaks when proportions differ a lot (huge hands, short legs). Expect foot sliding and arm clipping; fix with IK or hand-editing.

**Loops and compression**
- Unity: Loop Time plays the clip repeatedly; Loop Pose makes it seamless; trim start/end so first and last frames match [src]. Anim. Compression: Off (biggest, not advisable), Keyframe Reduction, Optimal for Generic/Humanoid. If it looks off, lower the error tolerances instead of switching compression off [src].
- Godot: set loop mode per animation on import or in the AnimationPlayer; the first and last keys must match for a clean loop.
- Blender side: key the last frame equal to the first, or export one frame short.

**Stylized and PSX motion**
- Low frame-rate "stepped" animation: key sparse poses and set interpolation to constant in Blender, or play clips at 8-12 fps. It reads as hand-made and hides mocap noise.
- PSX look: vertex jitter and affine texture wobble come from the shader, not the animation (see [[unity-urp-look-and-psx]], [[moody-3d-look-godot]]).
- Short clips and few bones keep file size and CPU low; mobile and Roblox limit bones per vertex (see the Blender note).

## Gotchas
- Root motion accumulates drift on idles; bake or zero XZ on idle clips.
- A state machine with transitions from every state to every state becomes unreadable. Use a "return to idle/locomotion" hub and `travel()`.
- Animation events fire only if the frame is not skipped; use windows (start/end) for hit-boxes, not a single frame.
- Time scale (hit-stop) also freezes animation unless you exclude it; see [[game-feel]].

## Related
- [[blender-rigging-and-animation-export]] — rig, NLA, glTF names
- [[blender-export-to-engines]] — export settings
- [[anim-12-principles]] — what to put in the poses
- [[anim-character-and-sprite]] — 2D equivalent
- [[godot4-patterns]] — scene and state patterns
- [[unity-architecture-patterns]] — Unity structure
- [[godot-3d-performance]] — cost of skeletons and animation trees

## Sources
- https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html — nodes, state machine travel, root motion, checked 2026-12-03
- https://docs.unity.com/en-us/engine/current/manual/animation-section/animation-mecanim/avatar-creationand-setup/root-motion — root transform, Bake Into Pose, checked 2026-12-03
- https://docs.unity.com/en-us/engine/current/manual/assets-and-media/asset-types/models/importing/class-animation-clip — compression and loop settings, checked 2026-12-03
