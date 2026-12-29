---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/tools-ui/ux-patterns/error/components/log-table.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

*Log tables* are used to convey a long stream of notification updates that occurred in succession. Each item in the log table is accompanied by a status indicator, which informs the user of items that require the user's attention. These are frequently used to signal errors/failures, warnings, or information. 

For example, the following image shows a log table with status indicators next to each item in the **Asset Processor**.

![Event Log](/images/tools-ui/log-table/event-log.png)

A log table may contain two sections. In the first section, a table that displays an error will show a secondary box that allows users to expand on specific errors to get their full details. The importance of this section is it gives users enough information to understand the errors. The second section contains a table that displays how users can resolve errors or links to help documentation.