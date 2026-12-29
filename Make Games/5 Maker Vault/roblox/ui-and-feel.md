---
description: 'Roblox UI scaling, constraints, mobile thumb zones, input-adaptive prompts, tween snippets; read before building or restyling any ScreenGui.'
tags: [roblox]
updated: 2026-12-03
---
# UI and feel

## Recommendations
- Size with Scale plus constraints, not raw Offset: `UIAspectRatioConstraint` for fixed-shape elements, `UISizeConstraint` for pixel min/max, `AutomaticSize` for text-driven panels.
- Set `AnchorPoint` before `Position` (e.g. centered = anchor 0.5,0.5 and position 0.5,0,0.5,0).
- Keep important info and buttons out of the bottom-left and bottom-right corners (default mobile thumbstick and jump zones). Put frequent actions near the thumbs.
- Show context buttons only when relevant (ProximityPrompt-style) on mobile.
- Every action reachable by touch, gamepad (D-pad focusable) and keyboard; prompt text and icons follow the active input.
- Animate with TweenService on the UI object or a `UIScale`; start with 0.15-0.25 s for hover/press (starting values, tune by playing it).
- Design test on a real phone, smallest expected font size, before calling UI done.

## How-to / examples
Hover/press pop via UIScale (scales stroke and corners too):
```luau
local scale = Instance.new("UIScale"); scale.Parent = button
local info = TweenInfo.new(0.2)                       -- (time, style, direction, repeat, reverses, delay)
button.MouseEnter:Connect(function() TweenService:Create(scale, info, {Scale = 1.1}):Play() end)
button.MouseLeave:Connect(function() TweenService:Create(scale, info, {Scale = 1}):Play() end)
```
Constraints:
```luau
local c = Instance.new("UISizeConstraint"); c.MinSize = Vector2.new(200,200); c.MaxSize = Vector2.new(400,400); c.Parent = frame
local a = Instance.new("UIAspectRatioConstraint"); a.AspectRatio = 2; a.Parent = frame   -- width = 2x height
label.AutomaticSize = Enum.AutomaticSize.Y; label.TextWrapped = true
```
Text bounds: `UITextSizeConstraint` with `MinTextSize`/`MaxTextSize` works with `TextScaled`; keep MinTextSize at 9 or higher.

Touch check: `if UserInputService.TouchEnabled then ... end`; the default jump button lives in PlayerGui as `JumpButton` and exposes `IsLoaded`; position custom buttons relative to it (`AnchorPoint` 1,1; offset about -20 px).

Onboarding moment (Roblox docs): end the first-time experience with a designed payoff (reward, animation, celebratory effect) after the first loop completes.

## Gotchas
- `UISizeConstraint` and `UIAspectRatioConstraint` override layouts like `UIListLayout` on the same object.
- A button 40% from the top edge is reachable on a phone but almost unreachable on a tablet (Roblox docs): test tablet too.
- `ScrollingFrame` uses `AutomaticCanvasSize`, not `AutomaticSize`.
- `ScreenGui.ScreenInsets` enum items are `None`, `DeviceSafeInsets`, `CoreUISafeInsets`, `TopbarSafeInsets` (the reference page gives no descriptions; verify behavior in Studio emulator before relying on one). `ClipToDeviceSafeArea`, `SafeAreaCompatibility`, `IgnoreGuiInset` also exist as ScreenGui properties.
- Tween API facts not documented on the TweenService page: overlap behavior on the same property and the full EasingStyle list. Check in Studio instead of assuming.
- Studio: use device emulation for phone portrait/landscape; thin or very decorative fonts hurt mobile legibility (Roblox adaptive-design guidance).

## Related
- [[game-menus-and-hud]] — menus, HUD zones and controller focus
- [[game-feel]] — juice recipes for hits and rewards
- [[motion-and-timing]] — tween durations and easing
- [[mobile-web-patterns]] — touch target sizes and thumb zones
- [[lt-choosing-fonts]] — picking a font that fits the game

## Sources
- https://create.roblox.com/docs/ui/size-modifiers
- https://create.roblox.com/docs/ui/position-and-size
- https://create.roblox.com/docs/production/publishing/adaptive-design
- https://create.roblox.com/docs/reference/engine/classes/TweenService
- https://create.roblox.com/docs/reference/engine/classes/ScreenGui
- https://create.roblox.com/docs/reference/engine/enums/ScreenInsets
- https://create.roblox.com/docs/production/game-design/onboarding

Related: [[performance]], [[monetization-and-retention]]
