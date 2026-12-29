---
type: guide
from: "space-wizards/docs"
source: "https://github.com/space-wizards/docs/blob/HEAD/src/en/robust-toolbox/asset-packaging.md"
licence: "MPL 2.0"
trust: project docs
made: build.py
---
# Asset Packaging

## Asset Graphs

For parallel processing of game files during packaging, Robust has an "asset graph" system that provides a flexible way to process assets. 

The system is well-documented in doc comments on the relevant classes. Start by looking at `Robust.Packaging.AssetProcessing.AssetPass` and surrounding classes.
