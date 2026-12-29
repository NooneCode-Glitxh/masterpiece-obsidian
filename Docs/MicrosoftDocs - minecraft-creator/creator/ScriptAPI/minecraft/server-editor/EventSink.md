---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/EventSink.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# EventSink Interface

 An event that can be subscribed to. You can use the token, returned from the subscribe method, to clean up handlers.

## Methods
- [subscribe](#subscribe)

### **subscribe**
`
subscribe(handler: EventHandler<T>): IEventToken
`

Subscribes an event handler to a particular subscription.

#### **Parameters**
- **handler**: *EventHandler<T>*
  
  Handler function to subscribe with.

**Returns** *IEventToken* - An event handler subscription token that can be used to unsubscribe and clean-up handlers.
