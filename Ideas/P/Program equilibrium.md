---
type: idea
words: 840
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1385987900"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-16
made: build.py
aliases:
  - "Program equilibrium"
---

# Program equilibrium

**Program equilibrium** is a [[Game theory|game-theoretic]] [[Solution concept|solution concept]] for a scenario in which players submit computer programs to play the game on their behalf and the programs can read each other's source code. The term was introduced by Moshe Tennenholtz in 2004. The same setting had previously been studied by Preston McAfee, J. V. Howard and Ariel Rubinstein.

## Setting and definition

The program equilibrium literature considers the following setting. Consider a normal-form game as a base game. For simplicity, consider a two-player game in which and are the sets of available strategies and and are the players' utility functions. Then we construct a new (normal-form) *program game* in which each player chooses a computer program . The payoff (utility) for the players is then determined as follows. Each player's program is run with the other program as input and outputs a strategy for Player . For convenience one also often imagines that programs can access their own source code. Finally, the utilities for the players are given by for , i.e., by applying the utility functions for the base game to the chosen strategies.

One has to further deal with the possibility that one of the programs doesn't halt. One way to deal with this is to restrict both players' sets of available programs to prevent non-halting programs.

A program equilibrium is a pair of programs that constitute a Nash equilibrium of the program game. In other words, is a program equilibrium if neither player can deviate to an alternative program such that their utility is higher in than in .

Instead of programs, some authors have the players submit other kinds of objects, such as logical formulas specifying what action to play depending on an encoding of the logical formula submitted by the opponent.

## Different mechanisms for achieving cooperative program equilibrium in the Prisoner's Dilemma

Various authors have proposed ways to achieve cooperative program equilibrium in the Prisoner's Dilemma.

### Cooperation based on syntactic comparison

Multiple authors have independently proposed the following program for the Prisoner's Dilemma:

**algorithm** CliqueBot(opponent_program):

**if** opponent_program == this_program **then**

**return** Cooperate

**else**

**return** Defect

If both players submit this program, then the if-clause will resolve to true in the execution of both programs. As a result, both programs will cooperate. Moreover, (CliqueBot,CliqueBot) is an equilibrium. If either player deviates to some other program that is different from CliqueBot, then the opponent will defect. Therefore, deviating to can at best result in the payoff of mutual defection, which is worse than the payoff of mutual cooperation.

This approach has been criticized for being fragile. If the players fail to coordinate on the exact source code they submit (for example, if one player adds an extra space character), both programs will defect. The development of the techniques below is in part motivated by this fragility issue.

### Proof-based cooperation

Another approach is based on letting each player's program try to prove something about the opponent's program or about how the two programs relate. One example of such a program is the following:

**algorithm** FairBot(opponent_program):

**if** there is a proof that opponent_program(this_program) = Cooperate **then**

**return** Cooperate

**else**

**return** Defect

Using Löb's theorem it can be shown that when both players submit this program, they cooperate against each other. Moreover, if one player were to instead submit a program that defects against the above program, then (assuming consistency of the proof system is used) the if-condition would resolve to false and the above program would defect. Therefore, (FairBot,FairBot) is a program equilibrium as well.

### Cooperating with ε-grounded simulation

Another proposed program is the following:

**algorithm** GroundedFairBot(opponent_program):

With probability :

**return** Cooperate

**return** opponent_program(this_program)

Here is a small positive number.

If both players submit this program, then they terminate almost surely and cooperate. The expected number of steps to termination is given by the geometric series. Moreover, if both players submit this program, neither can profitably deviate, assuming is sufficiently small, because defecting with probability would cause the opponent to defect with probability .

## Folk theorem

We here give a theorem that characterizes what payoffs can be achieved in program equilibrium.

The theorem uses the following terminology: A pair of payoffs is called *feasible* if there is a pair of (potentially mixed) strategies such that for both players . That is, a pair of payoffs is called feasible if it is achieved in some strategy profile. A payoff is called *individually rational* if it is better than that player's minimax payoff; that is, if , where the minimum is over all mixed strategies for Player .

**Theorem** (folk theorem for program equilibrium): Let G be a base game. Let be a pair of real-valued payoffs. Then the following two claims are equivalent:
- The payoffs are feasible and individually rational.
- There is a program equilibrium that achieves payoffs .

The result is referred to as a *folk theorem* in reference to the so-called folk theorems (game theory) for repeated games, which use the same conditions on equilibrium payoffs .

## See also

- [[Superrationality]]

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

- Effective Computability in Economic Decisions: <https://mc4f.ee/Papers/PDF/EffectiveComputability.pdf>
- Definable and Contractible Contracts, The Econometric Society: <http://discovery.ucl.ac.uk/15001/1/15001.pdf>

---
Text from Wikipedia, "Program equilibrium", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1385987900), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
