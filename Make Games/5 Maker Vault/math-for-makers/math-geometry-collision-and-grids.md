---
description: 'Quick geometry for games and tools: circle/rect overlap, point to segment distance, point in polygon, ray vs circle and plane, tunneling and swept tests, grid and hex coordinates, A* heuristics, spatial hashing. Read before writing hitboxes, picking, line-of-sight, tile maps or pathfinding.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Geometry, collision and grids

Use when: hitboxes and triggers, clicking things on a canvas, line of sight, projectiles, tile or hex maps, pathfinding, "which objects are near me". Engines (Godot Area2D, Roblox raycasts, Unity colliders) already do much of this; use the engine's physics when you can and these formulas for custom logic, UI, tools and shaders. Vector basics are in [[math-vectors-and-transforms]].

## Overlap tests (cheap first)
```js
const clamp = (v, a, b) => Math.min(Math.max(v, a), b);
// circle vs axis-aligned rect: clamp the center into the rect, compare squared distance
function circleRect(cx, cy, r, rx, ry, rw, rh) {
  const dx = cx - clamp(cx, rx, rx + rw), dy = cy - clamp(cy, ry, ry + rh);
  return dx * dx + dy * dy <= r * r;
}
// circle vs circle: (dx*dx + dy*dy) <= (r1 + r2)^2        no sqrt
// AABB vs AABB: a.minX < b.maxX && a.maxX > b.minX && a.minY < b.maxY && a.maxY > b.minY
```
Order of cost: bounding circle/box rejection first, exact shape second. Use squared distances everywhere.

## Distance to a line segment (hover, hit lines, laser beams)
```js
function distPointSeg(px, py, ax, ay, bx, by) {
  const abx = bx - ax, aby = by - ay, l2 = abx * abx + aby * aby;
  let t = l2 ? ((px - ax) * abx + (py - ay) * aby) / l2 : 0;   // projection of P onto AB
  t = clamp(t, 0, 1);                                          // clamp = segment, not infinite line
  return Math.hypot(px - (ax + abx * t), py - (ay + aby * t));
}
```
Tested: point (0,1) to segment (-1,0)-(1,0) = 1; point (3,0) = 2 (distance to the end cap).

## Point in polygon (even-odd ray cast)
```js
function pointInPoly(x, y, P) {
  let inside = false;
  for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
    const [xi, yi] = P[i], [xj, yj] = P[j];
    if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}
```
Works for concave polygons. Points exactly on an edge are ambiguous; do not rely on them.

## Rays
- Ray vs circle: substitute `p = o + t*d` into `|p - c|^2 = r^2`, giving `a t^2 + b t + c0 = 0` with `a = d.d`, `b = 2 f.d`, `c0 = f.f - r^2`, `f = o - c`. Discriminant `b^2 - 4 a c0 < 0` means a miss; the smaller non-negative root is the hit. Tested: ray from (-5,0) heading +x vs a unit circle hits at t=4.
- Ray vs plane: `t = dot(planePoint - o, n) / dot(d, n)`; parallel when the denominator is about 0; hit when `t >= 0`.
- Ray vs AABB: "slab method": intersect the t ranges of each axis; hit if `tmax >= max(tmin, 0)`.
- Mouse picking: unproject the pixel to a ray (see [[math-vectors-and-transforms]]), test against bounding shapes, then exact.

## Tunneling
A fast object can jump over a thin collider between two steps. At 100 m/s and 60 steps/s it moves 1.67 m per step, which skips a 0.1 m wall. Fixes: raycast or shape-cast from last to new position (continuous collision), smaller timestep ([[math-numerical-gotchas-and-fixed-timestep]]), thicker colliders, or clamp speed. Projectiles: raycast each step rather than trusting overlap events.

## Grids
- Square grid: `cell = floor(pos / cellSize)` (floor, not truncation, for negatives); index `y * width + x`; neighbors 4 or 8; diagonal move costs 1.414 if you allow it.
- Hex grid (Red Blob Games): store axial `(q, r)`. Distance = `(abs(dq) + abs(dq + dr) + abs(dr)) / 2` with `dq = a.q - b.q`, `dr = a.r - b.r`. Tested: (0,0) to (2,-1) = 2, (0,0) to (1,1) = 2. Do not use offset coordinates for math; convert when drawing or saving.
- Pixel to cell for hex needs rounding in cube coordinates (the Red Blob page has the algorithm); plain `floor` is wrong for hexes.
- Pathfinding A*: the heuristic must never overestimate or paths stop being shortest. Use the grid distance above, scaled by the cost per step (Red Blob: movement cost 5 per hex means multiply distance by 5). Manhattan for 4-way, octile for 8-way, straight-line for free movement. Heuristic 0 degrades to Dijkstra.
- Flood fill and distance maps (BFS from a goal) let many enemies share one pathfinding pass.

## Spatial hashing (many objects, find nearby)
Key = `floor(x / cell) , floor(y / cell)`; put each object in its cell's list; query the 3x3 cells around a point. Choose `cell` about equal to the largest interaction radius. Beats O(n^2) checks for hundreds to tens of thousands of objects; quadtrees only matter with very uneven density. Rebuild or update each tick; measure before building anything fancier.

## Gotchas
- Compare squared lengths; only take sqrt when you need the real distance.
- Normals must be unit length for reflect/penetration math; rotations and scales can break that.
- Overlap resolution: push out along the minimum-penetration axis, not along velocity, or objects stick to corners.
- Y-down screen vs y-up world flips the cross-product sign (see [[math-vectors-and-transforms]]).
- Large coordinates: do tests in local space near the object, not far from the origin.
- Two different "inside" tests (visual vs logical) lead to clickable gaps; derive both from the same shape.

## Related
- [[math-vectors-and-transforms]] — dot, cross, rays and spaces
- [[math-numerical-gotchas-and-fixed-timestep]] — fixed step, tunneling, epsilon
- [[godot4-patterns]] — Area2D, raycast nodes
- [[game-feel]] — forgiving hitboxes, coyote time and input buffers as design
- [[rbx-combat-and-hitboxes]] — hitboxes built on these overlap and ray tests

## Sources
- Red Blob Games, Hexagonal Grids: https://www.redblobgames.com/grids/hexagons/ (checked 2026-12-03; axial distance formula and A* cost-scaling remark from it)
- All JS snippets run in node 2026-12-03 with the listed results. Segment distance, point-in-polygon, ray-circle, slab method, spatial hash and A* heuristic admissibility are standard textbook methods (e.g. Ericson, Real-Time Collision Detection), not fetched.
