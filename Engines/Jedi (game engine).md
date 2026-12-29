---
type: engine
words: 293
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1388542197"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Jedi (game engine)"
---

# Jedi (game engine)

**Jedi** is a game engine developed primarily by Ray Gresko for LucasArts. It is very similar to the [[Build (game engine)|Build engine]] used in *[[Duke Nukem 3D]]*. While not a true 3D engine, it supported a three-dimensional environment with no limitations in the 3rd dimension (Z). In *[[Doom (1993 video game)|Doom]]*, environments or levels were limited to existing in the X-Y plane only – levels were laid out two-dimensionally: while floor and ceiling heights could differ, areas could not overlap vertically. The Jedi Engine had support for areas or rooms (called "sectors") on top of one another, a trait that it shared with the Build engine. In the *[[Star Wars - Dark Forces|Dark Forces]]* revision of the engine, the renderer could not display two rooms situated on top of each other simultaneously. This capability was added for *[[Outlaws (1997 video game)|Outlaws]]*.

## History

The Jedi Engine also included the ability to jump and crouch, the ability to look up and down, and atmospheric effects (achieved by careful manipulation of 256-color palette files). The engine is limited in its rendering capabilities, however, and used two-dimensional sprites (pre-rendered in different angles) for most of its object graphics. Other LucasArts technologies such as the iMuse sound system were incorporated.

During early development of the Jedi engine, project leader Daron Stinnett recalled one of the early challenges was around performance and rendering speed. When the [[Doom (1993 video game)|Doom]] alpha was released with debugging information left in, the team was able to analyze the code which helped significantly accelerate their research and development process.

Its lifetime was short, and the engine was only used in two titles, *[[Star Wars - Dark Forces|Star Wars: Dark Forces]]* and *[[Outlaws (1997 video game)|Outlaws]]*. The sequel to *Dark Forces*, *[[Star Wars Jedi Knight - Dark Forces II|Jedi Knight]]*, used the [[Star Wars Jedi Knight - Dark Forces II|Sith engine]].

There have been attempts of open source game engine recreations based on reverse engineering the original source code.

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

## Where the facts come from

- Star Wars: Dark Forces, Internet Video Game Library: <https://ivglib.com/editions/sony-playstation-star-wars-dark-forces>
- Reverse engineering LucasArts Outlaws, Lamperts game dev journal: <http://glampert.com/2015/10-10/reverse-engineering-lucasarts-outlaws/>
- The Force Engine is a source port of the Jedi Engine, will support Dark Forces & Outlaws, DSOG: <https://www.dsogaming.com/news/the-force-engine-is-a-source-port-of-the-jedi-engine-will-support-dark-forces-outlaws/>
- Byte.com article on Dark Forces and the Jedi engine: <http://www.byte.com/art/9512/sec10/art1.htm>
- DGC Ep 117: Bonus Interview with Daron Stinnett, youtube: <https://www.youtube.com/watch?v=pU-uqFcx3II>
- Doom to Dunia: A Visual History of 3D Game Engines, maximumpc.com: <http://www.maximumpc.com/doom-to-dunia-a-visual-history-of-3d-game-engines/#page-2>
- The Force Engine is a fresh attempt to rebuild the Jedi Engine, GamingOnLinux: <https://www.gamingonlinux.com/2020/05/the-force-engine-is-a-fresh-attempt-to-rebuild-the-jedi-engine>

---
Text from Wikipedia, "Jedi (game engine)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388542197), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
