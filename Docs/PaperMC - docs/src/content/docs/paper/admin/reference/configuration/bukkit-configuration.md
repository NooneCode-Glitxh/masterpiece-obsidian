---
type: guide
from: "PaperMC/docs"
source: "https://github.com/PaperMC/docs/blob/HEAD/src/content/docs/paper/admin/reference/configuration/bukkit-configuration.mdx"
licence: "BSD 2-Clause"
trust: project docs
made: build.py
---

import ConfigNode from "/src/components/ConfigNode.astro";
import BukkitYML from "/src/config/paper/bukkit.yml?raw";
import { parse } from "yaml";

:::note

The below YAML shows you the structure and default values for `bukkit.yml`.

Click on a leaf node to view the description for that setting.

:::

<ConfigNode data={parse(BukkitYML)} />
