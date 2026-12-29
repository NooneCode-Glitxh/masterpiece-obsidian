---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/react/examples/physics.mdx"
licence: "MIT"
trust: project docs
made: build.py
---

import { CodeExample } from '@site/src/components/playcanvas-react/CodeExample';
import PhysicsExample from '@site/src/components/playcanvas-react/examples/PhysicsExample';
import PhysicsExampleSource from '!!raw-loader!@site/src/components/playcanvas-react/examples/PhysicsExample.jsx';

Move the pointer through the scene to disturb a cluster of rigid bodies in zero gravity.

<CodeExample
  label="Zero-gravity rigid bodies"
  filename="PhysicsExample.jsx"
  code={PhysicsExampleSource}
  showControls={false}
  showDemo
>
  <PhysicsExample />
</CodeExample>
