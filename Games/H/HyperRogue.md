---
type: game
year: 2015
genre:
  - "[[Roguelike|roguelike]]"
developer:
  - "Zeno Rogue"
platform:
  - "Linux"
  - "Android"
  - "Microsoft Windows"
  - "macOS"
  - "personal computer"
  - "Pandora"
composer:
  - "Shawn Parrotte"
  - "Will Savino"
  - "Lincoln Domina"
mode:
  - "single-player video game"
  - "multiplayer video game"
complete: 80
words: 870
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1388584570"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "HyperRogue"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/41/HyperRogue_game_start.png/500px-HyperRogue_game_start.png"
---

# HyperRogue

![HyperRogue|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/41/HyperRogue_game_start.png/500px-HyperRogue_game_start.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HyperRogue_game_start.png)*

***HyperRogue*** is a free and open-source [[Indie game|independent video game]] developed by Zeno Rogue. It is a [[Roguelike|roguelike]] inspired by the puzzle game *[[Deadly Rooms of Death]]* and the art of M. C. Escher, taking place in the hyperbolic plane.

## Gameplay

*HyperRogue* is a turn-based game in which the player controls one character exploring a world based on hyperbolic geometry, with cells arranged as a truncated order-7 triangular tiling by default (with a few exceptions). The player can also choose to play on some other tilings and honeycombs in two and three dimensions, in all eight Thurston geometries, along with a variety of quotient spaces. It borrows [[Procedural generation|procedural generation]] and [[Permadeath|permadeath]] from the [[Roguelike|roguelike]] genre, and puzzle-based combat of *[[Deadly Rooms of Death]]*.

The world consists of 72 lands, each of which has a different theme, treasure, enemies, mechanics, and a magical power; the lands are usually separated by hyperbolic straight lines ("Great Walls") and change as one travels, thus allowing monsters and magical powers to interact between the different lands. The world is procedurally generated on the fly; some of the lands must be unlocked by fulfilling a prerequisite in the given play (e.g., collecting a certain number of treasures).

The main goal of the game is to collect treasures while avoiding entrapment by enemies. Other than simply collecting the treasures, there are several major quests to undertake (Yendor quest, Prince(ss) quest, Hyperstone Quest and the Holy Grail).

The gameplay is inspired by *Deadly Rooms of Death*. The basic enemies alternate their turns with the player; in their turn, the player or an enemy can stay in place, move or attack an adjacent cell. The player and basic enemies can be killed with a single hit. Similar to the check rule in chess, the game does not allow the player to make moves which would lead them to be immediately killed. While defeating a single enemy is not a problem, tactical planning is essential for winning fights with multiple enemies at once. This basic formula is altered in many ways: there are monsters of varying speeds, multi-tile monsters such as Ivies, sandworms, snakes and dragons, and monsters which have to be attacked in a specific way.

The game has many special modes, allowing the player to take on a specific challenge (Pure Tactics Mode, Yendor Challenge), or changing a crucial aspect of the game (Chaos Mode where lands change very quickly as you travel, Shoot'em Up Mode which is continuous rather than turn-based and grid-based, and Orb Strategy Mode where orbs can be used at any time instead of being picked up in the world). The source code also contains a visualization engine, called RogueViz.

## Hyperbolic geometry

The world of *HyperRogue* is characterized by its hyperbolic geometry, which affects many aspects of the game.

The game is displayed in the Poincaré disk model by default; it is also possible to select other projections from the special modes menu. The graphics are inspired by the art of M. C. Escher, particularly the Circle Limit series using hyperbolic geometry.

One property of hyperbolic geometry is that the amount of cells in distance at most *d* from the starting point is exponential in *d*; there are centillions of cells in distance 1000 from the starting point. This makes the world of *HyperRogue* substantially bigger than Euclidean space. The traditional RPG formula of getting stronger by collecting equipment had to be changed to make grinding strategies ineffective. New lands and magical powers are unlocked by collecting treasures, but on the other hand, the amount of monsters spawning depends on the number of treasures collected in the given land, thus making it impossible to grind indefinitely.

Many challenges in the game would be trivial in a Euclidean world, but are made harder by the exponential expansion of the hyperbolic plane. At the same time, other challenges would be practically impossible in Euclidean, but are relatively easy in the hyperbolic world. Getting to the center of a moderately-sized circle and returning to one's prior location are almost impossible in hyperbolic geometry, while both are much easier in Euclidean geometry.

Obstacles and other objects in the game world use shapes that are impossible in Euclidean geometry, like infinite trees, equidistants and horocycles, and straight lines which never cross. There is also one land that relies on the holonomy of hyperbolic geometry: when the player returns to a tile after making a few steps in a closed loop, the world has rotated around the player.

The in-game tutorial allows the player to learn about hyperbolic geometry and the game's basic mechanics.

## Release

The first version of *HyperRogue*, then named *Hyperbolic Rogue*, was created in November 2011, and contained only a single land and very simple monsters. A new version was made in March 2012 for the Seven Day Roguelike Challenge, with more lands and the introduction of magical orbs. In January 2015, *HyperRogue* was released on [[Steam (service)|Steam]].

Version 12.0, released in June 2021, added support for virtual reality through SteamVR.

## Reception

*HyperRogue* was called "one of the most interesting roguelikes to come around lately" in the book *Exploring Roguelike Games*. *Pocket Tactics* stated that it was reminiscent of Roger Zelazny's *Chronicles of Amber* series.

## Where the facts come from

- Hyperrogue COPYING, GitHub: <https://github.com/zenorogue/hyperrogue/blob/master/COPYING>
- HyperRogue - Experiments with geometry: <http://roguetemple.com/z/hyper/geoms.php>
- HyperRogue About Page: <http://roguetemple.com/z/hyper/>
- Dont lose your way in non-Euclidean roguelike HyperRogue, www.pocketgamer.com: <https://www.pocketgamer.com/articles/070513/dont-lose-your-way-in-non-euclidean-roguelike-hyperrogue/>
- RogueViz: <http://www.roguetemple.com/z/hyper/rogueviz.php>
- hyperbolic geometry in HyperRogue, Eye of Hydra: <http://zenorogue.blogspot.com/2012/03/hyperbolic-geometry-in-hyperbolic-rogue.html>
- HyperRogue: playing with hyperbolic geometry: <https://roguetemple.com/z/hyper/papers/hyperrogue.pdf>
- HyperRogue, the non-Euclidean roguelike, is a mind-melting masterpiece, Rock, Paper, Shotgun: <https://www.rockpapershotgun.com/2017/09/28/hyperrogue-non-euclidean-roguelike/>
- History of HyperRogue: <http://roguetemple.com/z/hyper/history.php>
- HyperRogue in Steam store: <https://store.steampowered.com/app/342610/HyperRogue/>
- HyperRogue turns the non-Euclidean roguelike into a VR experience and its wild, GamingOnLinux: <https://www.gamingonlinux.com/2021/06/hyperrogue-turns-the-non-euclidean-roguelike-into-a-vr-experience-and-its-wild>
- Exploring Roguelike Games, Taylor & Francis Group: <https://books.google.com/books?id=Ni_wDwAAQBAJ&q=Exploring+Roguelike+Games+hyperrogue&pg=PT545>

---
Text from Wikipedia, "HyperRogue", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388584570), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
