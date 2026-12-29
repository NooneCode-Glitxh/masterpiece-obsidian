---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/action-manager/fundamentals/architecture/sort-keys.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The menu manager and toolBar manager APIs provide ways to add actions and other items to the UI. To allow custom ordering with an eye to extensibility, these calls use the concept of sort keys.

A sort key is an integer that is used to determine the absolute ordering of elements in a menu or toolbar.
When the menu or toolbar is generated, items will be shown in order by their sort key. If multiple elements share the same sort key, they will then be shown in order as they were added.
In general, it is recommended to leave some space between items when populating a menu that is likely to be extended from a Gem, so that there is enough leeway to introduce items in-between.