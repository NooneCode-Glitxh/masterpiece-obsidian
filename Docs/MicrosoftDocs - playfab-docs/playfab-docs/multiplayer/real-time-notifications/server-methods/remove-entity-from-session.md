---
type: guide
from: "MicrosoftDocs/playfab-docs"
source: "https://github.com/MicrosoftDocs/playfab-docs/blob/HEAD/playfab-docs/multiplayer/real-time-notifications/server-methods/remove-entity-from-session.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# RemoveEntityFromSession

> [!NOTE]
> Using Lobby, Matchmaking, and real-time notifications directly with REST and
> SignalR APIs is significantly more complex than using client SDKs such as the
> [Lobby C++
> SDK](../../lobby/playfabmultiplayerreference-cpp/pflobby/pflobby_members.md)
> and [Matchmaking C++
> SDK](../../lobby/playfabmultiplayerreference-cpp/pfmatchmaking/pfmatchmaking_members.md),
> and should only be done if the SDKs don't meet your needs.

Remove an additional entity that was added to the session with
[AddEntityToSession](add-entity-to-session.md).

```text
SharedSessionResponse RemoveEntityFromSession(SharedSessionRequest request)
```

> [!TIP]
> This is a SignalR server method. See [documentation on calling server
> methods](/aspnet/core/signalr/dotnet-client#call-hub-methods-from-client)
> from a SignalR client.

## Parameters

[**`SharedSessionRequest`**](../types/shared-session-request.md)

## Return value

[**`SharedSessionResponse`**](../types/shared-session-response.md)

## See also

- Server method [AddEntityToSession](add-entity-to-session.md)
- [Real-time notifications SignalR Hub](../signalr-hub.md)
- [Real-time notifications for Lobby and Matchmaking APIs](../overview.md)
