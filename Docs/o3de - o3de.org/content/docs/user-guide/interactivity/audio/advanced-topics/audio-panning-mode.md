---
type: guide
from: "o3de/o3de.org"
source: "https://github.com/o3de/o3de.org/blob/HEAD/content/docs/user-guide/interactivity/audio/advanced-topics/audio-panning-mode.md"
licence: "Apache 2.0 / CC BY 4.0"
trust: project docs
made: build.py
---

Two common speaker panning modes can be set in the engine: Speakers and Headphones.

Setting the panning mode to Speakers will set the front L/R panning to be 60 degrees apart.

Setting the panning mode to Headphones will set the front L/R panning to be 180 degrees apart.

These panning angles will change the output mix to work better with the physical arrangement of speakers around the real listener.

To set the speaker panning mode, send a request in C++ to the audio system.

## C++ Example: Request Set Panning Mode

```cpp
if (auto audioSystem = AZ::Interface<Audio::IAudioSystem>::Get();
    audioSystem != nullptr)
{
    Audio::SystemRequest::SetPanningMode setPanMode;
    setPanMode.m_panningMode = Audio::PanningMode::Headphones; // or PanningMode::Speakers

    audioSystem->PushRequest(AZStd::move(setPanMode));
}
```
