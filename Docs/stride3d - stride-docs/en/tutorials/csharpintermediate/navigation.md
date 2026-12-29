---
type: guide
from: "stride3d/stride-docs"
source: "https://github.com/stride3d/stride-docs/blob/HEAD/en/tutorials/csharpintermediate/navigation.md"
licence: "MIT"
trust: project docs
made: build.py
---
# Navigation

This C# Intermediate tutorial covers the basics of the navigation system in Stride.

## Explanation

In our world we can have so called 'navigation meshes'. These are meshes that are generated around your level geometry. The navigation mesh is used to calculate the quickest path to a destination.

We learn about the editors Navigation mesh settings, navigation bounding boxes and in code we learn how to move an object to a destination using the Navigation component that comes with the Stride engine.

> [!Video https://www.youtube.com/embed/_r7RAM-3neY]

## Code
[!code-csharp[NavigateCharacter](../../../../stride/samples/Tutorials/CSharpIntermediate/CSharpIntermediate/CSharpIntermediate.Game/11_Navigation/NavigateCharacter.cs)]
