---
type: idea
words: 208
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1303978921"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-08-03
made: build.py
aliases:
  - "Rog-O-Matic"
---

# Rog-O-Matic

**Rog-O-Matic** is a bot developed in 1981 to play and win the video game *[[Rogue (video game)|Rogue]]*, by four graduate students in the Computer Science Department at Carnegie-Mellon University in Pittsburgh: Andrew Appel, Leonard Hamey, Guy Jacobson and Michael Loren Mauldin.

Described as a "belligerent expert system", Rog-O-Matic performs well when tested against expert *Rogue* players, even winning the game.

> In a test during a three-week period in 1983, Rog-O-Matic had a higher median score than any of the 15 top *Rogue* players at the Carnegie-Mellon University and, at the University of Texas at Austin, found the Amulet of Yendor in a passageway on the 26th level, continued on to the surface and emerged into the light of day.

Because all information in *Rogue* is communicated to the player via ASCII text, Rog-O-Matic has automatic access to the same information a human player has. The program is still the subject of some scholarly interest; a 2005 paper said:

> Rog-O-Matic differs from traditional expert systems in that it has the ability to work within a dynamic environment, for example the randomly generated terrain and adversaries. More importantly, the system was designed to operate in spite of limited information, recording and integrating knowledge about the environment as it is discovered.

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

- An expert system outperforms mere mortals as it conquers the feared Dungeons of Doom, "Scientific American", volume 252, issue 2, Februa: <http://www.free-culture.ir/An_expert_system_outperforms_mere_mortals_as_it_conquers_the_feared_Dungeons_of_Doom.html>
- Dynamic Asset Protection & Risk Management Abstraction Study, Defence Research and Development Canada: <http://pubs.drdc.gc.ca/PDFS/unc48/p525121.pdf>

---
Text from Wikipedia, "Rog-O-Matic", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1303978921), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
