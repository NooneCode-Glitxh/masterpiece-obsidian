---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/real-time-notifications/client-methods/receive-message.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# ReceiveMessage

> [!NOTE]
> Using Lobby, Matchmaking, and real-time notifications directly with REST and
> SignalR APIs is significantly more complex than using client SDKs such as the
> [Lobby C++
> SDK](../../lobby/playfabmultiplayerreference-cpp/pflobby/pflobby_members.md)
> and [Matchmaking C++
> SDK](../../lobby/playfabmultiplayerreference-cpp/pfmatchmaking/pfmatchmaking_members.md),
> and should only be done if the SDKs don't meet your needs.

Receives messages from [real-time notifications
subscriptions](../subscribing-to-resources.md).

```text
ReceiveMessage(Message message)
```

> [!TIP]
> This is a SignalR client method. See [documentation on exposing client
> methods](/aspnet/core/signalr/dotnet-client#call-client-methods-from-hub)
> in a SignalR client, which will be invoked by the server.

## Parameters

[**`Message`**](../types/message.md)

## See also

- Type [Message](../types/message.md)
- Client method
  [ReceiveSubscriptionChangeMessage](receive-subscription-change-message.md)
- [Real-time notifications SignalR Hub](../signalr-hub.md)
- [Real-time notifications for Lobby and Matchmaking APIs](../overview.md)
