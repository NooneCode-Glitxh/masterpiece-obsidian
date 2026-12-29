---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfabmultiplayermanager/events/partyunityonchatmessagereceived.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# OnChatMessageReceived

Occurs when a chat message is received.

## Arguments

### sender (object)

The class that raised the event.

### from (PlayFabPlayer)

The player the message was sent from.

### message (string)

The contents of the message.

### type (ChatMessageType)

A parameter that specifies the type of message.
