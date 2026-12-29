---
type: guide
from: "PaperMC/docs"
source: "https://github.com/PaperMC/docs/blob/HEAD/src/content/docs/waterfall/configuration.mdx"
licence: "BSD 2-Clause"
trust: project docs
made: build.py
---

import ConfigNode from "/src/components/ConfigNode.astro";
import WaterfallConfigYML from "/src/config/waterfall/waterfall-config.yml?raw";
import { parse } from "yaml";

This page details the various configuration settings exposed by Waterfall. These settings can be
found in waterfall.yml.

If you want information on settings in BungeeCord's config.yml, you should see its respective
documentation pages.

:::note

The below YAML shows you the structure and default values for the global configuration.

Click on a leaf node to view the description for that setting.

:::

<ConfigNode data={parse(WaterfallConfigYML)} />
