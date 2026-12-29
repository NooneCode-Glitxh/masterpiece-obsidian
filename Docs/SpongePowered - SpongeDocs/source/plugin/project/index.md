---
type: guide
from: "SpongePowered/SpongeDocs"
source: "https://github.com/SpongePowered/SpongeDocs/blob/HEAD/source/plugin/project/index.rst"
licence: "CC BY-SA 4.0"
trust: project docs
made: build.py
---
=======================
# Setting Up Your Project
Before you can start developing your Sponge plugin, you need to set up the SpongeAPI dependency in your project. If
you're already experienced with your build system, below is the Maven dependency you need to add. Otherwise, there is a
more detailed explanation at the `Gradle` and `Maven` page.

# SpongeAPI dependency
### Maven repository
==== =======================================
Name ``sponge``
URL  ``https://repo.spongepowered.org/repository/maven-public/``
==== =======================================

### Maven dependency
============= ============================================================================
Group ID      ``org.spongepowered``
Artifact ID   ``spongeapi``
Version       For example: ``8.0.0`` (stable), or ``8.1.0-SNAPSHOT`` (dev build, unstable)
============= ============================================================================

# Setting Up Your Project
.. toctree::
    :maxdepth: 2
    :titlesonly:

    gradle
    maven
    version-numbers
