---
type: guide
from: "FabricMC/fabric-docs"
source: "https://github.com/FabricMC/fabric-docs/blob/HEAD/develop/getting-started/intellij-idea/setting-up.md"
licence: "CC BY-NC-SA 4.0, not for sale"
trust: project docs
made: build.py
---

<!---->

::: info PREREQUISITES

Make sure you've [installed a JDK](../setting-up#install-jdk-21) first.

:::

## Installing IntelliJ IDEA {#installing-intellij-idea}

::: warning

IntelliJ IDEA 2025.3 or higher is required to mod 26.1.

:::

If you do not have IntelliJ IDEA installed, **or have a version prior to 2025.3**, you can download it from the [official website](https://www.jetbrains.com/idea/download/) - follow the installation steps for your operating system.

![IntelliJ IDEA Download Prompt](/assets/develop/getting-started/idea-download.png)

## Installing "Minecraft Development" Plugin {#installing-idea-plugins}

The Minecraft Development plugin provides support for modding with Fabric, and it is the most important plugin to install.

::: tip

Although this plugin isn't strictly necessary, it can make modding with Fabric much easier - you should consider installing it.

:::

You can install it by opening IntelliJ IDEA, and then navigating to **File** > **Settings** > **Plugins** > **Marketplace** tab, then search for `Minecraft Development` in the search bar, and click the **Install** button.

Alternatively, you can download it from the [plugin page](https://plugins.jetbrains.com/plugin/8327-minecraft-development) and then install it by navigating to **File** > **Settings** > **Plugins** > **Install Plugin From Disk**.

### About Creating a Project {#about-creating-a-project}

While it is possible to create a project using this plugin, this is not recommended because the templates are often out of date. Instead, consider following [Creating a Project](../creating-a-project) to use the Fabric Template Mod Generator.
