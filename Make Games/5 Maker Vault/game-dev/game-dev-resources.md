---
description: 'Vetted external sources for game dev (Godot, Unity, game feel, rendering, netcode) with what each is good for and whether it was actually read. Read when you need to look something up or cite a source.'
tags: [game-dev, sources]
updated: 2026-12-03
---
# Game dev resources

## Recommendations
- Look up API names in the **stable** docs for the project's locked Godot version (`docs.godotengine.org/en/stable/classes/class_<lowercase>.html`) before writing; Godot 4 renamed many 3.x APIs ([[godot4-patterns]]).
- Judge addons and shader packs by last commit and license, not stars. CC0 snippets (godotshaders.com) are safe to adapt; check the license line on each.
- Videos: cite only when a transcript or description is readable.

## How-to / examples
| Need | Go to | Read? |
|---|---|---|
| Scene/signal/autoload rules | docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html | yes |
| Typed GDScript, warnings | .../tutorials/scripting/gdscript/static_typing.html | yes |
| CLI flags, headless, export | .../tutorials/editor/command_line_tutorial.html, .../tutorials/export/exporting_projects.html | yes |
| `@rpc`, ENet, authority | .../tutorials/networking/high_level_multiplayer.html | yes |
| Low-res 3D, FSR | .../tutorials/3d/resolution_scaling.html | yes |
| Environment, fog, tonemap | .../tutorials/3d/environment_and_post_processing.html, .../classes/class_environment.html | yes (class page first 100k chars) |
| Screen-reading shaders | .../tutorials/shaders/screen-reading_shaders.html | yes |
| Fixed timestep | gafferongames.com/post/fix_your_timestep/ | yes |
| Snapshot interpolation | gafferongames.com/post/snapshot_interpolation/ | yes |
| Prediction, interpolation, lag comp | gabrielgambetta.com (fast-paced multiplayer series: client-side-prediction-server-reconciliation, entity-interpolation, lag-compensation) | yes |
| Celeste forgiveness techniques | maddymakesgames.com/articles/celeste_and_forgiveness/ | yes |
| Hit-stop and shake code in Godot 4 | uhiyama-lab.com/en/notes/godot/hit-feedback-hitstop/ | yes |
| PSX vertex snap shader (CC0) | godotshaders.com/shader/ps1-psx-model/ | yes |
| Unity UnityEvent, prefabs, execution order | docs.unity.com/en-us/engine/current/manual/... (see [[godot-to-unity-map]]) | yes |
| ws library | github.com/websockets/ws | yes |
| Official Godot demos (idiomatic scenes) | github.com/godotengine/godot-demo-projects | not re-read |
| Screen shake math (trauma) | GDC 2016 "Math for Game Programmers: Juicing Your Cameras With Math", Squirrel Eiserloh (gdcvault.com/play/1023146; also on YouTube v=tu-Qe66AvtY) | **no**: page had title only, no transcript |
| Low-fi look talk | Godotfest 2025 "Less is More: Modern Approaches to Low-Fi Visuals", Antti Tiihonen (app.media.ccc.de/v/godotfest2025-less-is-more-modern-approaches-to-low-fi-visuals) | abstract only |
| Valve Source networking | developer.valvesoftware.com/wiki/Source_Multiplayer_Networking | **blocked (403)** |
| Godot PSX demos | github.com/MenacingMecha/godot-psx-style-demo | search result only |

## Gotchas
- docs.godotengine.org pages named in old tutorials may 404 (e.g. `.../3d/scaling_3d.html` and `.../best_practices/autoloads_versus_internal_nodes.html` both 404; use `resolution_scaling.html` and `scene_organization.html`).
- `docs.unity3d.com/Manual/...` redirects (302) to `docs.unity.com/en-us/engine/current/manual/...`; the ScriptableObject page there 404'd on direct fetch.
- Hit-stop frame counts and coyote/buffer frame counts vary by source (GameJuice, FreeGameSprites, GameRant, ssbwiki Hitlag were seen only as search snippets). Treat as tuning ranges ([[game-feel]]).
- Buckshot Roulette's own production method is not documented in anything verified; do not state it as fact ([[moody-3d-look-godot]]).

## Related
- [[small-multiplayer-netcode]] — netcode sources summarized there
- [[design-art-resources]] — palette and art tool sources
- [[roblox-resources]] — sibling source list for Roblox

## Sources
- URLs in the table above marked "yes" were fetched on 2026-12-03.
