---
type: idea
words: 311
sources: 9
source: "https://en.wikipedia.org/w/index.php?oldid=1388588424"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "WeGame"
---

# WeGame

**WeGame** is the primary gaming platform developed by the Chinese technology company Tencent. It serves as Tencent's flagship game portal, offering a wide range of games, digital distribution services, and community features for players.

## History

In April 2017, Tencent unveiled *WeGame* which will host games, content, and services from all over the world and will provide gaming info, purchases, downloads, live streaming and community services, creating an open ecosystem for gaming.

*WeGame* is an upgraded version of TGP (Tencent Games Platform) that has more than 200 million active users (compared to [[Steam (service)|Steam]]'s 125 million) and over 4.5 billion downloads, and is widely considered as a direct competitor to Steam.

The gaming platform will support both Chinese and global users through separate storefront and is due to go online on 1 September 2017. Tencent has stated that the platform will focus on PC and standalone games and will no longer host web or mobile games, and will provide support to small and indie companies.

Tencent launches Steam Link-like mobile streaming app for Android and iOS that lets users stream their desktop games from the PC storefront WeGame to a mobile device over wi-fi*.*

In February 2020, WeGame had an estimated 70 million monthly active users.

## WeGame X

In April 2019, Tencent launched the game distribution platform WeGame X for selling games internationally, without much fanfare. At the time of launch, it had only 17 games available in the store.

## Tencent Cloud Gaming Solution

Tencent Cloud Gaming Solution is a cloud-based game streaming service similar to Stadia or Xbox xCloud, which allows users to play games without any downloads required. Currently, the service is accessible only through the WeGame application. Tencent has restricted the launch to the Chinese market although it does have plans for international expansion. The cloud gaming service can also be accessed through the WeGame mobile app.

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

- Steam has a massive new competitor, Polygon: <https://www.polygon.com/2017/4/17/15326258/steam-competitor-tencent-games-platform-wegame-download>
- Chinese gaming giant Tencent is rebranding its digital store as WeGame, PC Gamer: <https://www.pcgamer.com/chinese-gaming-giant-tencent-is-rebranding-its-digital-store-as-wegame/>
- How Tencents WeGame is changing to compete with Steam in China, VentureBeat: <https://gamesbeat.com/how-tencents-wegame-is-changing-to-compete-with-steam-in-china/>
- Tencent launches PC game-streaming mobile app: <https://www.greenmangaming.com/newsroom/2019/07/17/tencent-launches-pc-game-streaming-mobile-app/>
- Tencent launches Steam Link-like mobile streaming app for WeGame, pocketgamer.biz: <https://www.pocketgamer.biz/asia/news/71192/tencent-launches-steam-link-like-mobile-streaming-app-for-wegame/>
- Tencent offers two-hour free trial for 55 PC games amid coronavirus outbreak, South China Morning Post: <https://www.scmp.com/tech/article/3050503/tencent-offers-two-hour-free-trial-55-pc-games-amid-coronavirus-outbreak>
- WeGame X is Out Globally: Tencent Launches the International Version of its Chinese Storefront, Game World Observer: <https://gameworldobserver.com/2019/04/08/tencent-launches-wegame-x-globally/>
- Tech in Asia - Connecting Asias startup ecosystem, www.techinasia.com: <https://www.techinasia.com/tencent-quietly-launches-wegame-store-china>
- Tencent launches its cloud services on WeGame in China, GamesIndustry.biz: <https://www.gamesindustry.biz/articles/2019-08-02-tencent-launches-its-cloud-services-on-wegame-in-china>

---
Text from Wikipedia, "WeGame", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388588424), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
