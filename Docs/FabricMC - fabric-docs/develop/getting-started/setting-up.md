---
type: guide
from: "FabricMC/fabric-docs"
source: "https://github.com/FabricMC/fabric-docs/blob/HEAD/develop/getting-started/setting-up.md"
licence: "CC BY-NC-SA 4.0, not for sale"
trust: project docs
made: build.py
---

## Install JDK 25 {#install-jdk-21}

To develop mods for Minecraft 26.1, you will need JDK 25.

If you need help installing Java, you can refer to the [Java installation guides](../../players/installing-java/).

## Set Up Your IDE {#set-up-your-ide}

To start developing mods with Fabric, you will need to set up a development environment using IntelliJ IDEA (recommended), or alternatively Visual Studio Code.

<ChoiceComponent :choices="[
  {
    name: 'IntelliJ IDEA',
    href: './intellij-idea/setting-up',
    icon: 'simple-icons:intellijidea',
    color: '#FE2857',
  },
  {
    name: 'Visual Studio Code',
    href: './vscode/setting-up',
    icon: 'simple-icons:visualstudiocode',
    color: '#007ACC',
  },
]" />
