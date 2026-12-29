---
type: idea
words: 423
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1313434201"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-09-26
made: build.py
aliases:
  - "Navigation mesh"
---

# Navigation mesh

A **navigation mesh**, or **navmesh**, is an abstract data structure used in artificial intelligence applications to aid agents in [[Ideas/P/Pathfinding|pathfinding]] through complicated spaces. This approach has been known since at least the mid-1980s in robotics, where it has been called a **meadow map**, and was popularized in video game AI in 2000.

## Description

A navigation mesh is a collection of two-dimensional convex polygons (a polygon mesh) that define which areas of an environment are traversable by agents. In other words, a character in a game could freely walk around within these areas unobstructed by trees, lava, or other barriers that are part of the environment. Adjacent polygons are connected to each other in a graph.

Pathfinding within one of these polygons can be done trivially in a straight line because the polygon is convex and traversable. Pathfinding between polygons in the mesh can be done with one of the large number of graph search algorithms, such as [[A search algorithm|A*]]. Agents on a navmesh can thus avoid computationally expensive [[Collision detection|collision detection]] checks with obstacles that are part of the environment.

Representing traversable areas in a 2D-like form simplifies calculations that would otherwise need to be done in the "true" 3D environment, yet unlike a 2D grid it allows traversable areas that overlap above and below at different heights. The polygons of various sizes and shapes in navigation meshes can represent arbitrary environments with greater accuracy than regular grids can.

## Creation

Navigation meshes can be created manually, automatically, or by some combination of the two. In video games, a level designer might manually define the polygons of the navmesh in a [[Level editor|level editor]]. This approach can be quite labor intensive. Alternatively, an application could be created that takes the level geometry as input and automatically outputs a navmesh.

It is commonly assumed that the environment represented by a navmesh is static – it does not change over time – and thus the navmesh can be created offline and be immutable. However, there has been some investigation of online updating of navmeshes for dynamic environments.

## History

In robotics, using linked convex polygons in this manner has been called "meadow mapping", coined in a 1986 technical report by Ronald C. Arkin.

Navigation meshes in video game artificial intelligence are usually credited to Greg Snook's 2000 article "Simplified 3D Movement and Pathfinding Using Navigation Meshes" in *Game Programming Gems*. In 2001, J.M.P. van Waveren described a similar structure with convex and connected 3D polygons, dubbed the "Area Awareness System", used for [[Video game bot|bots]] in *[[Quake III Arena]]*.

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

---
Text from Wikipedia, "Navigation mesh", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1313434201), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
