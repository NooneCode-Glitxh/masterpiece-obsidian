---
type: idea
words: 547
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1369343751"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-08-14
made: build.py
aliases:
  - "Fictitious play"
---

# Fictitious play

In [[Game theory|game theory]], **fictitious play** is a learning rule that describes how players might learn over time in repeated strategic interactions. In fictitious play, each player assumes that opponents are using stationary (possibly mixed) strategies, and responds optimally to the historical empirical distribution of their opponents' past actions. Specifically, at each round, a player calculates the empirical frequency of each strategy their opponents have played in previous rounds and selects their own [[Best response|best response]] to these frequencies.

This approach provides a simple model of [[Bounded rationality|bounded rationality]] in which players gradually learn about their strategic environment through repeated observation. Fictitious play converges to Nash equilibrium in several important classes of games, including zero-sum games, potential games, and games with [[Strategic dominance|dominant strategies]]. However, the method has notable limitations when opponents employ non-stationary or adaptive strategies. For example, if an opponent conditions their play on the fictitious player's recent moves or deliberately exploits the predictable nature of the best-response pattern, the fictitious play approach may fail to converge or may be systematically exploited.

It was first introduced by mathematician George W. Brown in 1951.

## History

Brown first introduced fictitious play as an explanation for Nash equilibrium play. He imagined that a player would "simulate" play of the game in their mind and update their future play based on this simulation; hence the name *fictitious* play. In terms of current use, the name is a bit of a misnomer, since each play of the game actually occurs. The play is not exactly fictitious.

## Convergence properties

In fictitious play, strict Nash equilibria are absorbing states. That is, if at any time period all the players play a Nash equilibrium, then they will do so for all subsequent rounds. (Fudenberg and Levine 1998, Proposition 2.1) In addition, if fictitious play converges to any distribution, those probabilities correspond to a Nash equilibrium of the underlying game. (Proposition 2.2)

Therefore, the interesting question is, under what circumstances does fictitious play converge? The process will converge for a 2-person game if:
1. Both players have only a finite number of strategies and the game is zero sum (Robinson 1951)
1. The game is solvable by iterated elimination of strictly dominated strategies (Nachbar 1990)
1. The game is a potential game (Monderer and Shapley 1996-a,1996-b)
1. The game has generic payoffs and is 2 × *N* (Berger 2005)

Fictitious play does not always converge, however. Shapley (1964) proved that in the game pictured here (a nonzero-sum version of Rock, Paper, Scissors), if the players start by choosing *(a, B)*, the play will cycle indefinitely.

## Terminology

Berger (2007) states that "what modern game theorists describe as 'fictitious play' is not the learning process that George W. Brown defined in his 1951 paper": Brown's "original version differs in a subtle detail..." in that modern usage involves the players updating their beliefs *simultaneously*, whereas Brown described the players updating *alternatingly*. Berger then uses Brown's original form to present a simple and intuitive proof of convergence in the case of two-player nondegenerate ordinal potential games.

The term "fictitious" had earlier been given another meaning in game theory. Von Neumann and Morgenstern [1944] defined a "fictitious player" as a player with only one strategy, added to an *n*-player game to turn it into a (*n* + 1)-player zero-sum game.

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

---
Text from Wikipedia, "Fictitious play", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1369343751), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
