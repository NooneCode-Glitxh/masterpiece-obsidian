---
type: guide
from: "stride3d/stride-docs"
source: "https://github.com/stride3d/stride-docs/blob/HEAD/en/manual/graphics/post-effects/outline.md"
licence: "MIT"
trust: project docs
made: build.py
---
# Outline

<span class="badge text-bg-primary">Intermediate</span>
<span class="badge text-bg-success">Artist</span>

The **outline** effect applies a cartoon-like outline around 3d models rendered in the scene.

![media/outline-effect-1.png](media/outline-effect-1.png) 

Outline is applied before anti-aliasing.

## Properties

![media/outline-effect-2.png](media/outline-effect-2.png) 

| Property       		| Description 
| --------------------- | ---- 
| Normal Weight  		| Weight applied to the normal buffer.    
| Depth Weight   		| Weight applied to the depth buffer.
| Normal Near Cutoff  	| Distance from the camera in which outlines are no longer rendered.

## See also

* [Anti-aliasing](anti-aliasing.md)
* [Fog](fog.md)
* [Outline](outline.md)
* [Bloom](bloom.md)
* [Bright filter](bright-filter.md)
* [Color transforms](color-transforms/index.md)
* [Depth of field](depth-of-field.md)
* [Lens flare](lens-flare.md)
* [Light streaks](light-streaks.md)
* [Local reflections](local-reflections.md)
