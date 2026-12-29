---
type: idea
words: 534
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1328017552"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-12-17
made: build.py
aliases:
  - "Strategic complements"
---

# Strategic complements

In economics and [[Game theory|game theory]], the decisions of two or more players are called **strategic complements** if they mutually reinforce one another, and they are called **strategic substitutes** if they mutually offset one another. These terms were originally coined by Bulow, Geanakoplos, and Klemperer (1985).

To see what is meant by 'reinforce' or 'offset', consider a situation in which the players all have similar choices to make, as in the paper of Bulow et al., where the players are all imperfectly competitive firms that must each decide how much to produce. Then the production decisions are strategic complements if an increase in the production of one firm increases the marginal revenues of the others, because that gives the others an incentive to produce more too. This tends to be the case if there are sufficiently strong aggregate increasing returns to scale and/or the demand curves for the firms' products have a sufficiently low own-price elasticity. On the other hand, the production decisions are strategic substitutes if an increase in one firm's output decreases the marginal revenues of the others, giving them an incentive to produce less.

According to Russell Cooper and Andrew John, strategic complementarity is the basic property underlying examples of multiple equilibria in coordination games.

## Calculus formulation

Mathematically, consider a symmetric game with two players that each have payoff function , where represents the player's own decision, and represents the decision of the other player. Assume is increasing and concave in the player's own strategy . Under these assumptions, the two decisions are strategic complements if an increase in each player's own decision raises the marginal payoff of the other player. In other words, the decisions are strategic complements if the second derivative is positive for . Equivalently, this means that the function is supermodular.

On the other hand, the decisions are strategic substitutes if is negative, that is, if is submodular.

## Example

In their original paper, Bulow et al. use a simple model of competition between two firms to illustrate their ideas.

The revenue for firm x with production rates is given by

while the revenue for firm y with production rate in market 2 is given by

At any interior equilibrium, , we must have

Using vector calculus, geometric algebra, or differential geometry, Bulow et al. showed that the sensitivity

of the Cournot equilibrium to changes in can be calculated in terms of second partial derivatives

of the payoff functions:

When ,

This, as price is increased in market 1, Firm x sells more in market 1 and less in market 2, while firm y sells more in market 2. If the Cournot equilibrium of this model is calculated explicitly, we find

## Supermodular games

A game with strategic complements is also called a **supermodular game**. This was first formalized by Topkis, and studied by Vives. There are efficient algorithms for finding pure-strategy Nash equilibria in such games.

Supermodular games are a particularly important and well-behaved class of games because the principle of strategic complementarity ensures that players' [[Best response|best response]] functions are monotonic (non-decreasing).

## See also

- Supermodular
- Coordination game
- Coordination failure (economics)
- Uniqueness or multiplicity of equilibrium
- Multiplier (economics)
- Aggregative game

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

- Multimarket Oligopoly: Strategic Substitutes and Complements: <https://www.jstor.org/stable/1832005>
- Equilibrium Points in Nonzero-Sum n -Person Submodular Games: <http://epubs.siam.org/doi/10.1137/0317054>
- Nash equilibrium with strategic complementarities: <https://dx.doi.org/10.1016/0304-4068%2890%2990005-T>
- Finding all equilibria in games of strategic complements: <https://www.sciencedirect.com/science/article/pii/S0022053106001086>

---
Text from Wikipedia, "Strategic complements", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1328017552), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
