---
description: 'Lessons from playtests about a 3D world: doors and walls that clip, paths into doors, screens that float off their frame, flat ceilings, floors that go dull with distance, coplanar flicker, cameras that cannot reach home, impossible jumps. Read before building or changing any level, room, prop layout or camera limits.'
tags: [lessons, game-logic, world, level-design, rendering, playtest]
updated: 2026-12-03
---
# World lessons

Level and prop bugs seen in real builds, and what the world was asked to feel like.

## Check every time
- **Nothing in the world clips, floats or sinks, and a script proves it.** Symptom: a path still goes into a door, paths and doors clip, only one room is lined up. Cause: doors placed by eye, paths running past the sill, no check at all. Fix: every door sits in its wall, every path ends at the sill, plus a clip detector that flags frames through walls, sunk things, tops wider than their base, walls by name, tiny faces and planted overlaps. Check: the clip detector runs in verify and fails on any hit.
- **Point-in-shape tests use signed winding, not parity.** The first clip detector used an even-odd inside test and missed things sitting inside overlapping shapes. Fix: signed winding number plus a swallowed() test for parts fully inside another. Check: a unit test with two overlapping footprints and a prop inside both.
- **A picture on a screen is part of the screen, not a second quad in front of it.** Symptom: screens sit off the frame instead of embedded. Cause: the picture was a separate quad laid a few mm in front of the device face. Fix: inlay the picture into the face. Check: a test that every picture is part of its screen (small gap, small tilt) over every screen.
- **Doors close fully and walls never pop in front of the player.** Symptom: doors do not fully close, and walls animate up whenever entering a room. Fix: door leaves lap past the middle; walls fade in from above, high up during a flight, never while on foot. Check: a test that closed leaves overlap; steps that walk into each room and assert no wall animation runs on foot.
- **Detail and reflections fade over a band; they never stop at a hard distance line.** Symptom: reflections do not render on the floor when far away, and floor detail only loads on zoom. Cause: floor detail and the mirror cut off at a fixed distance and only a few lit lines were drawn, so far floor turned grey and dull. Fix: one pattern at every distance, a fade band instead of a cut, more lit lines. Check: screenshots of the overview at the farthest zoom on High and Low compared against a near shot for floor contrast; a shader test that no detail term is multiplied by a step() of distance.
- **Two surfaces never share a plane.** Coplanar treads flickered. Adding one field to the material changed draw order and a different coplanar surface won, so the bug moved instead of going away. Fix: separate the surfaces by a real offset; pass material variants as an enum, not new fields. Check: Low quality in all views after any material change.
- **Camera limits are never smaller than the home view.** The overview camera could not get home at some window sizes because the clamp cut the home x. Fix: limits grow to include home. Check: a test at each verify size that home is inside the limits.
- **World signs read live state, not spawn-time state.** Room signs never showed what needs the user because the second line was decided once at spawn. Fix: signs read state every frame it changes. Check: a test that changes a room's state and asserts the sign text follows.
- **Moving a prop is a visible change; show it.** A merge moved some shelves by under a metre; it was noticeable and had to be shown before it was accepted. Check: a prop-position diff in review that lists every moved prop.
- **Little people keep off walls and props.** Their paths are kept clear of walls.
- **Jump gaps and climb heights are computed from the movement physics, never placed by eye.** Symptom: a validator found dozens of impossible jumps and several overlapping platforms across a dozen obby courses. Cause: gaps assumed far more flat reach than the real jump has, and sideways drift was added on top of the forward gap. Fix: a `jumpReach(deltaH)` curve, rise picked first, distance split into components, a safety factor below 1 and a minimum edge gap; hazards in the gaps, not on platforms. A parkour map reuses the curve, with its own curve for a faster chaser. Check: a course validator (0 impossible, 0 overlapping) after every map build (see [[roblox-lessons]]).
- **All geometry of an area derives from one anchor point.** Lobby support trusses used absolute world coordinates and were right only by luck at one position; after a move the lobby was wrong. Fix: everything from `Config.LOBBY_CENTER`. Check: move the anchor in a test build and screenshot.
- **Screenshot after every blind placement.** Inserted machines faced the wall, a stair handrail sloped the wrong way, a spawn pad floated about 1 stud, the containment box had corner gaps. A room collection left out of the export view layer shipped an empty model, so a whole room rendered as a black void with no error (see [[godot-lessons]]). Check: a render of every changed area before calling it done.
- **Railings and walls never block the view the area exists for.** A rail cap at eye height wiped out a whole overlook; the visible rail is now at hip height.
- **In a top-down 2D room, upright decor is its own sorted sprite and the player shows through when hidden.** Symptom: once only prop bases blocked, the player was drawn over decor, then vanished completely behind tall decor. Cause: decor painted into the background has no sort order. Fix: decor sprites sorted at their base, and a silhouette of the player when behind; an outline plus a half-transparent checker read right. Check: silhouette tests and render tests.
- **The 2D camera keeps the walkable room clear of HUD rows.** At the home door the player, the door and the interact prompt were all under the top HUD row because the camera centred the room on the whole screen. Fix: camera inset from the HUD's measured cover; prompts placed so they never sit on the player or the thing they name. Check: top-row and prompt-placement tests.
- **Anything parked off-screen by position re-parks when the window size changes.** A grey band appeared down the right edge after going fullscreen because the scene-wipe panel was parked one screen-width right and re-parked only at startup. Fix: re-park on `size_changed`. Headless cannot see it; check with a windowed tool.

## Recommendations
- Roof: a closed ceiling beats an open top, but cut it into person-sized bays with beams and small lamps per panel so it does not feel like one big slab over your head.
- Props: every piece a real 3D model; a few variants rotated so repeats do not show; low poly is fine; nothing random or purposeless.
- Rooms: each room has something to walk up to and use (see [[gl-player-lessons]]).
- Floor: reflections and detail visible from the overview, not only up close.
- Lobbies are calm and coherent, not a party; aim for a clean, consistent style.
- Use real assets and real-world interior logic (store assets only, never ripped from other games); no random panes of glass.
- Players cannot fall off the playable area: seal ledges with an invisible containment box.
- More cover and parkour: leaves with collision, more obstacles; let the lobby look over the play map.
- Mixed 2D and 3D: redraw the 2D art to match the 3D.

## Related
- [[gl-world-design]] — level and room design this note adds failures to
- [[gl-world-by-engine]] — engine recipes for levels
- [[gl-visual-lessons]] — material, shader and look rules for the same world
- [[gl-player-lessons]] — body and walking rules that depend on solids
- [[gl-npc-design]] — little people moving through the world
- [[polish-and-quality-bar]] — nothing out of place as a quality bar
- [[roblox-lessons]] — jump physics and placement checks for Roblox maps
- [[rbx-genre-obby]] — obby design behind the gap rule
