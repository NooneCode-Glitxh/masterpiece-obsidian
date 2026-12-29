---
description: 'Vectors, dot and cross product uses, normalization, angles with atan2, reflect and project, quaternions in one page, coordinate spaces and matrices for 2D and 3D. Read before any movement, aiming, camera, collision response or rotation code.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Vectors and transforms

Use when: movement, aiming, "is the enemy in front of me", camera rigs, bouncing, sliding along walls, rotations, parenting objects, converting screen to world.

## Vector toolkit
```
length(v)        = sqrt(x*x + y*y + z*z)          use length_squared when only comparing distances
normalize(v)     = v / length(v)                  guard length 0 (returns NaN otherwise)
direction a->b   = normalize(b - a)
distance(a,b)    = length(b - a)
move toward      = pos + normalize(target - pos) * min(speed*dt, distance)   // never overshoots
```
Compare squared distances (`d2 < r*r`) in hot loops; skip the sqrt.

## Dot product: "how aligned"
```
dot(a,b) = ax*bx + ay*by + az*bz = |a| |b| cos(theta)
```
For unit vectors it is just cos(theta): 1 = same direction, 0 = perpendicular, -1 = opposite.
- In front or behind: `dot(forward, normalize(toTarget)) > 0`.
- Field of view cone: `dot(forward, dirToTarget) > cos(halfFovRadians)`. Precompute the cos once, no acos needed.
- Project a onto b: `b_unit * dot(a, b_unit)`. Component of velocity along a normal: `dot(v, n)`.
- Lighting: `max(dot(normal, toLight), 0)` is Lambert diffuse.
- Slide along a wall: `v - n * dot(v, n)` (removes the part going into the wall).
- Reflect (bounce): `r = v - 2 * dot(v, n) * n`, with n a unit normal.

## Cross product: "which side, what perpendicular"
```
3D: cross(a,b) = (ay*bz - az*by, az*bx - ax*bz, ax*by - ay*bx)   magnitude = |a||b|sin(theta)
2D: cross(a,b) = ax*by - ay*bx                                   scalar; sign tells left or right
```
- Perpendicular to two vectors (surface normal from a triangle: `cross(b-a, c-a)`).
- 2D left/right turn: `cross(forward, toTarget) > 0` means target is counter-clockwise (left in a y-up system, sign flips in y-down screen space; test once and comment it).
- Triangle area = `|cross(b-a, c-a)| / 2`. Order matters: `cross(a,b) = -cross(b,a)`.

## Angles
- Angle between two vectors: `atan2(|cross|, dot)` (3D) or `atan2(cross2d, dot)` (2D, signed). Prefer this over `acos(dot)`, which loses precision near 0 and 180 degrees and returns NaN if rounding pushes dot slightly past +-1.
- Direction to angle: `atan2(y, x)` (note argument order y then x). Angle to direction: `(cos a, sin a)`.
- Degrees to radians: `* pi / 180`. Engine trig is radians; Godot has `deg_to_rad`, Luau `math.rad`.
- Diagonal speed bug: input (1,1) has length 1.414. Normalize input (or clamp length to 1) before multiplying by speed. Keep analog sticks' partial magnitudes: `if length > 1: normalize`.
```gdscript
var dir := Input.get_vector("left","right","up","down")   # already length-clamped to 1
velocity = dir * speed
```
```lua
local move = Vector3.new(x, 0, z)
if move.Magnitude > 1 then move = move.Unit end          -- .Unit on a zero vector is NaN, so guard
```

## Quaternions in one page
A rotation without gimbal lock, cheap to blend. Use them for 3D orientation; use plain angle for 2D.
```
rotation of angle theta about unit axis n:  q = (w, x, y, z) = (cos(theta/2), n * sin(theta/2))
rotate vector v:   v' = q * (0, v) * conjugate(q)        (conjugate flips the xyz sign)
combine:           q_total = q_second * q_first           (applies first, then second; order matters)
blend:             slerp(q1, q2, t)  (constant angular speed)  or  nlerp = normalize(lerp(q1,q2,t)) (cheaper, near-same for small angles)
```
Verified: a 90 degree rotation about Z applied to (1,0,0) gives (0,1,0). Rules:
- Keep quaternions unit length; renormalize after many multiplications.
- `q` and `-q` are the same rotation; slerp must flip sign if `dot(q1,q2) < 0` to take the short way.
- Do not add Euler angles or lerp them for rotations spanning large angles. Store orientation as a quaternion or basis; expose Euler only for UI.
- Look-at: build a basis from forward, then up (`cross`), then right (`cross`). Fails when forward is parallel to up; pick another up when `abs(dot(forward, up)) > 0.999`.

## Coordinate spaces and matrices
Every point lives in some space: local (relative to its parent), world, camera/view, clip/screen. A transform maps points from one space to the next.
```
world = parentWorld * local             (child under parent)
local = inverse(parentWorld) * world    (to re-parent without a visual jump)
```
- 2D affine transform = 3x3 matrix: rotation + scale in the 2x2 block, translation in the last column. 3D = 4x4. You rarely build these by hand; use the engine type (Godot `Transform2D/3D`, Roblox `CFrame`, Unity `Transform`).
- Order matters: scale, then rotate, then translate (applied to the point in that order). Rotating then translating orbits; translating then rotating spins around the origin.
- Row vs column conventions differ between engines and papers (`v * M` vs `M * v`). Read the engine's docs, test with a known point like (1,0,0), and do not copy matrix code across engines unchanged.
- Direction vectors vs points: points get translated, directions must not (use w=0, or `basis * dir` only).
- Normals under non-uniform scale need the inverse transpose of the matrix, not the matrix itself.
- Screen to world: unproject the pixel through the camera, make a ray, intersect a plane: `t = dot(planePoint - origin, n) / dot(dir, n)` (skip if the denominator is near 0, the ray is parallel).
- Y axis: Godot 2D and web canvas have y pointing down; Godot 3D, Unity and Roblox are y-up. Handedness differs too (Unity left-handed; Godot and Roblox right-handed). Port rotation signs with a test, not by assumption.

## Gotchas
- `.Unit`/`normalized` on a zero vector gives NaN that silently poisons everything downstream. Guard or use `length > epsilon`.
- `acos(dot)` NaN: clamp dot to [-1, 1] if you must use it.
- Moving with `position += dir * speed` without `dt` ties speed to frame rate; use `* dt`, or velocity with `move_and_slide`-style APIs.
- Euler angle order (XYZ vs YXZ) changes the result; a 90 degree pitch can lock an axis.
- Comparing angles for equality: compare dot products or use a tolerance.
- Float error accumulates when you multiply rotations many times; renormalize or rebuild from a stored angle.

## Related
- [[math-interpolation-easing-and-smoothing]] — blending positions and rotations over time
- [[math-numerical-gotchas-and-fixed-timestep]] — precision far from the origin, epsilon compares
- [[godot4-patterns]] — Godot node and transform conventions
- [[luau-patterns]] — CFrame and Vector3 idioms for Roblox
- [[blender-export-to-engines]] — axis conventions between Blender, Godot and Unity

## Sources
- Red Blob Games (grid, geometry and math references): https://www.redblobgames.com/ — general reference; no single page re-read for this note.
- Standard definitions of dot, cross, quaternion rotation (q v q*) and atan2 usage; the quaternion rotation example and angle formulas were run locally 2026-12-03. Engine handedness statements (Unity left-handed, Godot and Roblox right-handed) are from general knowledge, not re-fetched.
