---
type: guide
from: "KhronosGroup/Vulkan-Guide"
source: "https://github.com/KhronosGroup/Vulkan-Guide/blob/HEAD/chapters/extensions/VK_KHR_draw_indirect_count.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Vulkan Guide - Redirect Page

In an effort to allow the Vulkan Guide to better communicate with the Vulkan Spec, which is written in Asciidoc markup,
the Vulkan Guide has been converted from Markdown to Asciidoc markup. If you are looking for the former contents of this page, please refer to [VK_KHR_draw_indirect_count.adoc](./VK_KHR_draw_indirect_count.adoc).
lls together the same parameters are stored in a `VkBuffer` in blocks of `VkDrawIndirectCommand`. Using `vkCmdDrawIndirect` allows you to invoke a `drawCount` number of draws, but the `drawCount` is needed at record time. The new `vkCmdDrawIndirectCount` call allows the `drawCount` to also be in a `VkBuffer`. This allows the value of `drawCount` to be dynamic and decided when the draw call is executed.

[NOTE]
====
The `vkCmdDrawIndirectCount` and `vkCmdDrawIndexedIndirectCount` functions can be used if the extension is supported or if the `VkPhysicalDeviceVulkan12Features::drawIndirectCount` feature bit is `true`.
====

The following diagram is to visualize the difference between `vkCmdDraw`, `vkCmdDrawIndirect`, and `vkCmdDrawIndirectCount`.

image::{images}extensions/VK_KHR_draw_indirect_count_example.png[VK_KHR_draw_indirect_count example]
