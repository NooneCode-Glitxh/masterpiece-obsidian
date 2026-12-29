---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/server-editor/BedrockEventSubscriptionCache.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# BedrockEventSubscriptionCache Class

A cache for bedrock event subscriptions. Stores off a subscription by event key, and upon teardown unregisters all subscriptions.

## Methods
- [constructor](#(constructor))
- [subscribeToBedrockEvent](#subscribetobedrockevent)
- [teardown](#teardown)

### **constructor**
`
new BedrockEventSubscriptionCache(mEvents: minecraftserver.WorldAfterEvents)
`

Constructs a new instance of the `BedrockEventSubscriptionCache` class

#### **Parameters**
- **mEvents**: *minecraftserver.WorldAfterEvents*

**Returns** *BedrockEventSubscriptionCache*

### **subscribeToBedrockEvent**
`
subscribeToBedrockEvent(event: T, params: Parameters<minecraftserver.WorldAfterEvents[T]['subscribe']>): ReturnType<minecraftserver.WorldAfterEvents[T]['subscribe']>
`

Subcribes to a bedrock event using the key of the desired event. When subscribed, the event handler is both returned, but also cached internally for unsubscription. This means the caller of the subscription does not need to worry about unsubscription since the cache will automatically unsubscribe handlers on overall teardown.

#### **Parameters**
- **event**: *T*
  
  The event on the bedrock APIs to which to subscribe
- **params**: *Parameters<minecraftserver.WorldAfterEvents[T]['subscribe']>*
  
  The parameters to the subscription method for the event. Auto complete will display this for you

**Returns** *ReturnType<minecraftserver.WorldAfterEvents[T]['subscribe']>*

### **teardown**
`
teardown(): void
`

Cleans up the set of internal registrations and subscriptions.

**Returns** *void*
