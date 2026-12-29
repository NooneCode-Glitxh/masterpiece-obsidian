---
type: idea
words: 150
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1384337908"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-07
made: build.py
aliases:
  - "GamePal"
---

# GamePal

**GamePal** was an online platform for players of massively multiplayer online (MMO) games to buy, sell and trade digital assets such as in-game currency, items, accounts, and power leveling services. The site was a neutral marketplace that supported player-to-player as well as direct selling for popular MMOs.

## History

GamePal emerged in June 2004 as a multi-feature platform for MMORPG players interested in digital asset trading. The buying and selling of in-game assets such as virtual currency is also a practice known as "real money trading" or RMT.

In June 2005, GamePal launched virtual account rental services. This allowed gamers to rent a high-level character and play as long as they like, then return the character for a different one or for a character in another game.

GamePal worked closely with companies such as [[IGE]], expanding their options to virtual account trading allowing the buying, trading and selling of accounts.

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

- "Upward Mobility" 26 June 2005. NY Times, The New York Times: <https://www.nytimes.com/2005/06/26/arts/upward-mobility.html>
- "Be a Gaming God for Dollars a Day" 23 June 2005. Wired, Wired: <https://www.wired.com/2005/06/be-a-gaming-god-for-dollars-a-day/>

---
Text from Wikipedia, "GamePal", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1384337908), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
