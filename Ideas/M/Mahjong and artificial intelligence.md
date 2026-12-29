---
type: idea
words: 373
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1288266049"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-05-01
made: build.py
aliases:
  - "Mahjong and artificial intelligence"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fa/Japanese_Mahjong_Set.jpg/500px-Japanese_Mahjong_Set.jpg"
---

# Mahjong and artificial intelligence

![Mahjong and artificial intelligence|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fa/Japanese_Mahjong_Set.jpg/500px-Japanese_Mahjong_Set.jpg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Japanese_Mahjong_Set.jpg)*

Mahjong is a relatively complex four-player game with multiple variants played all around the world. When developing a mahjong-related artificial intelligence (AI), there are several factors researchers must consider; an AI must take into account its own hand as well as what it infers about the other players' hands utilizing the information available. Researchers have developed several mahjong-related AI models with various applications.

## *Shanten* and *kabe*

Researchers noticed that the current AI models that existed purely to calculate the *shanten* of a hand did not account for the discarded tiles. These researchers developed the *Block Deficiency Model*, an AI that would calculate the *shanten* of the hand taking *Kabe*, tiles that are all used or discarded, into account.

## Scoring

### Scoring rules

Japanese mahjong has complex scoring rules; in general, the number of points a hand is worth will be calculated from the *fu* and *han* of the hand. *Han* is gained from *dora* and *yaku*. *Honba* must also be considered; each *honba* adds 300 points to the next winning hand. AI is being developed to do these calculations.

### Recognizing the score with AI

Researchers took note of the complexity involved in mahjong's scoring system and attempted to make an AI that could recognize the components of a winning hand and calculate the score with the goal of helping people restrained by their old age. Because this AI model attempted to recognize tiles in real life instead of on a computer, some tiles were misidentified.

## Playing mahjong

### Single-player mahjong

Researchers decided to make an AI model that played a "simplified", single-player variant of mahjong; this model was intended to provide a framework for other models to use. They considered their model "greedy" because it only focused on winning itself. The researchers later added a second player, but ended the game after one hand; to maximize its expected score, the AI would have to consider the speed and value of the hand it would like to achieve.

### *Suphx*

Researchers developed *Suphx* with the intention to make an AI model that could play Japanese mahjong competitively . *Suphx* was able to achieve the second highest rank on Tenhou.net, but was not permitted to play in the highest ranking room.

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

- Rules for Japanese Mahjong, European Mahjong Association: <http://mahjong-europe.org/portal/images/docs/Riichi-rules-2016-EN.pdf>
- Calculation of Mahjong Score using AI: <https://ieeexplore.ieee.org/document/9650049>

---
Text from Wikipedia, "Mahjong and artificial intelligence", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1288266049), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
