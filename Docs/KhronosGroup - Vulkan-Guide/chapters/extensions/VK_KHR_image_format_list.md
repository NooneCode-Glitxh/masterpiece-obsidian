---
type: guide
from: "KhronosGroup/Vulkan-Guide"
source: "https://github.com/KhronosGroup/Vulkan-Guide/blob/HEAD/chapters/extensions/VK_KHR_image_format_list.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# Vulkan Guide - Redirect Page

In an effort to allow the Vulkan Guide to better communicate with the Vulkan Spec, which is written in Asciidoc markup,
the Vulkan Guide has been converted from Markdown to Asciidoc markup. If you are looking for the former contents of this page, please refer to [VK_KHR_image_format_list.adoc](./VK_KHR_image_format_list.adoc).
an cause access to that `VkImage` to perform worse than an equivalent `VkImage` created without `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` because the implementation does not know what `VkImageView` formats will be paired with the `VkImage`. This may force the implementation to disable (`VkImageView`) format-specific optimizations such as lossless image compression. If the `VkImageFormatListCreateInfo` struct is used to explicitly list the `VkImageView` formats the `VkImage` may be paired with, the implementation may be able to enable format-specific optimization in additional cases.

If the application is not using the `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` to create images, then there is no need to be concerned with this extension.
