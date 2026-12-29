---
description: 'Index of the Math for Makers category: the practical math under games, audio, graphics, animation, simulation and data. Pick notes by their one-line description; each has when-to-use, formulas, short code and gotchas.'
tags: [math-for-makers, index]
updated: 2026-12-03
---
# Math for makers

Load the note that matches the topic as it comes up (odds, smoothing, rotation, dB, noise, stats, floats). Formulas were run locally where noted in each note's Sources.

| Note | What's in it |
|---|---|
| [[math-probability-and-expected-value]] | EV, house edge and RTP, variance, why streaks happen, weighted random, pseudo-random distribution (Dota/WC3) with computed C table, pity timers, seeded RNG. Read before designing odds, perks, loot, crits or any gambling payout. |
| [[math-interpolation-easing-and-smoothing]] | Lerp, frame-rate-independent smoothing `1 - exp(-k*dt)`, smoothstep and easing formulas, critically damped spring, Bezier solving. Read before any camera follow, tween, fade or value smoothing. |
| [[math-vectors-and-transforms]] | Dot and cross uses, normalization, atan2 angles, reflect and slide, quaternions in one page, coordinate spaces and matrices. Read before movement, aiming, camera or rotation code. |
| [[math-geometry-collision-and-grids]] | Circle/rect overlap, segment distance, point in polygon, rays, tunneling, square and hex grids, A* heuristics, spatial hashing. Read before hitboxes, picking, line of sight or pathfinding. |
| [[math-decibels-and-log-scales]] | dB math, dBFS vs LUFS, octaves, semitones, cents, MIDI to Hz, why gain and frequency sliders need log or skew curves. Read before audio gain, EQ, pitch or parameter-range code. |
| [[math-noise-and-procedural-generation]] | Hash noise, value vs Perlin vs simplex vs cellular, fBm octaves, domain warping, Poisson disk, wave function collapse overview, seeded worlds. Read before terrain, textures, shaders or level generation. |
| [[math-statistics-for-small-data]] | Mean vs median, p95/p99, confidence intervals with a Wilson table, A/B sample sizes, regression to the mean. Read before drawing conclusions from few measurements or testers. |
| [[math-numerical-gotchas-and-fixed-timestep]] | Float precision and epsilon compares, large-world jitter, integer overflow, the Gaffer fixed-timestep accumulator, determinism. Read before physics, netcode, big worlds or money counters. |
