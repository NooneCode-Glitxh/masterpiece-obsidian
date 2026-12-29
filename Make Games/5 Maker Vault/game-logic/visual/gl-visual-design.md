---
description: 'Engine-independent design of the visual feedback layer: camera feel, VFX, hit feedback and juice, post-processing, readability, LOD and art style consistency, with rules, pitfalls and a checklist. Read before polishing a game or deciding how hits, effects and looks are built.'
tags: [game-logic, visual, design, juice, vfx, camera, post-processing, lod]
updated: 2026-12-03
---
# Visual system: design

Recipes: [[gl-visual-by-engine]].

## Recommendations
- Instant input feedback is the first priority: a press shows something on the next frame (a flash, a squash, a muzzle burst) before any server answer.
- Roblox mass production: a shared effects kit (hit flash, floating numbers, screen shake, a few particle presets) and a lighting preset set; per-game art and palette. Quality floor: every hit, pickup and death has feedback; effects never tank mobile frame rate.
- Each product gets its own look, never a default template ([[unity-urp-look-and-psx]], [[moody-3d-look-godot]] for a moody low-res look).
- Performance before polish: an effect that costs frames is cut or simplified.

## What the system is responsible for
Making state readable and actions satisfying. Sub-parts:
1. **Camera feel**: follow smoothing, lookahead, FOV change with speed, shake, hit-stop (a brief freeze or slow on impact), recoil kick.
2. **VFX**: particles, trails, decals, screen-space effects; pooled and budgeted.
3. **Hit feedback and juice**: a stack of small reactions to one event (flash, squash and stretch, knockback, sound, number pop, time slow). Juice is many cheap cues layered, not one big one.
4. **Post-processing**: bloom, color grading, vignette, fog, depth of field, film grain, low-res or dither for retro looks.
5. **Readability**: the player can tell friend from foe, hazard from floor, and threat direction at a glance.
6. **LOD and culling**: simpler models and fewer effects with distance.
7. **Style consistency**: one palette, one line and shading rule, one resolution of detail.

## Data shapes
```
FeedbackEvent { kind: hit|kill|pickup|levelup|hurt, pos, normal, magnitude, sourceId }
FeedbackProfile { kind -> [ {cue: flash|shake|particles|sound|hitstop, amount, duration} ] }
```
- One gameplay event fans out to a data-driven profile. Gameplay code emits `FeedbackEvent`, never plays effects directly; designers tune the profile.
- Client only. Effects are cosmetic and never feed back into game state. In multiplayer the server sends the event (or the client predicts its own) and each client renders locally ([[small-multiplayer-netcode]]).

## Feel rules and numbers
- **Layer cues**: a good hit has at least three: visual, audio, motion. See [[game-feel]] and [[multisensory-feedback-and-haptics]].
- **Screen shake**: short and decaying; heavier on big events, off or reduced by an accessibility option. Vlambeer's "Art of Screenshake" talk demonstrates 30 tweaks on a basic shooter, including shake, camera kick and slow motion, and is the standard reference. Exact amounts are game-specific [rule].
- **Hit-stop**: brief freeze of attacker and victim. [rule] 2 to 6 frames at 60 fps for light hits, up to about 10 for heavy; keep it off the UI and the camera for responsiveness.
- **Timing**: feedback onset within the same frame as the cause; durations of 100 to 300 ms for most cues [rule]. Motion curves: [[motion-and-timing]], [[math-interpolation-easing-and-smoothing]].
- **Attention**: fast motion pulls the eye; keep the one important thing the brightest or fastest ([[motion-attention-and-visual-limits]]).
- **Contrast**: threat vs background needs luminance contrast, not only hue ([[color-perception-and-contrast]]).
- **Palette discipline**: 3 to 5 base hues per game [rule] plus an accent reserved for interactables and danger.

## Gotchas
- Screen shake nausea; always provide an intensity slider and a reduce-motion setting ([[game-onboarding-and-accessibility]]).
- Particle overdraw on mobile: many large transparent quads cost more than many opaque tris.
- Hit-stop applied through global time scale also freezes audio, UI and netcode timers; apply to the two actors only.
- Post-processing that hides gameplay: heavy bloom or fog erasing enemy silhouettes.
- Effects spawned per event without pooling, then GC or instance-creation hitches.
- Style drift: assets from many sources with different texel density and saturation; set a reference sheet.
- Camera shake applied to the rig the controller reads from (breaks aiming); shake only the view.

## How it plugs into other systems
- Player: the damage and ability systems emit feedback events ([[gl-player-design]]).
- Audio: the same event triggers the sound; keep them in one profile ([[gl-audio-design]]).
- World: zones switch lighting and post presets; day/night drives sun and fog ([[gl-world-design]]).
- NPC: telegraphs are visual cues first ([[gl-npc-design]]).
- Core: global effect quality setting and reduce-motion in settings ([[gl-system-and-core-design]]).

## Checklist
- [ ] Every hit, kill, pickup and hurt has 3+ cues
- [ ] Gameplay emits events; a profile table maps them to effects
- [ ] Shake and hit-stop have intensity settings
- [ ] Effects pooled and capped; mobile checked
- [ ] Threats readable by luminance and shape
- [ ] One palette and style sheet
- [ ] LOD and distance culling on repeated assets

## Related
- [[gl-visual-by-engine]] — particles, post, camera per engine
- [[gl-audio-design]] — paired feedback channel
- [[godot-shaders-and-vfx]] — Godot effect depth
- [[rbx-sound-and-atmosphere]] — Roblox lighting and mood
- [[ui-and-feel]] — Roblox UI feel
- [[game-feel]] — Godot juice recipes: hit-stop, shake, tweens
- [[multisensory-feedback-and-haptics]] — why sight, sound and rumble land together
- [[gestalt-and-visual-hierarchy]] — preattentive features that keep hits readable
- [[motion-attention-and-visual-limits]] — screen-shake and motion-sickness limits

## Sources
- Vlambeer, "The Art of Screenshake" (INDIGO Classes 2013), summarized via search results, 2026-12-03. Hit-stop frame counts are [rule], unsourced.
