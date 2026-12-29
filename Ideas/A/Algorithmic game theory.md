---
type: idea
words: 880
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1388357108"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-27
made: build.py
aliases:
  - "Algorithmic game theory"
---

# Algorithmic game theory

**Algorithmic game theory** (**AGT**) is an interdisciplinary field at the intersection of [[Game theory|game theory]] and computer science, focused on understanding and designing algorithms for environments where multiple strategic agents interact. This research area combines computational thinking with economic principles to address challenges that emerge when algorithmic inputs come from self-interested participants.

In traditional algorithm design, inputs are assumed to be fixed and reliable. However, in many real-world applications—such as online auctions, internet routing, digital advertising, and resource allocation systems—inputs are provided by multiple independent agents who may strategically misreport information to manipulate outcomes in their favor. AGT provides frameworks to analyze and design systems that remain effective despite such strategic behavior.

The field can be approached from two complementary perspectives:

- *Analysis*: Evaluating existing algorithms and systems through game-theoretic tools to understand their strategic properties. This includes calculating and proving properties of Nash equilibria (stable states where no participant can benefit by changing only their own strategy), measuring price of anarchy (efficiency loss due to selfish behavior), and analyzing best-response dynamics (how systems evolve when players sequentially optimize their strategies).
- *Design*: Creating mechanisms and algorithms with both desirable computational properties and game-theoretic robustness. This sub-field, known as algorithmic mechanism design, develops systems that incentivize truthful behavior while maintaining computational efficiency.

Algorithm designers in this domain must satisfy traditional algorithmic requirements (such as *polynomial-time running time* and *good approximation ratio*) while simultaneously addressing incentive constraints that ensure participants act according to the system's intended design.

## History

### Nisan-Ronen: a new framework for studying algorithms

In 1999, the seminal paper of Noam Nisan and Amir Ronen drew the attention of the Theoretical Computer Science community to designing algorithms for selfish (strategic) users. As they claim in the abstract:

> We consider algorithmic problems in a distributed setting where the participants cannot be assumed to follow the algorithm but rather their own self-interest. As such participants, termed agents, are capable of manipulating the algorithm, the algorithm designer should ensure in advance that the agents’ interests are best served by behaving correctly.

Following notions from the field of mechanism design, we suggest a framework for studying such algorithms. In this model the algorithmic solution is adorned with payments to the participants and is termed a mechanism. The payments should be carefully chosen as to motivate all participants to act as the algorithm designer wishes. We apply the standard tools of mechanism design to algorithmic problems and in particular to the shortest path problem.

This paper coined the term algorithmic mechanism design and was recognized by the 2012 Gödel Prize committee as one of "three papers laying foundation of growth in Algorithmic Game Theory".

### Price of Anarchy

The other two papers cited in the 2012 Gödel Prize for fundamental contributions to Algorithmic Game Theory introduced and developed the concept of "Price of Anarchy".

In their 1999 paper "Worst-case Equilibria", Koutsoupias and Papadimitriou proposed a new measure of the degradation of system efficiency due to the selfish behavior of its agents: the ratio of between system efficiency at an optimal configuration, and its efficiency at the worst Nash equilibrium. (The term "Price of Anarchy" only appeared a couple of years later.)

## Areas of research

### Algorithmic mechanism design

[[Mechanism design]] is the subarea of economics that deals with optimization under incentive constraints. Algorithmic mechanism design considers the optimization of economic systems under computational efficiency requirements. Typical objectives studied include revenue maximization and social welfare maximization.

### Inefficiency of equilibria

The concepts of price of anarchy and price of stability were introduced to capture the loss in performance of a system due to the selfish behavior of its participants. The price of anarchy captures the worst-case performance of the system at equilibrium relative to the optimal performance possible. The price of stability, on the other hand, captures the relative performance of the best equilibrium of the system. These concepts are counterparts to the notion of approximation ratio in algorithm design.

### Complexity of finding equilibria

The existence of an equilibrium in a game is typically established using non-constructive fixed point theorems. There are no efficient algorithms known for computing Nash equilibria. The problem is complete for the complexity class PPAD even in 2-player games. In contrast, correlated equilibria can be computed efficiently using linear programming, as well as learned via no-regret strategies.

### Computational social choice

Computational social choice studies computational aspects of *social choice*, the aggregation of individual agents' preferences. Examples include algorithms and computational complexity of voting rules and coalition formation.

Other topics include:

- Algorithms for computing Market equilibria
- [[Fair division]]
- Multi-agent systems

And the area counts with diverse practical applications:

- Sponsored search auctions
- Spectrum auctions
- Cryptocurrencies
- Prediction markets
- Reputation systems
- Sharing economy
- Matching markets such as kidney exchange and school choice
- Crowdsourcing and peer grading
- Economics of the cloud

## Journals and newsletters

- ACM Transactions on Economics and Computation (TEAC)
- SIGEcom Exchanges

Algorithmic Game Theory papers are often also published in Game Theory journals such as GEB, Economics journals such as Econometrica, and Computer Science journals such as SICOMP.

## See also

- Auction Theory
- Computational social choice
- Gamification
- Load balancing (computing)
- [[Mechanism design]]
- Multi-agent system
- Voting in game theory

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

- ACM SIGACT Presents Gödel Prize for Research that Illuminated Effects of Selfish Internet Use: <http://www.acm.org/press-room/news-releases/2012/goedel-prize-2012>
- Worst-case Equilibria: <http://www.cs.berkeley.edu/~christos/nash.ps>
- Calibrated Learning and Correlated Equilibrium: <https://repository.upenn.edu/cgi/viewcontent.cgi?article=1008&context=statistics_papers>
- Handbook of Computational Social Choice: <http://procaccia.info/papers/comsoc.pdf>
- EC19 || 20th ACM Conference on Economics and Computation: <http://www.sigecom.org/ec19/callforpapers.html>

---
Text from Wikipedia, "Algorithmic game theory", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388357108), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
