---
type: idea
words: 484
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1381306873"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-21
made: build.py
aliases:
  - "Client-side prediction"
---

# Client-side prediction

**Client-side prediction** is a network programming technique used in video games intended to conceal negative effects of high latency connections. The technique attempts to make the player's input feel more instantaneous while governing the player's actions on a remote server.

The process of client-side prediction refers to having the client locally react to user input before the server has acknowledged the input and updated the game state. So, instead of the client only sending control input to the server and waiting for an updated game state in return, the client also, in parallel with this, predicts the game state locally, and gives the user feedback without awaiting an updated game state from the server.

Client-side prediction reduces latency problems, since there no longer will be a delay between input and client-side visual feedback due to network ping times. However, it also introduces a desynchronization of the client and server game states, which needs to be handled to keep the game playable. Usually, the desync is corrected when the client receives the updated game state, but as instantaneous correction would lead to "snapping", there are usually some "smoothing" algorithms involved. For example, one common smoothing algorithm would be to check each visible object's client-side location to see if it is within some error epsilon of its server-side location. If not, the client-side's information is updated to the server-side directly (snapped because of too much desynchronization). However, if the client-side location is not too far, a new position between the client-side and server-side is interpolated; this position is set to be within some small step delta from the client-side location, which is generally judged to be "small enough" to be unintrusive to the user.

Another solution to the desynchronization issue, commonly used in conjunction with client-side prediction, is called *server reconciliation*. The client includes a sequence number in every input sent to the server, and keeps a local copy. When the server sends an authoritative update to a client, it includes the sequence number of the last processed input for that client. The client accepts the new state, and reapplies the inputs not yet processed by the server, completely eliminating visible desynchronization issues in most cases.

The earliest known [[First-person shooter|first-person shooter]] to use client-side prediction is [[Duke Nukem 3D]], which had it built-in since the January 29, 1996 shareware release. The technique was also a prominent feature of *[[QuakeWorld]]*, the popular add-on to *[[Quake (video game)|Quake]]*. While network play was included in the original *Quake* game, it was optimized mainly for LAN play. Having had high-speed home connections (a rarity at the time), *Quake*'s designers assumed high bandwidth and low ping times, making online play frustrating for dial-up users. After a series of experiments in a long private beta, [[Id Software|id Software]] released *QuakeWorld* with a new predictive model that proved popular with both high and low latency players.

## See also

- Lag (online gaming)
- Rollback netcode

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

- Latency Compensating Methods in Client/Server In-game Protocol Design and Optimization: <http://web.cs.wpi.edu/~claypool/courses/4513-B03/papers/games/bernier.pdf>
- The Engine Room: Build, Future plc: <https://www.pressreader.com/uk/retro-gamer/20180614/281565176453517>
- Duke Nukem 3D (v1.5 CD Version) Source Code Release - April 1, 2003, Video Game Preservation: <https://github.com/videogamepreservation/dukenukem3d>

---
Text from Wikipedia, "Client-side prediction", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1381306873), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
