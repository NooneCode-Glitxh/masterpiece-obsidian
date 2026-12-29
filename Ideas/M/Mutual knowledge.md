---
type: idea
words: 397
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1379978053"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-13
made: build.py
aliases:
  - "Mutual knowledge"
---

# Mutual knowledge

**Mutual knowledge** in [[Game theory|game theory]] is information known by all participatory agents. However, unlike [[Common knowledge (logic)|common knowledge]], a related topic, mutual knowledge does not require that all agents are aware that this knowledge is mutual. All common knowledge is mutual knowledge, but not all mutual knowledge is common knowledge. Mutual knowledge can arise accidentally, due to a failure to design the game properly, so all players independently discover this mutual knowledge, or deliberately, due to the expected course of the game.

## The difference between mutual knowledge and common knowledge

The difference is crucial in a co-operation game. For example, in the game depicted below, with a random event determining the payoff matrix, both players, being fully [[Rational agent|rational]], presume the more likely option to have occurred. However, suppose each player separately finds out that the random number, which was created privately and which determines the payoff matrix, was 1. However, neither are told that the other player is also aware of this.

Player A presumes Player B is not aware the random number is 1. They then observe that if the random number is 2-100, the best choice for B is always b1. So they choose a2, which would give them the best possible payoff in this matrix. Symmetrically, Player B presumes Player A expects the random numbers 2-100 and chooses a1, so B chooses b2. As a result, the players had a final result of (1, a2, b2), with a payoff of 1 for both - the lowest possible payoff (total or individual).

Now suppose that it is common knowledge that the random number is 1 - that is, both players are also aware that the other player knows the random number is 1, in addition to knowing this themselves. Given this, the best choice for A is a1, with an average of 6.5, and the best choice for B is b1, with an average of 6.5 also, giving an outcome of (1, a1, b1) with a payoff of 8 for both - the highest possible total payoff.

Common knowledge tends to lead to co-operative behavior more often than purely mutual knowledge, which can often lead to anti-cooperative behavior as shown in the example above, as the participants are aware that the knowledge is mutual knowledge and can all decide on behalf of this knowledge. This works best in a symmetric game, like the left matrix below.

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

- Common Knowledge: <http://plato.stanford.edu/archives/spr2014/entries/common-knowledge/>
- The psychology of coordination and common knowledge.: <http://nrs.harvard.edu/urn-3:HUL.InstRepos:14330738>

---
Text from Wikipedia, "Mutual knowledge", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1379978053), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
