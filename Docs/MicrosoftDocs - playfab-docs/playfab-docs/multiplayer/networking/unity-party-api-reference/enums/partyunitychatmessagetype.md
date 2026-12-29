---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/enums/partyunitychatmessagetype.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ChatMessageType

The type of a chat message.

## Syntax

```csharp
public enum ChatMessageType
{
    Text,
    SpeechToText,
    TextToSpeech
}
```

## Constants

| **Constant** | **Description** |
| --- | --- |
| **Text** | The standard type of text chat message. |
| **SpeechToText** | A chat message that was transcribed into text, using speech-to-text technology. |
| **TextToSpeech** | An audio chat message that was synthesized, using text-to-speech technology. |
