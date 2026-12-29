---
description: 'Lessons from look decisions and real render bugs: tight palettes, in-room screen styles, no decoration, real logos, NaN dots in shaders, black metal fronts, near-white lights, color-only status. Read before picking a look, writing a shader or changing materials in any game or 3D app.'
tags: [lessons, game-logic, visual, art-direction, shaders, rendering]
updated: 2026-12-03
---
# Visual lessons

Look decisions that held up, rejected options, and the render bugs that came with them.

## Check every time
- **A shader never takes pow, sqrt or log of a value that can go negative.** Symptom: black dots across a surface on High. Cause: `pow` of a negative `uv.y` at MSAA edge samples gave NaN. Fix: clamp the input first. Check: grep shaders for `pow(`, `sqrt(`, `log(` with an unclamped argument; render the scene on High with MSAA in verify.
- **Integer division in a shader is checked for slivers.** Terminal screens showed thin slivers from integer division in the shader. Check every integer divide in cell or grid math.
- **Device faces use the case material, never a metal preset.** Metal materials made device fronts read black under the room lights. Fix: a case material for fronts. Check: a test that no device front uses a metal material.
- **Lit things are mid-tone, never near white.** Keep emissive and lit colors in the middle of the range. Check: a lint on material colors for emissive values above a set brightness.
- **Status is an icon plus a word, never color alone.** Applies to signs, screens and dashboards. Check: design review rejects any color-only state.
- **Show style options as real renders and pick one before building any screen.** Work that starts before a style is chosen gets redone. Check: the brief for any UI build names the picked style; no style, no build.
- **Graphs show real numbers.** A "sci-fi" feel with graphs, bars and spinning elements is fine, but every graph must be fed by real data; decoration graphs are out.
- **A look is judged on a real render, never on a green headless run or a number gate.** Symptom: the headless run is clean and green while the first render is almost entirely black with giant overlapping text; later the clip probes were green while hands showed through the table. Fix: real-pixel screenshots for every visual change, at each supported size; when a visual check cannot run, say so rather than faking it. Check: every visual unit ends with a screenshot of the build or the words "not verified" (see [[godot-lessons]]).
- **Judge 3D surfaces by measured screen pixels per texel.** Symptom: tables and rooms look very pixelated. Cause (measured): low-resolution textures at a high texel density, forced nearest sampling, a baked dither, no normal maps. Fix: linear filtering with mipmaps and anisotropy, rooms rebuilt to about 2 px per texel or less. Check: a room-quality audit scene.
- **Measure every source of motion before cutting an excessive screen-shake effect.** There was no discrete shake; it was a wobble wave, fisheye, FOV widening and hand tremor together. Fix: effects follow an eased (squared) ramp with smaller amplitudes; a short real shake only on a lost hand or knockout. Check: a feel probe.
- **Key colours are measured in a render.** Engine defaults hid twice: panels in Godot's default translucent grey, and an interact prompt in a blown-out mint that exists nowhere in the palette from additive 2D light (details in [[godot-lessons]]). Check: pixel samples of palette-critical elements in the screenshot step.
- **Lighting follows each room's theme.** A hospital should not have a flashlight on the character while the rest has lighting everywhere. Fix: lit houses drop the flashlight cone; dark houses keep the carried light.
- **When art is redrawn, the runtime visuals of the old art come along.** A port baked the spawn light into the background, so it stayed put; it should move with the player (see [[unity-lessons]]).

## Recommendations
- Palette: pick a tight one (for example a dark base with one metallic accent) and drop options that fail on screen.
- Screen style: judge candidate styles as real renders in the room; density somewhere in the middle, a little closer to practical.
- Background behind room screens: a blur of the room behind it, never a stock picture.
- No decoration: no thick borders, no ornaments, no big room-name plates, no 3D pieces that do nothing.
- Logos: use the real product logos; every app in an app list gets its own logo.
- Keep animation on screens; plain static monitors read as dead.
- Map: room names centred on their room; a thin accent line beats a heavy border.
- High and Low quality: High adds real detail to existing low-poly models; once a look is signed off, lock it.
- Room colours match each other; recolor existing pieces rather than generating new art.
- Games: refined and simple over flashy graphics. A prototype look (one font, flat UI, labelled blockouts) until art polish is wanted.
- 2D and 3D should look like one game: redraw the 2D floor to match the 3D tables, matching felt colours by pixels.
- No text painted on game surfaces: table names, dealer names, "DEALER"/"YOU" and card counts come off the felt and walls; reading the cards is the game (see [[ui-ux-lessons]]).
- A player hidden behind scenery shows as a dark silhouette.
- Each version of a game can get its own art when the plan says so, for example a port made from scratch with smaller textures.

## Related
- [[gl-visual-design]] — visual design this note adds decisions to
- [[gl-visual-by-engine]] — engine render recipes
- [[gl-world-lessons]] — floors, roofs and coplanar surfaces
- [[ui-ux-lessons]] — the same look on 2D screens
- [[color-and-type]] — palette and font rules
- [[style-catalog]] — named styles to pick from
- [[godot-lessons]] — Godot render traps behind several game items
- [[gl-npc-lessons]] — dealer looks and motion
