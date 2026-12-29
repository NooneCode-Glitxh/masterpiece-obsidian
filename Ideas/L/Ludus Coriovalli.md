---
type: idea
words: 215
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1392157163"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-18
made: build.py
aliases:
  - "Ludus Coriovalli"
---

# Ludus Coriovalli

**Ludus Coriovalli** (en) is a stone artefact with carvings possibly representing a board game played during the time of the Roman Empire. It was discovered at the archaeological site of Coriovallum located in the modern day city of Heerlen in the Netherlands, where it was moved to the Het Romeins Museum. Wear found on the stone possibly evidences the use of game pieces, several of which have been uncovered at the site. While it has been suggested that the stone may not be a board game, but rather something else such as an architectural drawing, a lack of similar examples have discouraged this theory.

With the [[General game playing|general game playing]] software Ludii referencing similar games, researchers used artificial intelligence to play the game using various possible rulesets, following the wear patterns to represent where objects would have moved. According to the study, the most likely gameplay result was a two-player blocking game in which one player uses two pieces on one end of the board, while the other player attempts to block their moves with four pieces on the opposite end; although it is possibly that multiple variations were played. Before this, the earliest known example of a blocking game appeared during the medieval period. Based off this, it is possible that they originated centuries earlier.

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

- This Ancient Roman Game Board Was a Mystery. Researchers Used A.I. to Figure Out How to Play, Smithsonian Magazine: <https://www.smithsonianmag.com/smart-news/this-ancient-roman-game-board-was-a-mystery-researchers-used-ai-to-figure-out-how-to-play-180988266/>
- Mystery stone is actually ancient Roman board game, Popular Science: <https://www.popsci.com/science/ancient-roman-board-game-mystery/>
- Ludus Coriovalli: using artificial intelligence-driven simulations to identify rules for an ancient board game: <https://www.cambridge.org/core/journals/antiquity/article/ludus-coriovalli-using-artificial-intelligencedriven-simulations-to-identify-rules-for-an-ancient-board-game/E5644BD43F8A5DC86DD1183A3E645ED9>

---
Text from Wikipedia, "Ludus Coriovalli", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392157163), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
