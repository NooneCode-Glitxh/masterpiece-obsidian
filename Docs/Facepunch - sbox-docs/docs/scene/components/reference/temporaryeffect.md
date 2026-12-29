---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/scene/components/reference/temporaryeffect.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# TemporaryEffect

This component is generally added to Prefabs that contain ParticleEffects and Sounds. It will automatically delete the GameObject after the particles are all gone and the sounds are done.


This uses the [ITemporaryEffect](/scene/components/component-interfaces/itemporaryeffect.md) to see if all of the child effects are done. When they are, it will delete itself. You can implement the [ITemporaryEffect](/scene/components/component-interfaces/itemporaryeffect.md) interface on your own components to become compatible.
