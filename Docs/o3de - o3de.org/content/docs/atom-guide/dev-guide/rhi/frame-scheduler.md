---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/atom-guide/dev-guide/rhi/frame-scheduler.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The **frame scheduler** is a system for facilitating efficient GPU work submission. It provides a user-facing API for preparing (constructing), compiling, and executing a frame graph. The graph provides knowledge of the whole frame and is processed through phases down to platform-specific actions. Since the graph is known upfront, hazard tracking, memory aliasing, and cross-queue synchronization become much simpler problems. The frame becomes fully deterministic.