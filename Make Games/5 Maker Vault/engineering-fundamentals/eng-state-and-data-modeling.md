---
description: 'How to model state so bugs cannot exist: one source of truth, stored vs derived, ids instead of copies, illegal states unrepresentable, parse at the boundary, schema versions. Read before designing any data structure, save file, settings, game state or UI model.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# State and data modeling

Most bugs are two pieces of state that disagree. Design so they cannot.

## How-to / examples
### 1. One source of truth
Every fact is stored in exactly one place; everything else reads it. If you keep `items` and `itemCount`, they will drift.
```csharp
public int Count => _items.Count;               // derived: never stored
public decimal Total => _items.Sum(i => i.Price * i.Qty);
```
Store the minimum; derive the rest. Cache a derived value only after measuring that it is slow, and then invalidate it in one place ([[eng-measure-first-performance]]).

### 2. Make illegal states unrepresentable
Replace several flags with one state type. "isLoading, isError, data" allows 8 combinations, 3 of which are meaningful.
```csharp
abstract record Load<T>;                         // C#: closed set of cases
sealed record Idle<T>() : Load<T>;
sealed record Loading<T>() : Load<T>;
sealed record Loaded<T>(T Value) : Load<T>;
sealed record Failed<T>(string Reason) : Load<T>;
```
```gdscript
enum State { IDLE, WALKING, ATTACKING, DEAD }   # GDScript: one enum, one var, not 4 bools
var state := State.IDLE
```
```lua
local phase: "Lobby" | "Round" | "Intermission" = "Lobby"  -- Luau type union
```
Alexis King's slogan: use a data structure that makes illegal states unrepresentable. Java 17+ sealed interfaces and records do the same for Fabric mods.

### 3. Parse at the boundary, do not re-validate everywhere
Turn untrusted input (file, JSON, network, user text, config) into a precise type once at the edge; the rest of the code then receives data that is already valid. "Validate and discard" leaves every later function guessing.
```python
@dataclass(frozen=True)
class Clip:                       # Python pipeline: build once, trust after
    start: float; end: float
    def __post_init__(self):
        if not 0 <= self.start < self.end: raise ValueError("bad clip range")
```
Where the type system cannot express it, use a smart constructor and keep the constructor private.

### 4. Reference by id, not by copy
Normalize like a database: items hold `playerId`, not a copied player object. Renaming a player then changes one record. In save files, ids also survive reordering; array indexes do not. Copies are fine only for immutable snapshots (a receipt, a replay).

### 5. Separate persistent, session and transient state
| Kind | Example | Rule |
|---|---|---|
| Persistent | settings, saves, library | versioned, atomic write ([[safe-persistence]]) |
| Session | open tab, selection, undo stack | restore if cheap, never required |
| Transient | hover, animation progress, drag | never saved |
Stability rule: persistent state saves and restores exactly. Keep the persisted shape a deliberate DTO, not "whatever the live object graph is".

### 6. Schema versioning from day one
- Put `schemaVersion: N` in every file or DB row set you write.
- Load: read version, run migrations N to N+1 to ... current, then validate.
- Never edit in place; write the new file whole, keep one backup before migrating.
- Unknown fields from a newer version: preserve them if you can, otherwise refuse to open rather than silently drop.
Same idea for network protocols and JUCE preset state ([[juce-parameters-state-and-presets]]) and Roblox DataStore records ([[data-and-saving]]).

### 7. Unidirectional flow for UI
Model changes, view re-renders from model. Do not let two controls each own a copy of "the selected item". WPF: bind to one view-model property; Godot: signal from the one owner; web: one store.

## Gotchas
- Booleans multiply: 4 flags is 16 states. Reach for an enum at 2.
- Mutable shared objects hidden behind "just a reference" are state too; passing the list passes the ownership problem.
- Time is state: store UTC instants, not formatted strings; store durations in one unit with the unit in the name (`timeoutMs`).
- Floating point is a poor key and a poor money type; use integers (cents) for money.
- Defaults are state: a missing field in an old save must map to an explicit default, not `null` surprise.

## Related
- [[safe-persistence]] — how to write that state to disk without corrupting it
- [[eng-simplicity-and-coupling]] — less state is less coupling
- [[eng-concurrency-mental-models]] — shared mutable state is where races live
- [[code-style]] — the stability priority
- [[godot4-patterns]] — state machines and signals in Godot
- [[rbx-inventory-pets-and-items]] — ids instead of copies for item instances
- [[rbx-ui-frameworks-and-state]] — a client state store on Roblox

## Sources
- https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/ (checked 2026-12-03)
- Single source of truth, normalization and schemaVersion practice: general engineering convention, not from one cited source.
