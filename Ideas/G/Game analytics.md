---
type: idea
words: 126
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1367012809"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-07-31
made: build.py
aliases:
  - "Game analytics"
---

# Game analytics

**Game analytics** is the form of behavioral analytics that deals with video games. Game analytics involves using quantitative measures, metrics, and tools that can be used to track events that occur over the course of a game, with the goal of capturing such data for statistical analysis. A simple example would be programming a video game to record the number of time each players die in each [[Level (video games)|level]] and send the data back to the [[Video game developer|developer]], so that developer will know whether some of the levels may be too difficult (i.e., with an excessively high number of player dying) and thus need redesign. The aim of using a game analytics platform is to generate insights to inform developers with regards to player behaviors and business decisions.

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
Text from Wikipedia, "Game analytics", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1367012809), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
