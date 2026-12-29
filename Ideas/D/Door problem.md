---
type: idea
words: 599
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1369913233"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-18
made: build.py
aliases:
  - "Door problem"
---

# Door problem

In [[Video game development|video game development]], the **door problem** is an analogy about [[Game design|game design]] that summarizes the contrast between the perceived simplicity of implementing a trivial feature and the actual difficult nature of the task that becomes more apparent in a development process. The term was coined in 2014 by Liz England, a game designer, while she was working for [[Insomniac Games]].

The door problem originally models the difficulty of game development, but its core principle can be applied to many disciplines and areas of work.

## Premise

In the original description of the analogy, Liz England justifies and explains the job requirements of a designer and how complex the job actually is compared to how the requirements are initially posed (making a door). She uses the idea of implementing a door into a video game as an analogy. While the task of putting a door in a video game may sound initially simple, the problem is revealed to be multifaceted, with many different issues to consider. Various questions about how the doors will be specifically implemented are posed. The questions range from mundane to logically complex, such as if there are any doors in the game at all up to how to handle [[Hidden-surface determination|culling]] and unloading areas behind a closed door. Liz England asserts that "[someone] has to solve The Door Problem, and that someone is a designer".

She adds onto her original explanation, adding how people with different job roles may approach implementing a door. During the process of [[Video game development|game development]], many people are involved, and each has their own specialties. For example, England lists how an audio engineer may consider the acoustics of the door opening and closing, while a quality assurance tester may think of the different ways that they can test or break the function of the door. England points out that a task may appear mundane but can have varying practical considerations depending on who specifically is working on it.

## Real-life examples

Many who have worked on game development before have expressed their frustration and experience with implementing doors, elevators, or other basic but complex gameplay elements or mechanics.

After the development of *[[The Last of Us Part II]]*, co-game director Kurt Margenau tweeted that adding doors to the game took the longest out of any other feature, adding that "[t]his stuff took a long time, and hopefully was worth it." He further elaborates, explaining how the [[Navigation mesh|navigation mesh]] changes and how different physical conditions affect the door (sprinting, walking, etc.). Neil Uchitel, an audio director also working for [[Naughty Dog]] added how he worked with the development team to "[make] it sound great in every case."

In an interview with The Verge, Pete Galbraith, a developer at [[Owlchemy Labs]], noted how there is a relatively high level of accuracy needed when animating the opening of a door in order for the player to believe the physics behind it.

Bill Gardner, a lead-level designer for

*[[BioShock Infinite]]*, related the problem to elevators instead of doors. When recalling the process of adding elevators to the game, he explained the various initial problems their developers ran into when implementing an elevator: handling the items beneath the elevator's car, moving the passengers around, or when the elevator's doors close.

Marcin Pieprzowski, a QA for *[[The Witcher 3 - Wild Hunt|The Witcher 3: Wild Hunt]]*, noted that during testing a door that would unlock after a boss was defeated, 12 different scenarios were discovered that would cause the door to not unlock when it was supposed to. Stephan Hövelbrinks noted that many *[[Assassin's Creed]]* games solve the problem by omitting doors entirely.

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

- "The Door Problem" – Liz England, lizengland.com: <https://lizengland.com/blog/2014/04/the-door-problem/>
- Doors. The Stuff of Nightmares (If Youre a Dev), Gamepressure.com: <https://www.gamepressure.com/editorials/why-are-game-developers-afraid-of-doors/z93ea>
- Why video game doors are so hard to get right, Vox: <https://www.vox.com/videos/22661048/video-game-development-door-difficulty-design>
- The Last of Us Part 2s director explains why doors are so dang hard, Polygon: <https://www.polygon.com/2021/3/9/22322089/the-last-of-us-part-2-co-game-director-doors-design>
- Why game developers cant get a handle on doors, The Verge: <https://www.theverge.com/22328169/game-development-doors-design-difficult>
- Putting Doors in Video Games Is a Nightmare, Say Developers, IGN: <https://www.ign.com/articles/putting-doors-in-video-games-is-a-nightmare-say-developers>
- Turns Out The Hardest Part of Making a Game Is...Everything, IGN: <https://www.ign.com/articles/turns-out-hardest-part-making-game-everything>
- Why game developers hate doors, PC Gamer: <https://www.pcgamer.com/why-game-developers-hate-doors/>

---
Text from Wikipedia, "Door problem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1369913233), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
