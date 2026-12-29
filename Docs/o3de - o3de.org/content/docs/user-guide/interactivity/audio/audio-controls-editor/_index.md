---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/interactivity/audio/audio-controls-editor/_index.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

Your game communicates all actions, events, and parameters to the audio system with Audio Translation Layer (ATL) controls. These ATL controls are mapped to one or more controls inside your selected middleware (such as Wwise). With the **Audio Controls Editor**, you can create controls and make connections between the ATL controls and the middleware controls.

**To open the Audio Controls Editor**

* In O3DE Editor, choose **Tools**, **Other**, **Audio Controls Editor**.

The Audio Controls Editor has three areas:

1. [ATL Controls Pane](./atl-controls-pane) - Hierarchical view of controls that exist in your project. The displayed icon designates the type of control.

1. [Inspector Pane](./inspector-pane) - Properties for the control selected in the ATL Controls pane.

1. [Audio Engine Middleware Controls Pane](./middleware-pane) - Controls created in the audio middleware authoring application.

![Audio Controls Editor (ACE) panes: ATL Controls pane, Inspector pane, and Audio Engine Middleware Controls pane](/images/user-guide/audio/audio_controls_browser_main.png)
