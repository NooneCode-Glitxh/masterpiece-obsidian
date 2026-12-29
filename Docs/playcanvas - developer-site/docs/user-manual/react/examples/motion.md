---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/react/examples/motion.mdx"
licence: "MIT"
trust: project docs
made: build.py
---

import { CodeExample } from '@site/src/components/playcanvas-react/CodeExample';
import MotionExample from '@site/src/components/playcanvas-react/examples/MotionExample';
import MotionExampleSource from '!!raw-loader!@site/src/components/playcanvas-react/examples/MotionExample.jsx';

Hover over the capsule to see entities and lights animate with springs from the [Motion](https://motion.dev/) animation library. Motion values drive each entity's position, rotation and scale, while a script applies animated intensities to the lights.

<CodeExample
  label="Animating with Motion"
  filename="MotionExample.jsx"
  code={MotionExampleSource}
  showControls={false}
  showDemo
>
  <MotionExample />
</CodeExample>
