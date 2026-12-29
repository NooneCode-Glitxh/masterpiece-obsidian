---
type: idea
words: 190
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1361710619"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-29
made: build.py
aliases:
  - "Personalized video game"
---

# Personalized video game

A **personalized video game** is created for one specific player or a group of players usually as a luxury gift, similar to personalized books. It features real names, places and events from the recipient's life. Usual occasions for such games are birthdays, anniversaries, and engagement proposals.

## History

Personalized video games were given as luxury gifts almost from the beginning of the game industry. A famous example includes a game given in 2002 by Kevin Smith to Ben Affleck and Jennifer Lopez. In the game Lopez has to find and rescue Affleck, who has been kidnapped.

One of the first professional personalized video games service was created by Abdel Bounane in 2011 and was called Amuze Me. The costs of one game could run up to $67,000. “Amuse Me makes personalized games in one’s image, like having your portrait made by a painter,” said Florent Deloison, one of the service's game artists.

In 2014, Netherlands-based developer TinglyGames launched its Greeting Games, an online program that lets users customize and send casual games within digital greeting cards. Unlike Amuse Me, TinglyGames worked as a self-service and the games were not hand-made.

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

- Hollywood couple get personalized video game - Geek.com, Geek.com: <https://www.geek.com/games/hollywood-couple-get-personalized-video-game-550068/>
- Inspired by Your Life, a Custom-Designed Video Game, The New York Times: <https://www.nytimes.com/2011/11/22/arts/inspired-by-your-life-a-custom-designed-video-game.html>
- For Just $67,000, These Guys Will Make a Custom Video Game About Your Life, Kotaku: <https://kotaku.com/for-just-67-000-these-guys-will-make-a-custom-video-g-5861673>
- This will let you say Happy Birthday, Get Well Soon with a video game, Polygon: <https://www.polygon.com/2014/1/22/5333982/this-will-let-you-say-happy-birthday-get-well-soon-with-a-video-game>

---
Text from Wikipedia, "Personalized video game", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1361710619), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
