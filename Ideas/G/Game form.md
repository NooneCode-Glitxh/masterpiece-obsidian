---
type: idea
words: 278
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1296434938"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-06-20
made: build.py
aliases:
  - "Game form"
---

# Game form

In [[Game theory|game theory]] and related fields, a **game form**, **game frame**, **ruleset**, or **outcome function** is the set of rules that govern a game and determine its outcome based on each player's choices. A game form differs from a game in that it does not stipulate the utilities or payoffs for each agent.

Mathematically, a game form can be defined as a mapping going from an *action* *space*—which describes all the possible moves a player can make—to an *outcome space*. The action space is also often called a *message space* when the actions consist of providing information about beliefs or preferences, in which case it is called a **direct mechanism**. For example, an electoral system is a game form mapping a message space consisting of ballots to a winning candidate (the outcome). Similarly, an auction is a game form that takes each bidder's price and maps them to both a winner and a set of payments by the bidders.

Often, a game form is a set of rules or institutions designed to implement some normative goal (called a social choice function), by motivating agents to act in a particular way through an appropriate choice of incentives. Then, the game form is called an **implementation** or **[[Mechanism design|mechanism]]**. This approach is widely used in the study of auctions and electoral systems.

The social choice function represents the desired outcome or goal of the game, such as maximizing social welfare or achieving a fair allocation of resources. The [[Mechanism design|mechanism design]]er's task is to design the game form in such a way that when each player plays their best response (i.e. behaves strategically), the resulting equilibrium implements the desired social choice function.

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

- Mechanism Design in the Presence of a Pre-Existing Game: <https://ideas.repec.org//p/qsh/wpaper/240431.html>
- Mechanism design with a restricted action space: <https://www.sciencedirect.com/science/article/pii/S0899825613000481>
- Straightforwardness of Game Forms with Lotteries as Outcomes: <https://www.jstor.org/stable/1914235>
- Game Theory with Engineering Applications: <https://ocw.mit.edu/courses/6-254-game-theory-with-engineering-applications-spring-2010/12d5d265886971f472cdcead234687dd_MIT6_254S10_lec01.pdf>

---
Text from Wikipedia, "Game form", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1296434938), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
