---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/visualization/particles/_index.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

The Open Particle System is the Open 3D Engine's default particle simulation solution.

It features a full in-editor particle designer UI, as well as Components to trigger the emission of particles.

## Basic Usage

* Design your special effect using the built-in Particle Editor UI and save it as a Particle Asset.
* Create a Particle component on an Entity in the world.
* Assign your Particle Asset to the "Asset" field of the particle component.

  ![Particle Component Image](/images/user-guide/visualization/particles/particle-component.png)
* Set via the **AutoPlay** field in the component to play it automatically, or use the particle EBus messages
  to programatically start/stop the particle instance via C++, Script Canvas, or Lua.

| Topic | Description |
| - | - |
| [Particle Editor](particle-editor) | Working with the Particle Editor to create new Particle Assets |
| [Particle Component](particle-component) | Using Particle Assets in the world on entities |
