---
type: guide
from: "PaperMC/docs"
source: "https://github.com/PaperMC/docs/blob/HEAD/src/content/docs/paper/admin/reference/configuration/global-configuration.mdx"
licence: "BSD 2-Clause"
trust: project docs
made: build.py
---

import ConfigNode from "/src/components/ConfigNode.astro";
import PaperGlobalYML from "/src/config/paper/paper-global.yml?raw";
import { parse } from "yaml";

:::note

The below YAML shows you the structure and default values for the global configuration (`config/paper-global.yml`).

Click on a leaf node to view the description for that setting.

:::

<ConfigNode data={parse(PaperGlobalYML)} />
