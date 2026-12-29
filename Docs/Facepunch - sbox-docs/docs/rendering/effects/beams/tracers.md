---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/rendering/effects/beams/tracers.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Tracers

The BeamEffect can be used to easily make tracers. To do this, you'd simply:


* Set Beam LifeTime to 0.1
* Add Feature > Travel
* Set Travel Lerp between 0 and 1


You're done! You should now have a tracer that travels from the BeamEffect's GameObject position, to the TargetPosition in 0.1 seconds.
