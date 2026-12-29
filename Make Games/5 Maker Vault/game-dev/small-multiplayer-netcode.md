---
description: 'Netcode basics for small games: authoritative server, tick and send rates, snapshot interpolation delay, client prediction + reconciliation, lag compensation, Godot @rpc rules, ws (Node) specifics. Read before building or reviewing any multiplayer feature (a browser party game, a Godot co-op game).'
tags: [game-dev, multiplayer, godot, node]
updated: 2026-12-03
---
# Small-game multiplayer netcode

## Recommendations
- **Server is authoritative.** Clients send *inputs/intents*, never results (positions, damage, cards drawn, timers, cooldowns). Server validates, simulates, broadcasts state. For a casino/card game the server owns the RNG and the deck; clients only render.
- Fixed-step server sim (e.g. 20-30 Hz for slow games; 60 only if needed), decoupled from render and from send rate.
- Send **snapshots** (full or delta state) at 10-30 Hz; clients render *other* entities **in the past** by an interpolation delay, and predict only the local player.
- Turn-based / card games need none of the prediction machinery: send events (`card_played`, `state_hash`), animate locally, reconcile on server state. Add prediction only for twitchy real-time movement.
- Every message carries a sequence number or tick; discard older-than-latest state.
- Keep netcode in **one** module (Godot: the `NetworkManager` autoload is the only file touching RPC; Node: one `net.js`).
- Related: [[godot4-patterns]], [[game-feel]] (hide latency with same-frame local feedback).

## How-to / examples
**Fixed timestep with accumulator** (Gaffer, "Fix Your Timestep"):
```
frame = min(now - last, 0.25); accumulator += frame
while accumulator >= dt: previous = current; integrate(current, dt); accumulator -= dt
alpha = accumulator / dt; render(lerp(previous, current, alpha))
```
Clamp the frame time (0.25 s there) or the sim falls into the "spiral of death". Godot already does this: `_physics_process` at `Engine.physics_ticks_per_second` (60), capped by `max_physics_steps_per_frame` (8); docs recommend `physics_jitter_fix = 0` for networked games.

**Snapshot interpolation numbers (Gaffer "Snapshot Interpolation"):**
- Rule: the interpolation buffer must cover losing **two packets in a row**. Measured best delay at 2-5 % loss = **3x the send interval** (10 Hz = 300 ms). Same-loss delays quoted: 30 Hz about 150 ms, 60 Hz about 85 ms.
- Linear interpolation looks jittery at 10 Hz; Hermite (send velocity) fixes it. Use slerp for rotation. Extrapolation lowers delay but misbehaves with collisions.
- Bandwidth example: 900 cubes x 28 B = 25 KB/snapshot; 60 Hz = 11.6 Mbit/s vs 10 Hz = 2 Mbit/s. Send rate is the lever; compress before raising it.
- Gambetta's simple version: 10 Hz updates, render others 100 ms behind (one interval), lerp between the last two snapshots.
- Derived starting point for 20 Hz (50 ms interval): interpolation delay 100-150 ms (1-3 intervals). Tune on a lossy connection.

**Client-side prediction + server reconciliation (Gambetta):**
```
onInput(i): seq++; pending.push({seq, i}); send(seq, i); state = predict(state, i)
onServerState(auth, lastSeq): pending = pending.filter(p => p.seq > lastSeq)
                              state = auth; for (p of pending) state = predict(state, p.i)
```
Server stamps each state with `lastProcessedSeq` per player. Prediction function must be the same code on both sides (share the module).

**Lag compensation (shooters only):** client sends the shot with its timestamp; server rewinds hitboxes to that time from stored history, resolves the hit, applies it now. Cost: target can be hit shortly after reaching cover. Skip it in anything not hit-scan.

**Godot high-level multiplayer (verified):**
```gdscript
var peer := ENetMultiplayerPeer.new()
peer.create_server(PORT, MAX_CLIENTS)       # client: peer.create_client(ip, PORT)
multiplayer.multiplayer_peer = peer         # disconnect: = OfflineMultiplayerPeer.new()

@rpc("any_peer", "call_remote", "reliable")
func request_play(card_id: int) -> void:
	if not multiplayer.is_server(): return
	var who := multiplayer.get_remote_sender_id()
	# validate who + card_id against server state before applying
```
Default `@rpc` = `("authority", "call_remote", "reliable", 0)`; modes `"authority"|"any_peer"`, sync `"call_remote"|"call_local"`, transfer `"reliable"|"unreliable"|"unreliable_ordered"`, channel last. Server id = 1; `multiplayer.get_unique_id()`, `is_server()`, `get_remote_sender_id()`. ENet is UDP: forward UDP ports. Auth: `multiplayer.auth_callback` + `complete_auth()`. Use `unreliable` for repeated position-type data; `reliable` for game events.

**Node `ws` server skeleton (my sketch, not run):**
```js
const TICK_MS = 50;                       // 20 Hz sim + send
let tick = 0;
setInterval(() => {
  tick++;
  stepWorld(1 / 20);
  const snap = JSON.stringify({ t: tick, s: serialize() });
  for (const c of wss.clients) if (c.readyState === 1) c.send(snap);
}, TICK_MS);
// client: buffer snapshots; renderTime = serverNow - 100..150 ms; lerp between the two bracketing snapshots
```
`setInterval` drifts; for long sessions compute the next deadline from a start time instead of chaining fixed delays.

## Gotchas
- **WebSocket = TCP**: no packet is ever dropped, a lost packet stalls everything behind it (head-of-line blocking; inference from TCP semantics, Gaffer's article recommends UDP and skipping lost snapshots). Always apply only the newest snapshot after a stall and snap the interpolation clock forward instead of replaying a backlog. Prefer small snapshots; send deltas.
- ws: `perMessageDeflate` is **off by default on the server** and costs significant CPU/memory (README); leave off for small JSON frames. Detect dead sockets with the README heartbeat: ping every 30 s, `terminate()` clients that didn't pong since the last ping (not `close()`).
- Never trust `ws` client JSON: validate type/ranges and rate-limit per connection.
- Don't send results from the client "to save latency": server-authoritative with local cosmetic prediction is the pattern; mismatch is fixed by reconciliation.
- Sim step must not depend on frame time or `Date.now()` jitter; use fixed `dt` and tick counts.
- Godot: `@rpc` default `authority` rejects calls from clients; use `"any_peer"` only for input-request RPCs and validate every argument (docs: treat all client input as untrusted, avoid trusting client timers/cooldowns).
- Interpolating only between two snapshots with a too-short delay makes entities freeze then teleport when one packet is late; raise the delay before adding extrapolation.
- Don't raise tick rate to fix jitter; fix interpolation delay and bandwidth first.

## Related
- [[networking-and-security]] — server authority and remote validation on Roblox
- [[networking-payloads]] — packets and threading in Fabric mods
- [[responsiveness-and-latency]] — latency budgets that set interpolation delay
- [[math-numerical-gotchas-and-fixed-timestep]] — fixed-timestep loop the tick rate builds on
- [[unity-multiplayer-options]] — picking a Unity netcode stack
- [[gl-player-design]] — what the server owns in the player system

## Sources
- https://gafferongames.com/post/fix_your_timestep/
- https://gafferongames.com/post/snapshot_interpolation/
- https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html
- https://www.gabrielgambetta.com/entity-interpolation.html
- https://www.gabrielgambetta.com/lag-compensation.html
- https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html
- https://docs.godotengine.org/en/stable/classes/class_engine.html
- https://github.com/websockets/ws/blob/master/README.md
- Not readable: developer.valvesoftware.com Source Multiplayer Networking (HTTP 403), so no Source-engine `cl_interp`/tick numbers are included.
