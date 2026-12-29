---
type: guide
from: "OpenMW/openmw"
source: "https://github.com/OpenMW/openmw/blob/HEAD/docs/source/reference/lua-scripting/index_aipackages.rst"
licence: "GPL 3.0"
trust: project docs
made: build.py
---
# AI packages
.. include:: version.rst

.. toctree::
    :hidden:
    :glob:

    ai/*

## Starting an AI package
There are two ways to start AI package:

.. code-block:: Lua

    -- from local script add package to self
    local AI = require('openmw.interfaces').AI
    AI.startPackage(options)

    -- via event to any actor
    actor:sendEvent('StartAIPackage', options)
