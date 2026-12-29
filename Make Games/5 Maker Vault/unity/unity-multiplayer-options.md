---
description: 'Choosing a Unity multiplayer stack in 2026: Netcode for GameObjects vs Netcode for Entities vs Fish-Net vs Mirror vs Photon Fusion, plus Unity Gaming Services Relay/Lobby/Distributed Authority and Photon prices checked 2026-12-03. Read before adding online play to a Unity game.'
tags: [unity, multiplayer, netcode]
updated: 2026-12-03
---
# Unity multiplayer options

Netcode theory (authority, ticks, interpolation) lives in [[small-multiplayer-netcode]]; this note is about picking and costing the Unity stack. Prices change; every number is dated 2026-12-03.

## Recommendations
- **Decide the authority model first.** Casino/card games: server owns RNG and deck, clients send intents ([[small-multiplayer-netcode]]). Both Unity's own advice and the netcode blog ask: server vs client authoritative, player/object count, competitiveness, how much transport control and maintenance you can carry. [doc]
- For a **turn-based or co-op card game** (if it goes online): any of Netcode for GameObjects (NGO), Mirror or Fish-Net works; prediction machinery is not needed. Default pick: **NGO + Relay** (first-party, free tier, no dedicated server) unless a feature gap shows up. [opinion from Unity guidance + costs]
- Do not choose Fusion or Netcode for Entities for a slow game; Entities is aimed at fast competitive action with prediction and lag compensation. [doc]
- A **dedicated server** for a casino-with-money-like game is a security decision, not a convenience (see [[reward-schedules-and-gambling-ethics]] for the ethics side).

## How-to / examples
| Option | What it is | Fit | Cost / limit (verified 2026-12-03 unless noted) |
|---|---|---|---|
| **Netcode for GameObjects** | Unity's official package; syncs GameObjects, client- or server-authoritative | casual and co-op; Unity says it pairs with Relay for playtests without hosting [doc] | package free; Relay below |
| **Netcode for Entities** | ECS-based; prediction, interpolation, lag compensation | fast competitive action [doc] | needs ECS/DOTS skills |
| **Mirror** | open-source successor to UNET; long-lived community | 2-16 player games, speed of dev over bandwidth tuning (one team's opinion) [opinion, forum] | license/price [unverified, not checked] |
| **Fish-Net** | open-source, feature-rich; a forum post says free with no CCU limit [doc, old thread, re-check] | strong community reviews of its feature set | Pro tier/price [unverified] |
| **Photon Fusion** | commercial, managed cloud, server-authoritative or shared-mode | managed hosting without running servers | Free 20 CCU dev-only; free 100 CCU for launch (one game app, ~0.3 TB/month, ~40k MAU); $95 one-time 100 CCU (12 months); $125/month 500 CCU; $250/month 1,000 CCU; extra traffic $0.05/GB US/EU [doc: photonengine.com/fusion/pricing] |

**Unity Gaming Services (UGS), pricing page 2026-12-03 [doc]:**
- **Relay:** first 50 average monthly CCU free (about 2.16M connectivity minutes); $0.16 per extra average CCU; bandwidth 3 GiB per CCU free, capped at 150 GiB/month; $0.09/GiB US+EU, $0.16/GiB Asia+Australia. (Regional pages elsewhere show a flat 100 GiB egress instead: [conflict], use the English page.)
- **Lobby:** 10 GiB/month per regional group free, then same per-GiB rates.
- **Distributed Authority:** up to 6,000 connectivity hours and 100 GiB egress free/month; then $0.001 per connectivity hour.
- **Vivox voice/text:** free to 5,000 PCU; Friends free to 50,000 active users/month.
- Search summaries also mention an $800 Multiplay Hosting credit for six months; not confirmed on the page fetched.

**Minimal NGO + Relay loop (sketch, API names from NGO/UGS docs not re-fetched):**
1. Sign in with Authentication (anonymous). 2. Host: create Relay allocation, join code. 3. Client: join with the code. 4. `NetworkManager.StartHost()` / `StartClient()` with the Unity Transport relay data. 5. Server-side `[Rpc(SendTo.Server)]` for intents; `NetworkVariable` for synced state. [map: verify against the installed package version]

## Gotchas
- **Relay is a pipe, not authority.** Relay hosts relay traffic for a player-hosted game; the host player is the server and can cheat. Fine for friends, wrong for money/leaderboards.
- Third-party benchmark (StinkySteak/unity-netcode-benchmark: Fusion 1/2, Netick, Fish-Net, Mirror, NGO, Mirage) measured bandwidth and server CPU on Unity 2021.3, Mono, Built-In RP, Windows; the author says settings are default, not best, and Fusion cannot be redistributed in the repo. CPU report marked discontinued (Mar 2024). Use as a rough guide, not a verdict. [doc]
- Unity's 2020 netcode study data is old; Unity says to evaluate yourself. [doc]
- Model CCU costs before launch; Photon bills regional peaks summed, bursts billed next invoice, and capped 48 h after the first burst if not upgraded. [doc]
- WebGL builds cannot open raw sockets (browser limit); online WebGL needs WebSocket transport. See [[unity-build-and-ship]].
- A Godot `@rpc` model has no Unity built-in twin: [[godot-to-unity-map]].

## Related
- [[small-multiplayer-netcode]] — authority, tick rates, interpolation
- [[godot-to-unity-map]] — `@rpc` vs Unity netcode
- [[unity-build-and-ship]] — WebGL network limits and Steam
- [[unity-licensing-and-fees]] — non-network Unity costs

## Sources (checked 2026-12-03)
- https://unity.com/products/gaming-services/pricing (Relay, Lobby, Distributed Authority, Vivox)
- https://www.photonengine.com/fusion/pricing
- https://unity.com/blog/games/how-to-choose-the-right-netcode-for-your-game
- https://github.com/StinkySteak/unity-netcode-benchmark
- https://discussions.unity.com/t/so-what-is-the-difference-between-netcode-for-gameobjects-mirror-and-fishnet-which-one-is-better-for-fast-co-op/1678432 and https://dev.to/oceanviewgames/cross-platform-multiplayer-networking-in-unity-fishnet-mirror-and-photon-compared-3m36 (opinions, via search summary)
