---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/components/reference/shape/shape-reference.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

Add the **Shape Reference** component to reference and re-use shape components in your **Open 3D Engine (O3DE)** level.

## Provider

[O3DE Core (LmbrCentral) Gem](/docs/user-guide/gems/reference/o3de-core)

## Sphere Shape properties

![Shape Reference component properties](/images/user-guide/components/reference/shape/shape-reference-component.png)

| Property | Description | Values | Default |
|-|-|-|-|
| **Shape Entity Id** | Selects an entity with a valid Shape component. | Entity Id | None |


## ReferenceShapeRequestBus

Use the following request functions with the `ReferenceShapeRequestBus` EBus interface to communicate with Shape Reference components in your game.

| Request Name | Description | Parameter | Return | Scriptable |
|-|-|-|-|-|
| `GetShapeEntityId` | Returns the value of **Shape Entity Id**. | None | Entity Id | Yes |
| `SetShapeEntityId` | Sets the value of **Shape Entity Id**. | Entity Id | None | Yes |
