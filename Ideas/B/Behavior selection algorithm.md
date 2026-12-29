---
type: idea
words: 187
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1391917984"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-16
made: build.py
aliases:
  - "Behavior selection algorithm"
---

# Behavior selection algorithm

In artificial intelligence (AI), a **behavior selection algorithm**, or **action selection algorithm**, is an algorithm that selects appropriate behaviors or actions for one or more intelligent agents. In video game AI, it selects behaviors or actions for one or more [[Non-player character|non-player character]]s (NPCs). Common behavior selection algorithms include:

- Finite-state machines (FSMs)

 - Hierarchical finite-state machines (HSMs)
- Decision trees
- Behavior trees
- Hierarchical task networks (HTNs)
- Hierarchical control systems (HCSs)
- Utility systems
- [[Dialogue tree]] or conversation tree — for selecting what to say

## Related concepts

In application programming, run-time selection of the behavior of a specific method is referred to as the strategy design pattern.

## See also

- AI alignment
- Artificial intelligence detection software
- Cognitive model — all cognitive models exhibit behavior in terms of making decisions (taking action), making errors, and with various reaction times.
- Behavioral modeling, in systems theory
- Behavioral modeling in hydrology
- Behavioral modeling in computer-aided design
- Behavioral modeling language
- Case-based reasoning, solving new problems based on solutions of past problems
- Model-based reasoning
- Synthetic intelligence
- Weak AI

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

- The GoF Design Patterns Memory - Learning Object-Oriented Design & Programming, w3sDesign: <http://w3sdesign.com/>
- Strategy Design Pattern, GeeksforGeeks: <https://www.geeksforgeeks.org/system-design/strategy-pattern-set-1/>
- A Beginners Guide to the Strategy Design Pattern, freeCodeCamp.org: <https://www.freecodecamp.org/news/a-beginners-guide-to-the-strategy-design-pattern/>

---
Text from Wikipedia, "Behavior selection algorithm", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1391917984), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
