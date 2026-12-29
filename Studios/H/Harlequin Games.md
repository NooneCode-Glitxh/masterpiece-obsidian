---
type: studio
words: 137
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1356581936"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-05-28
made: build.py
aliases:
  - "Harlequin Games"
---

# Harlequin Games

**Harlequin Games** is a business which designs and moderates PBM games by email of which their Legends (PBM) engine is the most recognized. From their "About Us " page - "We fuse wild imagination with good game-play in everything we produce and do so with professionalism and love for the hobby. Established in 1994, Harlequin has quickly grown into one of the largest postal/email gaming firms in the world, and we look forward to maintaining a long and happy relationship with our players."

Harlequin Games was winner of the Gamers' Choice Origins Award in 2004 for the play by email game Legends (PBM).

## List of games

- North Island Campaign
- Twilight Crusade
- Immortals Realm
- Swords of Pelarn
- Adventures in Avalon
- Crown of Chaos
- The One Ring
- Blood Tides Rising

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

- The 2004 Origins Awards: <http://gama.org/OriginsAwards/OriginsAwardsWinnersThe2000s/The2004OriginsAwards/tabid/3249/Default.aspx>

---
Text from Wikipedia, "Harlequin Games", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1356581936), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
