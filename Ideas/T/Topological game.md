---
type: idea
words: 1183
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1388909183"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-30
made: build.py
aliases:
  - "Topological game"
---

# Topological game

In mathematics, a **topological game** is an infinite game of [[Perfect information|perfect information]] played between two players on a topological space. Players choose objects with topological properties such as points, open sets, closed sets and open coverings. Time is generally discrete, but the plays may have transfinite lengths, and extensions to continuum time have been put forth. The conditions for a player to win can involve notions like topological closure and .

It turns out that some fundamental topological constructions have a natural counterpart in topological games; examples of these are the Baire property, Baire spaces, completeness and convergence properties, separation properties, covering and base properties, continuous images, Suslin sets, and singular spaces. At the same time, some topological properties that arise naturally in topological games can be generalized beyond a game-theoretic context: by virtue of this duality, topological games have been widely used to describe new properties of topological spaces, and to put known properties under a different light. There are also close links with selection principles.

The term *topological game* was first introduced by Claude Berge,

who defined the basic ideas and formalism in analogy with topological groups. A different meaning for *topological game*, the concept of “topological properties defined by games”, was introduced in the paper of Rastislav Telgársky,

and later "spaces defined by topological games";

this approach is based on analogies with matrix games, differential games and statistical games, and defines and studies topological games within topology. After more than 35 years, the term “topological game” became widespread, and appeared in several hundreds of publications. The survey paper of Telgársky

emphasizes the origin of topological games from the Banach–Mazur game.

There are two other meanings of topological games, but these are used less frequently.

- The term *topological game* introduced by Leon Petrosjan in the study of antagonistic pursuit–evasion games. The trajectories in these topological games are continuous in time.
- The games of Nash (the Hex games), the Milnor games (Y games), the Shapley games (projective plane games), and Gale's games (Bridg-It games) were called *topological games* by David Gale in his invited address [1979/80]. The number of moves in these games is always finite. The discovery or rediscovery of these topological games goes back to years 1948–49.

## Basic setup for a topological game

Many frameworks can be defined for infinite positional games of perfect information.

The typical setup is a game between two players, **I** and **II**, who alternately pick subsets of a topological space *X*. In the *n*th round, player **I** plays a subset *I**'n* of *X*, and player II responds with a subset *J**'n*. There is a round for every natural number *n*, and after all rounds are played, player **I** wins if the sequence

*I*0, *J*0, *I*1, *J*1,...

satisfies some property, and otherwise player **II** wins.

The game is defined by the target property and the allowed moves at each step. For example, in the Banach–Mazur game *BM*(*X*), the allowed moves are nonempty open subsets of the previous move, and player **I** wins if .

This typical setup can be modified in various ways. For example, instead of being a subset of *X*, each move might consist of a pair where and . Alternatively, the sequence of moves might have length some ordinal number other than ω.

### Definitions and notation

- A *play* of the game is a sequence of legal moves

*I*0, *J*0, *I*1, *J*1,...

The *result of a play* is either a win or a loss for each player.

- A *strategy* for player **P** is a function defined over every legal finite sequence of moves of **P**'s opponent. For example, a strategy for player **I** is a function *s* from sequences (*J*0, *J*1, ..., *J**'n*) to subsets of *X*. A game is said to be played *according to strategy s* if every player **P** move is the value of *s* on the sequence of their opponent's prior moves. So if *s* is a strategy for player **I, the play

is *according to strategy s*. (Here λ denotes the empty sequence of moves.)

- A strategy for player **P** is said to be *winning* if for every play according to strategy *s* results in a win for player **P**, for any sequence of legal moves by **P**'s opponent. If player **P** has a winning strategy for game *G*, this is denoted . If either player has a winning strategy for *G*, then *G* is said to be *determined.* It follows from the axiom of choice that there are non-determined topological games.
- A strategy for **P** is *stationary* if it depends only on the last move by **P**'s opponent; a strategy is ***Markov*** if it depends both on the last move of the opponent *and* on the ordinal number of the move.

## The Banach–Mazur game

The first topological game studied was the Banach–Mazur game, which is a motivating example of the connections between game-theoretic notions and topological properties.

Let *Y* be a topological space, and let *X* be a subset of *Y*, called the *winning set*. Player **I** begins the game by picking a nonempty open subset , and player **II** responds with a nonempty open subset . Play continues in this fashion, with players alternately picking a nonempty open subset of the previous play. After an infinite sequence of moves, one for each natural number, the game is finished, and **I** wins if and only if

The game-theoretic and topological connections demonstrated by the game include:

- **II** has a winning strategy in the game if and only if *X* is of the *first category* in *Y* (a set is of the first category or meagre if it is the countable union of nowhere-dense sets).
- If *Y* is a complete metric space, then **I** has a winning strategy if and only if *X* is comeagre in some nonempty open subset of *Y*.
- If *X* has the property of Baire in *Y*, then the game is determined.

## Other topological games

Some other notable topological games are:

- the binary game introduced by Ulam — a modification of the Banach–Mazur game;
- the Banach game — played on a subset of the real line;
- the Choquet game — related to siftable spaces;
- the point-open game — in which player **I** chooses points and player **II** chooses open neighborhoods of them;
- selection games — each round player **I** chooses a (topological) collection and **II** chooses a member or finite subset of that collection. See .

Many more games have been introduced over the years, to study, among others: the Kuratowski coreduction principle; separation and reduction properties of sets in close projective classes; Luzin sieves; invariant descriptive set theory; Suslin sets; the closed graph theorem; webbed spaces; MP-spaces; the axiom of choice; computable functions. Topological games have also been related to ideas in mathematical logic, model theory, infinitely-long formulas, infinite strings of alternating quantifiers, ultrafilters, partially ordered sets, and the chromatic number of infinite graphs.

For a longer list and a more detailed account see the 1987 survey paper of Telgársky.

## See also

- Topological puzzle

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

- Théorie des jeux à n personnes, Gauthier-Villars: <http://www.numdam.org/item/?id=MSM_1957__138__1_0>

---
Text from Wikipedia, "Topological game", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388909183), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
