---
type: guide
from: "BabylonJS/Documentation"
source: "https://github.com/BabylonJS/Documentation/blob/HEAD/content/toolsAndResources/flowGraphEditor/babylonBrosTutorial/publish.md"
licence: "Apache 2.0"
trust: project docs
made: build.py
---

## Goal

Turn the finished graph into something a scene can run by saving it to a snippet and loading it at runtime.

## Save To The Snippet Server

In the editor, save to the snippet server. You get an ID back; the final tutorial graph is `#HUA46E`. To preview it against the level, load scene `P41T6E#2` in the editor's preview panel.

![The complete Babylon Bros graph in the editor, ready to save to the snippet server](/img/tools/flowGraphEditor/tutorial/editorOverview.webp)

## Load It From A Scene

In your scene code, parse the coordinator from the snippet and start it:

```javascript
const coordinator = await BABYLON.ParseFlowGraphCoordinatorFromSnippetAsync("HUA46E", { scene });
coordinator.start();
```

Because the scene does nothing on its own, this single graph is what brings it to life - movement, jumping, coins, springs, enemies, and the win condition all come from the flow graph.

## See It Together

The full demo is the complete scene plus the graph:

<Playground id="#P41T6E#1" title="Babylon Bros - Finished" description="The finished Babylon Bros platformer: a still scene brought to life entirely by a Flow Graph loaded from a snippet." category="Flow Graph"/>

## Where To Go Next

- Reopen any step in the editor and experiment: change jump force, coin scoring, or enemy behavior.
- Save your edits to the snippet server, then reload them to compare against `#HUA46E`.
- Revisit the [block families](/toolsAndResources/flowGraphEditor/supportedBlockFamilies) for capabilities this tutorial did not use.
