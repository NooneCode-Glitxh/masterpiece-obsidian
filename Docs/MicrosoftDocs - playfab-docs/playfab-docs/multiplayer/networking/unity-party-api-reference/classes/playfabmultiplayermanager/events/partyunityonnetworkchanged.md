---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/networking/unity-party-api-reference/classes/playfabmultiplayermanager/events/partyunityonnetworkchanged.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# OnNetworkChanged

Occurs when the Network changes. When this event fires you must move all the players to the new network, specified in the newNetworkID so the players can continue to communicate.

## Arguments

### sender (object)

The class that raised the event.

### newNetworkId (string)

The identifier for the new network.