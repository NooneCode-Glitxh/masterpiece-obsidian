---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/editor/scenes/components/layoutchild.md"
licence: "MIT"
trust: project docs
made: build.py
---

The LayoutChild Component enables an element that is controlled by a LayoutGroup Component to override the default behavior of the Layout Group.

See [Layout Children](/user-manual/user-interface/layout-groups/#layout-children) for how a layout child changes the way its element is laid out.

![LayoutChild Component](/img/user-manual/editor/scenes/components/component-layoutchild.webp)

## Properties

| Property              | Description |
|-----------------------|-------------|
| Min Width             | Set the minimum width that the element can be rendered at. |
| Max Width             | Set the maximum width that the element can be rendered at. |
| Min Height            | Set the minimum height that the element can be rendered at. |
| Max Height            | Set the maximum height that the element can be rendered at. |
| Fit Width Proportion  | The proportion of additional space that the element will take up if the layout group is set to stretch or shrink. |
| Fit Height Proportion | The proportion of additional space that the element will take up if the layout group is set to stretch or shrink. |
| Exclude from Layout   | Completely ignore this element when calculating the layout. |

## See Also

- [LayoutGroup Component](layoutgroup.md) - The parent component that controls layout
- [Element Component](element.md) - Required for UI layout
- [Layout Groups](/user-manual/user-interface/layout-groups/) - How layout groups place their children, and layout children

## Scripting Interface

You can control a LayoutChild Component's properties using a [Script Component](script.md). The LayoutChild Component's scripting interface is [here](https://api.playcanvas.com/engine/classes/LayoutChildComponent.html).
