---
type: guide
from: "PaperMC/docs"
source: "https://github.com/PaperMC/docs/blob/HEAD/src/content/docs/paper/admin/reference/configuration/server-properties.mdx"
licence: "BSD 2-Clause"
trust: project docs
made: build.py
---

import ConfigNode from "/src/components/ConfigNode.astro";
import ServerPropertiesYML from "/src/config/paper/server-properties.yml?raw";
import { parse } from "yaml";

:::note

The below page shows the settings and default values for the `server.properties` file.

Click on a property to learn more about it.

:::

<ConfigNode data={parse(ServerPropertiesYML)} lang="properties" />

