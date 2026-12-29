---
description: 'How to build the player system (character, health, damage, respawn, camera) in Roblox Luau, Godot 4 GDScript and Unity 6 C#, with API names, code sketches, gotchas and what is shared kit versus per-game in Roblox. Read when implementing or porting the player.'
tags: [game-logic, player, by-engine, roblox, godot, unity]
updated: 2026-12-03
---
# Player system: by engine

Design and rules first: [[gl-player-design]]. Input side: [[gl-input-by-engine]].

### Roblox
**Shared kit** (see [[rbx-reusable-game-kit]]): server `Damage.apply(humanoid, amount, source)`, a respawn handler, a health-bar UI slot, a camera preset module. **Per game:** WalkSpeed/JumpHeight numbers, custom abilities, spawn layout, camera style. **Quality floor:** server owns health; one damage function; death cannot fire twice; respawn works every time, including after rejoin. Do not ship a custom controller unless movement is the game.

Key APIs (verified against the Humanoid reference): `Humanoid.Health`, `MaxHealth`, `TakeDamage(amount)`, `Died`, `HealthChanged`, `WalkSpeed`, `JumpHeight` / `JumpPower` (`UseJumpPower` picks which), `HipHeight`, `BreakJointsOnDeath`, `StateChanged`. `Players.RespawnTime`, `Player.CharacterAdded`, `Player:LoadCharacter()` (from memory, unverified here). Camera: `workspace.CurrentCamera`, `CameraType`, `CameraSubject`.
```lua
--!strict
-- Server: single damage entry. Guards double death.
local function applyDamage(hum: Humanoid, amount: number, source: Player?)
	if hum.Health <= 0 then return end
	if hum:GetAttribute("Invuln") then return end
	hum:TakeDamage(amount)  -- note: ForceField makes TakeDamage a no-op (unverified)
	if hum.Health <= 0 then
		hum:SetAttribute("KilledBy", source and source.UserId or 0)
	end
end
```
Gotchas: `Humanoid.Health` is not replicated from client writes, so exploiters cannot heal themselves but can fake local visuals; always apply on the server. Set movement speeds from the server for sprint and slows, read by the client controller. Full character and camera detail: [[rbx-character-and-camera]]; combat hit logic: [[rbx-combat-and-hitboxes]]; trust rules: [[networking-and-security]].

### Godot 4
Nodes: `CharacterBody3D` (or `CharacterBody2D`) with `move_and_slide()`, `velocity`, `is_on_floor()`; `Camera3D` on a pivot `Node3D` with `SpringArm3D` for third person; `Area3D`/hurtbox for damage; `Timer` or `Time.get_ticks_msec()` for timers.
```gdscript
extends CharacterBody3D
@export var speed := 6.0
@export var jump_v := 7.0
@export var gravity_up := 20.0
@export var gravity_down := 32.0
const COYOTE := 0.1  # seconds, tune
var _coyote := 0.0

func _physics_process(delta: float) -> void:
	_coyote = COYOTE if is_on_floor() else maxf(_coyote - delta, 0.0)
	var g := gravity_up if velocity.y > 0.0 else gravity_down
	if not is_on_floor(): velocity.y -= g * delta
	if Input.is_action_just_pressed("jump") and _coyote > 0.0:
		velocity.y = jump_v; _coyote = 0.0
	var d := Input.get_vector("left", "right", "forward", "back")
	var dir := (global_basis * Vector3(d.x, 0, d.y)).normalized()
	velocity.x = dir.x * speed; velocity.z = dir.z * speed
	move_and_slide()
```
Health: a `HealthComponent` node with `signal died` and `signal damaged(amount, source)`; every hurtbox calls `health.apply(amount, source)`. Gotchas: move in `_physics_process`, not `_process`; `Input.get_vector` needs the four action names (from memory, unverified against docs this session); `global_basis` is Godot 4.2+ (use `global_transform.basis` on older). Patterns: [[godot4-patterns]], [[godot-project-architecture]]. Save of player data: [[godot-save-systems]].

### Unity 6
Classes: `CharacterController` (`Move`, `isGrounded`) for kinematic control or `Rigidbody` with `MovePosition`; Input System `InputAction` (see [[gl-input-by-engine]]); Cinemachine 3 `CinemachineCamera` + `CinemachineBrain` for the view (Cinemachine ships as a core package from Unity 6.6 per the docs; earlier 6.x via Package Manager).
```csharp
public class PlayerMotor : MonoBehaviour {
    [SerializeField] CharacterController cc;
    [SerializeField] float speed = 6f, jumpV = 7f, gUp = 20f, gDown = 32f, coyote = 0.1f;
    Vector3 vel; float coyoteLeft;
    public Vector2 Move; public bool JumpPressed;   // fed by Input System callbacks
    void Update() {
        coyoteLeft = cc.isGrounded ? coyote : Mathf.Max(coyoteLeft - Time.deltaTime, 0);
        float g = vel.y > 0 ? gUp : gDown;
        if (!cc.isGrounded) vel.y -= g * Time.deltaTime; else if (vel.y < 0) vel.y = -1f;
        if (JumpPressed && coyoteLeft > 0) { vel.y = jumpV; coyoteLeft = 0; }
        JumpPressed = false;
        var d = transform.right * Move.x + transform.forward * Move.y;
        cc.Move((d * speed + Vector3.up * vel.y) * Time.deltaTime);
    }
}
```
Gotchas: `isGrounded` reflects the last `Move`, so keep a small downward bias; do not move the transform directly on a `CharacterController`; health as a plain C# class or `ScriptableObject` event channel, not statics. Architecture: [[unity-architecture-patterns]]; port mapping from Godot: [[godot-to-unity-map]]; a first-person controller built on two engines should share the same numbers table.

## Related
- [[gl-player-design]] — rules and numbers behind this code
- [[gl-input-by-engine]] — how actions reach the motor
- [[gl-visual-by-engine]] — camera shake and hit flashes
- [[gl-save-and-load-by-engine]] — persisting player data
- [[gl-npc-by-engine]] — enemies that damage the player
- [[rbx-character-and-camera]] — the full Roblox character and camera note
- [[game-feel]] — hit-stop and shake recipes for the player

## Sources
- create.roblox.com/docs/reference/engine/classes/Humanoid (property list checked 2026-12-03)
- docs.godotengine.org tutorials (navigation, input); `CharacterBody3D` API from memory, unverified
- docs.unity.com Cinemachine and AudioMixer pages; `CharacterController` from memory, unverified
