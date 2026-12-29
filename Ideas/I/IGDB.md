---
type: idea
words: 254
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1385870041"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-15
made: build.py
aliases:
  - "IGDB"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/19/IGDB_logo.svg/500px-IGDB_logo.svg.png"
---

# IGDB

![IGDB|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/1/19/IGDB_logo.svg/500px-IGDB_logo.svg.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IGDB_logo.svg)*

The **Internet Game Database** (**IGDB**) is an online database about video games launched in 2014. It was acquired by [[Twitch (service)|Twitch]], a subsidiary of Amazon, in 2019, to use for Twitch's search and discoverability features.

## Overview

The IGDB lists details about video games and their [[Video game developer|companies]], crew and cast. Similar to Amazon's Internet Movie Database, IGDB's content is user focused, letting registered users rate, list and review games. Users can also edit and create pages, which are published after being validated by IGDB's employees.

## History

IGDB was founded by Christian Frithiof after he first got the idea in 2010 and was able to gather a team. A beta version containing around 200 games was launched in 2014. In August 2015, IGDB introduced a developer API free for non-commercial and commercial usage.

In 2016, IGDB secured their first investment which allowed its employees to work full time and relocate to Gothenburg, Sweden. As of 2020 IGDB has their own office, with a branch in USA and 11 employees working remote from various countries.

On September 17, 2019, IGDB was acquired by [[Twitch (service)|Twitch]], a livestreaming video platform owned by Twitch Interactive, a subsidiary of Amazon. Twitch use IGDB's database to feed its search and discovery functions.

As of March 2023, IGDB has 99,000 members and encompasses 428,000 games (of which 196,500 are [[Downloadable content|DLCs]] and re-releases), 44,300 companies and 217,000 people as well as over 1.1 million reviews, screenshots and videos.

## See also

- MobyGames – game database launched in 1999 with extensive credits data.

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

- About IGDB, IGDB: <https://www.igdb.com/about>
- About IGDB, IGDB: <https://next.igdb.com/about>
- Twitch acquires Internet Gaming Database, Gamereactor UK: <https://www.gamereactor.eu/twitch-acquires-internet-gaming-database/>
- Twitch acquires Internet Gaming Database, GamesIndustry.biz: <https://www.gamesindustry.biz/articles/2019-09-18-twitch-acquires-internet-gaming-database>
- Twitch Acquires Gaming Database Website IGDB, PCMag UK: <https://uk.pcmag.com/twitchtv/122628/twitch-acquires-gaming-database-website-igdb>
- Twitch makes a play to improve discoverability with IGDB acquisition, finance.yahoo.com: <https://finance.yahoo.com/news/twitch-makes-play-improve-discoverability-210100349.html>
- Twitch acquires gaming database site IGDB to improve its search and discovery features, TechCrunch: <http://techcrunch.com/2019/09/17/twitch-acquires-gaming-database-site-igdb-to-improve-its-search-and-discovery-features/>

---
Text from Wikipedia, "IGDB", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1385870041), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
