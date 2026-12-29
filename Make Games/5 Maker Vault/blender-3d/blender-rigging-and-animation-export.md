---
description: 'Rigging and animating game characters in Blender 5.x and getting separate clips into engines: Rigify (and its 160-deform-bone cost), automatic weights, bone-influence limits per engine, NLA tracks to named glTF animations, Godot loop/root-motion hints, Mixamo route and license. Read before rigging, weighting or animating anything that will ship to Godot, Unity or Roblox.'
tags: [blender-3d]
updated: 2026-12-03
---
# Rigging and animation for games

Checked on Blender 5.1.2 headless. Modeling for deformation is in [[blender-lowpoly-and-psx-modeling]]; the export dialogs are in [[blender-export-to-engines]].

## Recommendations
- Skeletons from real anatomy; clean hierarchy; smooth weights at shoulders, elbows, hips, knees, spine, fingers; Rigify when it fits, custom when it does not; corrective shape keys where deformation breaks.
- Animate with intent (anticipation, follow-through, arcs, weight); no robotic linear motion; refine curves in the Graph Editor.
- Rigs and animation should be **rebuildable from a script in the project**, not hand state in a `.blend` (see [[blender-bpy-scripting-cheatsheet]]).
- Static props and set pieces need no armature. A static high-poly character with no armature needs retopology before any rigging.

## How-to / examples
### Pick the rig
| Need | Use | Why |
|---|---|---|
| Humanoid, hand-keyed animation, many clips | Rigify | Generated IK/FK, deform bones separate from controls |
| Humanoid, free mocap clips | Mixamo auto-rig route | Skip rigging; see below |
| Door, lid, card flipper, arm, simple machine | 1-5 bone custom armature | Fewer moving parts, faster, easy to export |
| Face acting | Shape keys (morph targets) | Cheap to export; a bone face costs dozens of bones |

### Rigify in a script (verified on 5.1.2)
```python
import bpy
bpy.ops.preferences.addon_enable(module="rigify")      # bundled, not enabled by default
bpy.ops.object.armature_human_metarig_add()            # also armature_basic_human_metarig_add, _basic_quadruped_, _cat_, _wolf_, _horse_, _bird_, _shark_
meta = bpy.context.active_object
# ... edit meta bones to fit the mesh (Rigify assumes 1 unit = 1 m, human ~2 units tall) ...
bpy.ops.pose.rigify_generate()                         # active object must be the metarig
rig = bpy.context.active_object                        # generated object is named "rig"
deform = [b.name for b in rig.data.bones if b.use_deform]
```
The full Human metarig has 159 bones, the generated rig 706 bones of which **160 deform** (`DEF-*`, in the DEF bone collection). That is heavy for a game character. Use the **Basic Human** (no face or fingers) meta-rig, or delete the Face bone collection before generating (manual: remove face bones in Edit Mode if facial animation will use shape keys). Manual alignment tips: slight bend at knees and elbows so Rigify knows the pointing direction, spine straight in front view.

### Weights
```python
# mesh selected, armature active, then:
bpy.ops.object.parent_set(type="ARMATURE_AUTO")   # automatic weights (enum read from 5.1.2)
```
Ran on a 2-bone test: vertex groups `root` and `spine` plus an Armature modifier were created. Rigify manual: "armature deform with automatic weights does a really good job out of the box" if bones are placed right and the mesh has enough topology. Then fix shoulders, hips and fingers in Weight Paint mode.
- **Limit 4 influences per vertex** for Roblox (hard rule: "a vertex can not be influenced by more than 4 bones"); Godot's importer offers 4 (compatible) or up to 8, and Unity's default is 4 bones per vertex in its quality settings (unverified here). Blender: Weights > Limit Total to 4, then Normalize All.
- Roblox also needs frozen bones: scale 1,1,1, rotation 0,0,0, root at 0,0,0, and no skin weight on the root bone.
- Export the rest pose: Godot docs say the mesh must not be deformed by bones at export; reset the skeleton to T-pose or rest before exporting.

### One action per clip, as named glTF animations
Blender's glTF **Actions** mode (default) exports an action if it is the active action or **stashed/pushed down in an NLA track**; the glTF animation name is the action name, and you can rename it via the NLA track. Since Blender 4.4 (slotted actions) tracks merge by action, not by track name. Verified 5.1.2: two actions on two NLA tracks (`idle_loop`, `hit`) exported as two glTF animations with the same names, one skin, joints intact.
```python
ad = arm.animation_data_create()
def push(name):                      # after keying an action on arm
    tr = ad.nla_tracks.new(); tr.name = name
    tr.strips.new(name, 1, ad.action)
    ad.action = None
# export one glTF animation per action
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB",
    export_animation_mode="ACTIONS", export_def_bones=True, export_apply=True)
```
Other modes (identifiers read from 5.1.2): `ACTIVE_ACTIONS` (one merged animation), `NLA_TRACKS` (each track a clip), `SCENE`, `BROADCAST`. Use `export_def_bones=True` (Export Deformation Bones only); Godot docs say non-deforming bones break shading when shape keys exist.
- Blender 5.x gotcha: `action.fcurves` was removed (5.0 change log). In 5.1.2 `hasattr(action, "fcurves")` is False. Read curves through `bpy_extras.anim_utils.action_get_channelbag_for_slot(action, slot).fcurves`, or the layered path `action.layers[0].strips[0].channelbag(slot).fcurves`.
- Godot: name an action with `loop` or `cycle` as prefix or suffix (`idle_loop`) and it imports with the loop flag; in Blender this is the NLA track/action name (Godot import-hints doc). Godot also offers **Import as Animation Library** to share one animation file across characters.
- **Root motion in Godot:** animate the root bone to move the character, then in the AnimationTree choose that bone as the root motion track; the clip stays in place visually and the motion is read back as a transform (Godot AnimationTree doc).
- Roblox: only **one animation track per exported mesh/model**; export each extra animation separately; FBX only; disable Add Leaf Bones (Roblox export page).
- Godot import option **Remove Immutable Tracks** drops tracks with only default values, and **FPS** sets baking rate (little benefit above 30, per the docs).

### Mixamo route (free mocap)
- Upload a humanoid mesh (FBX/OBJ), Mixamo auto-rigs it, pick animations, download FBX, then retarget or import in Blender or straight into Godot/Unity.
- Adobe's FAQ (as summarized by search, 2026-12-03): free with an Adobe ID, no subscription; characters and animations usable royalty-free in personal, commercial and non-profit projects including video games; **you may not redistribute the raw character or animation files** as asset packs; no credit required; not for training machine-learning models; not available to Enterprise/Federated IDs. Official help page returned 403 to fetch; the licensing FAQ thread dates from 2022 and was labeled a "technology preview", so re-read the live Adobe page before shipping.
- Check bone naming, root bone and scale after import; Mixamo FBX scale is often centimeter-based in practice (unverified, no source read); see the scale section in [[blender-export-to-engines]]. Mixamo's own 3D look is generic: for characters with their own identity, treat it as a motion source, not a style.

## Gotchas
- Rigify controls are not deform bones. Exporting all 706 bones bloats the file; export deform bones only.
- Rotation mode: Rigify bones use quaternions; mixing Euler keys and quaternion keys on one bone breaks blends.
- A pose left on the armature when baking adds to constraints that mix BEFORE (a known MCP trap): reset the pose before each bake.
- Exporting with the armature in pose mode with a mid-clip pose sets the wrong rest pose; use rest position (`export_rest_position_armature` default) and frame 0 unless you want the current pose (glTF option "Use Rest Position Armature").
- Non-uniform scale on a bone or armature breaks Roblox and many importers; apply scale on the armature and mesh.
- Bone roll and axis conventions differ in Godot/Unity retargeting; humanoid retarget in Unity (Avatar with T-pose, at least 15 bones) and Godot's skeleton retarget need matching bone maps. Details not verified here.

## Related
- [[blender-lowpoly-and-psx-modeling]] — topology that deforms well
- [[blender-export-to-engines]] — Godot/Unity/Roblox export settings
- [[blender-bpy-scripting-cheatsheet]] — scripting actions, NLA and export
- [[godot4-patterns]] — Godot-side code for AnimationPlayer and AnimationTree
- [[game-feel]] — why timing and anticipation matter more than polish

## Sources
All checked 2026-12-03.
- https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/addons/rigify/basics.rst (Generate Rig, DEF bone collection, automatic weights)
- https://docs.blender.org/manual/en/4.3/addons/rigging/rigify/basics.html (meta-rig list, 1 unit = 1 m, alignment tips)
- https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html (animation modes, NLA, slotted actions since 4.4)
- https://docs.blender.org/api/5.0/change_log.html (Action fcurves/groups/id_root removed; surfaced by search)
- https://create.roblox.com/docs/en-us/art/modeling/specifications.md and .../export-requirements.md (4 bones, frozen bones, one animation track, leaf bones)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst (loop/cycle)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.rst (animation library, skins, filters)
- https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/animation_tree.rst (root motion)
- https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775 (licensing; via search summary)
- Headless tests on Blender 5.1.2: Rigify generate, auto weights, NLA export (2026-12-03)
