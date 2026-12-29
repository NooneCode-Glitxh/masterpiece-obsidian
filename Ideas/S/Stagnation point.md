---
type: idea
words: 342
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1263218408"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2024-12-15
made: build.py
aliases:
  - "Stagnation point"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/SPvortex.JPG/500px-SPvortex.JPG"
---

# Stagnation point

![Stagnation point|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e7/SPvortex.JPG/500px-SPvortex.JPG)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:SPvortex.JPG)*

In [[Fluid dynamics|fluid dynamics]], a **stagnation point** is a point in a flow field where the local velocity of the fluid is zero. The Bernoulli equation shows that the [[Static pressure|static pressure]] is highest when the velocity is zero and hence static pressure is at its maximum value at stagnation points: in this case static pressure equals [[Stagnation pressure|stagnation pressure]].

The Bernoulli equation applicable to incompressible flow shows that the stagnation pressure is equal to the [[Dynamic pressure|dynamic pressure]] and static pressure combined. In compressible flows, stagnation pressure is also equal to total pressure as well, provided that the fluid entering the stagnation point is brought to rest isentropically.

A plentiful, albeit surprising, example of such points seem to appear in all but the most extreme cases of fluid dynamics in the form of the "[[No-slip condition|no-slip condition]]" - the assumption that any portion of a flow field lying along some boundary consists of nothing but stagnation points (the question as to whether this assumption reflects reality or is simply a mathematical convenience has been a continuous subject of debate since the principle was first established).

## Pressure coefficient

This information can be used to show that the pressure coefficient at a stagnation point is unity (positive one):

where:

is pressure coefficient

is [[Static pressure|static pressure]] at the point at which pressure coefficient is being evaluated

is static pressure at points remote from the body (freestream static pressure)

is [[Dynamic pressure|dynamic pressure]] at points remote from the body (freestream dynamic pressure)

Stagnation pressure minus freestream static pressure is equal to freestream dynamic pressure; therefore the pressure coefficient at stagnation points is +1.

## Kutta condition

On a streamlined body fully immersed in a potential flow, there are two stagnation points—one near the leading edge and one near the trailing edge. On a body with a sharp point such as the trailing edge of a wing, the Kutta condition specifies that a stagnation point is located at that point. The streamline at a stagnation point is perpendicular to the surface of the body.

## See also

- Stagnation point flow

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
Text from Wikipedia, "Stagnation point", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1263218408), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
