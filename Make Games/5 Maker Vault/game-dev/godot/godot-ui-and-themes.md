---
description: 'Godot 4 UI in practice: containers and size flags, stretch mode and aspect, one project Theme with type variations, controller focus navigation, mouse_filter, RichTextLabel effects, tweening controls inside containers, 4.5-4.7 UI additions. Read before building any menu, HUD or shop screen.'
tags: [game-dev, godot, ui]
updated: 2026-12-03
---
# Godot UI and themes

Design intent (what screens should look like) lives in [[game-menus-and-hud]] and [[game-ui-by-genre]]; this note is the Godot mechanics. Docs are 4.7; items tagged with a version are from the release pages.

## Recommendations
A good baseline: one `theme.tres` (font pairing, colors, `StyleBoxFlat` panels, all five button states); `Control` anchors + containers, designed at 1920x1080 with `stretch_mode = canvas_items`, `aspect = expand`; one reusable `menu_button.tscn` with press-scale tween + hover sound; display 64/40, body 22, label 16 at 1080p; pops `TRANS_BACK`/`EASE_OUT` 0.18 s, slides `TRANS_CUBIC` 0.25 s; HUD on a `CanvasLayer`. No emoji, ASCII UI strings.

## How-to / examples
**Stretch settings (docs `multiple_resolutions`).**
| Project | Base size | Mode | Aspect | Extra |
|---|---|---|---|---|
| Desktop, non-pixel (common default) | 1920x1080 | `canvas_items` | `expand` | for a 4K base also raise Default Theme Scale to 2.0-3.0 |
| Pixel art | 640x360 | `viewport` | `keep` or `expand` | scale mode `integer`; use Exclusive Fullscreen with integer scale |
| Non-game tool | smallest window | `disabled` | keep | set `get_window().min_size` in `_ready()` |
Runtime: `get_tree().root.content_scale_mode`, `content_scale_size`, `content_scale_factor`. For low-res 3D, keep UI **outside** the low-res SubViewport so text stays sharp ([[moody-3d-look-godot]]); `canvas_items` leaves 3D unaffected.

**Containers (docs `gui_containers`).** Children of a container give up their own position and size; manual changes are overwritten on resize. Size flags: Fill (default), Expand, Shrink Begin/Center/End; `size_flags_stretch_ratio` splits expanding space (2 gets twice 1). `GridContainer` needs `columns`. `MarginContainer` padding is a theme constant (`margin_left` etc.), set as constant overrides. `HFlowContainer`/`VFlowContainer` wrap. Min size via `custom_minimum_size`. Anchors are fractions 0-1 of the parent and offsets are pixels from the anchor; center = all anchors 0.5 and offsets minus/plus half size.

**Project Theme.** Create via FileSystem > New Resource > Theme; set as project theme (Project Settings > GUI > Theme > Custom, per the standard setting `gui/theme/custom`; the page I fetched did not name it, confirm in Project Settings). A theme made from a node's Inspector is bundled in the scene unless you save it to a file. Use **Theme Type Variations** for "primary button", "danger button", "perk card": set `theme_type_variation` on the node (a base type plus overrides) instead of per-node overrides. Default font is only editable in the Inspector, not the theme editor. Pinned StyleBoxes update all StyleBoxes of that type together. Preview does not auto-refresh: hit reload.

**Focus and controller navigation (docs `gui_navigation`, `Control`).**
```gdscript
func _ready() -> void:
	$Menu/PlayButton.grab_focus.call_deferred()   # without initial focus, keys/pad do nothing
```
- `focus_mode`: `FOCUS_NONE` / `FOCUS_CLICK` / `FOCUS_ALL` (Labels default none, Buttons all). Hidden node loses focus.
- Neighbors: `focus_neighbor_top/bottom/left/right`, `focus_next/previous` (NodePath). Unset means Godot guesses nearest: set explicitly in irregular grids (a perk shop).
- `ui_up/ui_down/ui_accept/ui_focus_next` are for focus only; docs say do not use them for gameplay.
- 4.6: mouse clicks no longer trigger the keyboard/gamepad focus outline, and mouse vs keyboard focus can be styled separately. Style `focus` StyleBox for pad users, keep it obvious (a visible ring or glow is accessibility, see [[game-onboarding-and-accessibility]]).
- Opening a popup/pause menu: save `get_viewport().gui_get_focus_owner()`, `grab_focus()` the menu, restore on close.

**`mouse_filter`.** `STOP` (default) eats the event; `PASS` lets it bubble; `IGNORE` ignores. Decorative icons/overlays over buttons need `IGNORE` or they swallow clicks. A full-screen transparent `ColorRect` fade layer must be `IGNORE` when idle.

**Tweens on controls inside containers.** The container rewrites `position`/`size` on every layout pass, so tweening those fights it. Safe options: tween `scale` or `modulate` (set `pivot_offset` to center first; 4.6 adds `pivot_offset_ratio`, a 0-1 fraction, so it survives resizing); or, in 4.7, the new `offset_transform_*` properties translate/rotate/scale a control without the container overriding it (4.7 release page; I have not tested). Create a new tween per play (finished tweens are invalid, see [[godot4-patterns]]); `set_trans(TRANS_BACK).set_ease(EASE_OUT)` for pops. 4.7 adds `Tween.tween_await()` (waits on a signal): release page lists it only, no semantics, so read the class page before use. Timing numbers: [[motion-and-timing]].
```gdscript
func pop() -> void:
	pivot_offset = size / 2.0
	scale = Vector2(0.92, 0.92)
	create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT).tween_property(self, "scale", Vector2.ONE, 0.18)
```

**RichTextLabel (docs `bbcode_in_richtextlabel`).** `bbcode_enabled = true`. Built-in effects: `[wave amp=50 freq=5]`, `[shake rate=20 level=5]`, `[rainbow freq=1 sat=0.8 val=0.8]`, `[pulse]`, `[tornado]`, `[fade start=4 length=14]`. Effects that move glyphs get clipped by node bounds: disable Clip Contents or add margin. Animated effects pause with the tree (Process > Mode changes it). Use `append_text()`/`push_*()`/`pop()` rather than appending to `text` (assigning `text` wipes formatting added by the append functions). Custom effect: extend `RichTextEffect`, `class_name`, implement `_process_custom_fx(char_fx)` returning true, register in Markup > Custom Effects or `install_effect()`. For a typewriter use `visible_characters` / `visible_ratio` (class reference; the BBCode page does not cover them). Threaded text (Threading > Threaded) only if long text blocks the main thread.

**New in 4.5-4.7 worth knowing.** 4.5: AccessKit screen reader support for Controls, experimental. 4.6: `pivot_offset_ratio`; focus outline change above. 4.7: `offset_transform_*`; `PopupMenu` search bar; `RichTextLabel` images scalable in `em` (`height=1em`); `TextureRect` tiling `AtlasTexture` for nine-patch-like use; `DrawableTexture2D`.

**Fonts.** Import with mipmaps and antialiasing for text that scales; `FontVariation` for weights; ASCII-only UI string literals.

## Gotchas
- Adding to `text` after `append_text()` erases formatting (above).
- Two controls using the same Theme type but different `StyleBox` instances: pinning one pins all of that type in the editor.
- Anchors vs offsets mix-ups: top-left at center instead of centered control.
- A control hidden by `visible = false` loses focus; give focus to something else first.
- Containers + `scale` tweens do not affect layout (scale is visual), so a scaled card overlaps neighbors: add margin or tween back.
- UI scale for 4K: set content scale factor or Default Theme Scale, never per-font hacks.

## Related
- [[game-menus-and-hud]] — what menus/HUD must contain, text sizes per screen
- [[game-ui-by-genre]] — tabletop/casino HUD density and diegetic choices
- [[game-feel]] — press-scale and number count-up numbers
- [[godot-shaders-and-vfx]] — canvas_item shaders for UI effects
- [[motion-and-timing]] — duration/easing tokens
- [[lt-choosing-fonts]] — picking the font the Theme is built on

## Sources
- https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/tutorials/ui/gui_containers.html, size_and_anchors.html, gui_navigation.html, gui_using_theme_editor.html, bbcode_in_richtextlabel.html (checked 2026-12-03)
- https://docs.godotengine.org/en/stable/classes/class_control.html (first 100k chars)
- https://godotengine.org/releases/4.5/ , /4.6/ , /4.7/
