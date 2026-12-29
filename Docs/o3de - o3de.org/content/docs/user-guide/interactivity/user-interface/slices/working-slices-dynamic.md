---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/interactivity/user-interface/slices/working-slices-dynamic.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

A slice flagged as a dynamic slice can be used like any other slice, but it can also be instantiated at runtime.

You can flag a slice as dynamic in the **Asset Browser**.

**To flag a slice as dynamic**
+ Right-click the `.slice` file and choose **Set Dynamic Slice**.

To instantiate a UI slice at runtime, use the **UiSpawner** component on a UI element. This causes the system to automatically spawn a dynamic slice on activation. It also exposes a bus to Lua and C++ that allows the slice to be instantiated whenever needed.
