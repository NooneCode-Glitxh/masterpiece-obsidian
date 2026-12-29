---
type: guide
from: "playcanvas/developer-site"
source: "https://github.com/playcanvas/developer-site/blob/HEAD/docs/user-manual/react/examples/model-viewer.mdx"
licence: "MIT"
trust: project docs
made: build.py
---

import { CodeExample } from '@site/src/components/playcanvas-react/CodeExample';
import ModelViewerExample from '@site/src/components/playcanvas-react/examples/ModelViewerExample';
import ModelViewerExampleSource from '!!raw-loader!@site/src/components/playcanvas-react/examples/ModelViewerExample.jsx';

A simple glb model viewer with environment lighting, a shadow catcher and auto-rotating orbit controls. Drag to orbit the camera around the model.

<CodeExample
  label="Model viewer"
  filename="ModelViewerExample.jsx"
  code={ModelViewerExampleSource}
  showControls={false}
  showDemo
>
  <ModelViewerExample />
</CodeExample>
