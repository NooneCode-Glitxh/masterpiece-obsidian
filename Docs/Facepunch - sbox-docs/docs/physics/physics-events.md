---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/physics/physics-events.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# IScenePhysicsEvents

This interface allows you to wrap logic around the physics step. This can be useful when you have an object, or a system, that works closely with the physics system.


```csharp
public interface IScenePhysicsEvents : ISceneEvent<IScenePhysicsEvents>
{
	/// <summary>
	/// Called before the physics step is run. This is called pretty much
	/// right after FixedUpdate.
	/// </summary>
	void PrePhysicsStep() { }

	/// <summary>
	/// Called after the physics step is run
	/// </summary>
	void PostPhysicsStep() { }
}
```
