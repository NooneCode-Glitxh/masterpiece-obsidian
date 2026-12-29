---
description: 'Engine-independent design of the player system: controller, stats, health, damage, abilities, respawn and camera, with data shapes, feel numbers, pitfalls and a checklist. Read before designing or reviewing how the player moves, takes damage, dies and comes back.'
tags: [game-logic, player, design, controller, health, respawn, camera]
updated: 2026-12-03
---
# Player system: design

Engine recipes are in [[gl-player-by-engine]]. This note is the "what and why".

## Recommendations
- Priorities: input must feel instant, then state restores exactly, then fewest moving parts. A controller that adds latency to look smooth loses to one that responds on the first frame.
- Server-authoritative multiplayer: the server owns health, damage, cooldowns and respawn. The client owns only its own movement feel and camera (see Data shapes).
- Roblox is mass-produced: the character, camera and respawn are the engine defaults plus one shared kit. Heavy custom controllers are for the one or two games that sell on movement. Outside Roblox the full bar applies (a Godot to Unity port wants a first-person controller that is identical on both engines).

## What the system is responsible for
Turning intent (from [[gl-input-design]]) into a body in the world, keeping that body's numbers (health, stamina, speed), deciding when it dies and when it returns. Sub-parts:
1. **Controller**: ground and air movement, jump, collision response. Kinematic (you move it, physics resolves collisions) beats a physics-driven body for predictability.
2. **Stats**: base values plus modifiers. Keep `base` and a list of `modifiers`; derive `current`. Never mutate the base from a buff (the buff then cannot be removed cleanly).
3. **Health and damage**: one `applyDamage(target, amount, source, tags)` entry point; every weapon, hazard and fall goes through it so resistances, invulnerability frames and kill credit live in one place.
4. **Abilities**: data (cooldown, cost, cast time, effect id) plus a tiny state machine (ready, casting, cooldown). Effects stay separate from the cast trigger so the same ability serves player and [[gl-npc-design]].
5. **Respawn**: a state, not an event: dead, waiting, spawning, protected, alive. Each has a timeout.
6. **Camera**: see [[gl-visual-design]] for shake and feel; here it is only the view rig and its rules.

## Data shapes
```
PlayerState { id, health, maxHealth, stats{base,mods}, abilities[{id, readyAt}],
              status[{id, expiresAt, stacks}], lifeState, spawnPoint, lastDamagedBy }
```
- Store absolute timestamps (`readyAt`, `expiresAt`) not countdowns; they survive pauses, rejoins and replication without per-frame writes.
- Client vs server: server holds the whole struct. The client holds a replicated read-only copy for UI plus local prediction of its own movement. Never trust a client-sent health, damage or cooldown. Details in [[small-multiplayer-netcode]].
- Persist only what must survive a session (progression, loadout). Health, position and status effects are runtime. Save format and timing: [[gl-save-and-load-design]].

## Feel rules
- Input to visible response inside one frame; do not wait for the network to start your own movement (client-side prediction; server corrects).
- Coyote time and jump buffering, with ranges in [[gl-input-design]]: a forgiving window is the single cheapest feel upgrade for platforming.
- Variable jump height (release early to cut upward speed) and a faster fall than rise make jumps feel snappy. [rule] gravity on the way down 1.5x to 2x the way up is a safe starting range; tune by eye.
- Acceleration and deceleration: instant start looks twitchy for large characters and right for tight shooters; pick per game and keep the same on every platform.
- Damage must be legible: a flash, a sound and a number or bar movement on the same frame. See [[gl-visual-design]] for hit feedback and [[gl-audio-design]] for the cue.
- Respawn fast. [rule] Under 5 seconds for repeatable deaths; longer only when death is a real cost (horror, round games where you spectate). Always show who or what killed you.
- Spawn protection: short (1 to 3 s, [rule]) and visibly shown, ended early by the player attacking.

## Gotchas
- Health drift: two systems both writing health (a regen script and a damage script) race. One writer, others submit requests.
- Death fired twice (two hits in one frame) grants double rewards or double respawns. Guard on `lifeState`, not on `health <= 0`.
- Frame-rate dependent movement: multiply by delta time or move in the fixed step. See [[math-numerical-gotchas-and-fixed-timestep]].
- Fall damage from teleports and spawns: ignore it for a few frames after any forced move.
- Respawn spawns the player inside a trap or enemy: pick spawn points by safety score (distance to enemies, line of sight), not round robin.
- Camera clipping through walls and camera collision fighting the controller: separate the camera rig from the body and cast from the pivot.
- Ability cooldowns stored client-side get spoofed. Server stores `readyAt`.

## How it plugs into other systems
- Input: [[gl-input-design]] supplies actions; the controller never reads raw keys.
- NPC: enemies deal damage through the same entry point and perceive the player via its public position and noise level ([[gl-npc-design]]).
- World: spawn points, kill volumes and checkpoints are world data ([[gl-world-design]]).
- Economy and inventory: rewards on kill and equipped items feed stats ([[gl-economy-design]], [[gl-inventory-and-storage-design]]).
- Core: events like `PlayerDied` go on the shared event bus ([[gl-system-and-core-design]]).

## Checklist
- [ ] Single damage entry point and single health writer
- [ ] Server owns health, cooldowns, respawn; client predicts only movement
- [ ] Coyote time and jump buffer present where jumping matters
- [ ] Delta-time or fixed-step movement verified at 30 and 144 fps
- [ ] Respawn is a state machine with timeouts and spawn safety
- [ ] Hit, death and respawn each have visual and audio feedback
- [ ] Stats are base plus removable modifiers

## Related
- [[gl-player-by-engine]] — Roblox, Godot 4 and Unity 6 implementation
- [[gl-input-design]] — what feeds the controller
- [[gl-visual-design]] — camera feel and hit feedback
- [[game-feel]] — vault note on feel principles
- [[genre-platformer]] — platformer-specific movement tuning
- [[genre-shooter]] — shooter movement and damage model
- [[rbx-combat-and-hitboxes]] — server-validated damage and hitboxes
- [[rbx-character-and-camera]] — sprint, stamina and camera on Roblox

## Sources
- GMTK and Game Programming Patterns (State chapter, gameprogrammingpatterns.com/state.html) for the state machine shape. Numbers tagged [rule] are judgment calls, not measured values.
