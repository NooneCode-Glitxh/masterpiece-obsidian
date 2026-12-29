---
type: idea
words: 2288
sources: 7
source: "https://en.wikipedia.org/w/index.php?oldid=1388809021"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-30
made: build.py
aliases:
  - "Stackelberg competition"
---

# Stackelberg competition

The **Stackelberg leadership model** is a strategic game in economics in which the leader firm moves first and then the follower firms move sequentially (hence, it is sometimes described as the **leader-follower game**). It is named after the German economist Heinrich Freiherr von Stackelberg who published *Marktform und Gleichgewicht (Market Structure and Equilibrium)* in 1934, which described the model. In [[Game theory|game theory]] terms, the players of this game are a *leader* and a *follower* and they compete on quantity. The Stackelberg leader is sometimes referred to as the Market Leader.

There are some further constraints upon the sustaining of a Stackelberg equilibrium. The leader must know *ex ante* that the follower observes its action. The follower must have no means of committing to a future non-Stackelberg leader's action and the leader must know this. Indeed, if the 'follower' could commit to a Stackelberg leader action and the 'leader' knew this, the leader's best response would be to play a Stackelberg follower action.

Firms may engage in Stackelberg competition if one has some sort of advantage enabling it to move first. More generally, the leader must have commitment power. Moving observably first is the most obvious means of commitment: once the leader has made its move, it cannot undo it—it is committed to that action. Moving first may be possible if the leader was the incumbent monopoly of the industry and the follower is a new entrant. Holding excess capacity is another means of commitment.

## Subgame perfect Nash equilibrium

The Stackelberg model can be solved to find the subgame perfect Nash equilibrium or equilibria (SPNE), i.e. the strategy profile that serves best each player, given the strategies of the other player and that entails every player playing in a Nash equilibrium in every [[Subgame|subgame]].

In very general terms, let the price function for the (duopoly) industry be . The price is simply a function of total (industry) output where the subscript represents the leader, represents the follower, and is the output of firm . Suppose firm has the cost structure . The model is solved by [[Solution concept|backward induction]]. The leader considers what the [[Best response|best response]] of the follower is, i.e. how it *will* respond once it has observed the quantity of the leader. The leader then picks a quantity that maximises its payoff, anticipating the predicted response of the follower. The follower actually observes this and in equilibrium picks the expected quantity as a response.

To calculate the SPNE, the [[Best response|best response functions]] of the follower must first be calculated (calculation moves 'backwards' because of backward induction).

The profit of firm (the follower) is revenue minus cost. Revenue is the product of price and quantity, and cost is given by the firm's cost structure, so profit is:

.

The best response is to find the value of that maximises given , i.e. given the output of the leader (firm ), the output that maximises the follower's profit is found. Hence, the maximum of with respect to is to be found. First differentiate with respect to and set to zero for maximisation:

The values of that satisfy this equation are the best responses. Now the best response function of the leader is considered. This function is calculated by considering the follower's output as a function of the leader's output, as just computed.

The profit of firm (the leader) is

,

where is the follower's quantity as a function of the leader's quantity, namely the function calculated above. The best response is to find the value of that maximises given , i.e. given the best response function of the follower (firm ), the output that maximises the leader's profit is found. Hence, the maximum of with respect to is to be found. First, differentiate with respect to and set this to zero for maximisation:

### Examples

The following example assumes a generalised linear demand structure

and imposes some restrictions on cost structures for simplicity's sake so the problem can be resolved.

and

for ease of computation.

The follower's profit is:

The maximisation problem resolves to (from the general case):

Consider the leader's problem:

Substituting for from the follower's problem:

The maximisation problem resolves to (from the general case):

Now solving for yields , the leader's optimal action:

This is the leader's best response to the reaction of the follower in equilibrium. The follower's actual quantity can now be found by feeding this into its reaction function calculated earlier:

The Nash equilibria are all . It is clear (if marginal costs are assumed to be zero – i.e. cost is essentially ignored) that the leader has a significant advantage. Intuitively, if the leader was no better off than the follower, it would simply adopt a Cournot competition strategy.

Plugging the follower's quantity , back into the leader's best response function will not yield . This is because once the leader has committed to an output and observed the followers, it always wants to reduce its output ex-post. However its inability to do so is what allows it to receive higher profits than under Cournot.

## Economic analysis

An extensive-form representation is often used to analyze the Stackelberg leader-follower model. Also referred to as a "decision tree", the model shows the combination of outputs and payoffs both firms have in the Stackelberg game.

The image on the left depicts in extensive form a Stackelberg game. The payoffs are shown on the right. This example is fairly simple. There is a basic cost structure involving only marginal cost (there is no fixed cost). The demand function is linear and price elasticity of demand is 1. However, it illustrates the leader's advantage.

The follower wants to choose to maximise its payoff . Taking the first order derivative and equating it to zero (for maximisation) yields

as the maximum value of .

The leader wants to choose to maximise its payoff . However, in equilibrium, it knows the follower will choose as above. So in fact the leader wants to maximise its payoff (by substituting for the follower's best response function). By differentiation, the maximum payoff is given by . Feeding this into the follower's best response function yields . Suppose marginal costs were equal for the firms (so the leader has no market advantage other than first move) and in particular . The leader would produce 2000 and the follower would produce 1000. This would give the leader a profit (payoff) of two million and the follower a profit of one million. Simply by moving first, the leader has accrued twice the profit of the follower. However, Cournot profits here are 1.78 million apiece (strictly, apiece), so the leader has not gained much, but the follower has lost. However, this is example-specific. There may be cases where a Stackelberg leader has huge gains beyond Cournot profit that approach monopoly profits (for example, if the leader also had a large cost structure advantage, perhaps due to a better production function). There may also be cases where the follower actually enjoys higher profits than the leader, but only because it, say, has much lower costs. This behaviour consistently work on duopoly markets even if the firms are asymmetrical.

## Credible and non-credible threats by the follower

If, after the leader had selected its equilibrium quantity, the follower deviated from the equilibrium and chose some non-optimal quantity it would not only hurt itself, but it could also hurt the leader. If the follower chose a much larger quantity than its best response, the market price would lower and the leader's profits would be stung, perhaps below Cournot level profits. In this case, the follower could announce to the leader before the game starts that unless the leader chooses a Cournot equilibrium quantity, the follower will choose a deviant quantity that will hit the leader's profits. After all, the quantity chosen by the leader in equilibrium is only optimal if the follower also plays in equilibrium. The leader is, however, in no danger. Once the leader has chosen its equilibrium quantity, it would be irrational for the follower to deviate because it too would be hurt. Once the leader has chosen, the follower is better off by playing on the equilibrium path. Hence, such a threat by the follower would not be credible.

However, in an (indefinitely) repeated Stackelberg game, the follower might adopt a punishment strategy where it threatens to punish the leader in the next period unless it chooses a non-optimal strategy in the current period. This threat may be credible because it could be rational for the follower to punish in the next period so that the leader chooses Cournot quantities thereafter.

## Stackelberg compared with Cournot

The Stackelberg and Cournot models are similar because in both competition is on quantity. However, as seen, the first move gives the leader in Stackelberg a crucial advantage. There is also the important assumption of [[Perfect information|perfect information]] in the Stackelberg game: the follower must observe the quantity chosen by the leader, otherwise the game reduces to Cournot. With imperfect information, the threats described above can be credible. If the follower cannot observe the leader's move, it is no longer irrational for the follower to choose, say, a Cournot level of quantity (in fact, that is the equilibrium action). However, it must be that there *is* imperfect information and the follower *is* unable to observe the leader's move because it is irrational for the follower not to observe if it can once the leader has moved. If it can observe, it will so that it can make the optimal decision. Any threat by the follower claiming that it will not observe even if it can is as uncredible as those above. This is an example of too much information hurting a player. In Cournot competition, it is the simultaneity of the game (the imperfection of knowledge) that results in neither player (*ceteris paribus*) being at a disadvantage.

### Game-theoretic considerations

As mentioned, imperfect information in a leadership game reduces to Cournot competition. However, some Cournot strategy profiles are sustained as Nash equilibria but can be eliminated as incredible threats (as described above) by applying the [[Solution concept|solution concept]] of subgame perfection. Indeed, it is the very thing that makes a Cournot strategy profile a Nash equilibrium in a Stackelberg game that prevents it from being subgame perfect.

Consider a Stackelberg game (i.e. one which fulfills the requirements described above for sustaining a Stackelberg equilibrium) in which, for some reason, the leader believes that whatever action it takes, the follower will choose a Cournot quantity (perhaps the leader believes that the follower is irrational). If the leader played a Stackelberg action, (it believes) that the follower will play Cournot. Hence it is non-optimal for the leader to play Stackelberg. In fact, its best response (by the definition of Cournot equilibrium) is to play Cournot quantity. Once it has done this, the best response of the follower is to play Cournot.

Consider the following strategy profiles: the leader plays Cournot; the follower plays Cournot if the leader plays Cournot and the follower plays Stackelberg if the leader plays Stackelberg and if the leader plays something else, the follower plays an arbitrary strategy (hence this actually describes several profiles). This profile is a Nash equilibrium. As argued above, on the equilibrium path play is a best response to a best response. However, playing Cournot would not have been the best response of the leader were it that the follower would play Stackelberg if it (the leader) played Stackelberg. In this case, the best response of the leader would be to play Stackelberg. Hence, what makes this profile (or rather, these profiles) a Nash equilibrium (or rather, Nash equilibria) is the fact that the follower would play non-Stackelberg if the leader were to play Stackelberg.

However, this very fact (that the follower would play non-Stackelberg if the leader were to play Stackelberg) means that this profile is not a Nash equilibrium of the subgame starting when the leader has already played Stackelberg (a subgame off the equilibrium path). If the leader has already played Stackelberg, the best response of the follower is to play Stackelberg (and therefore it is the only action that yields a Nash equilibrium in this subgame). Hence the strategy profile – which is Cournot – is not subgame perfect.

## Comparison with other oligopoly models

In comparison with other oligopoly models,

- The aggregate Stackelberg output is greater than the aggregate Cournot output, but less than the aggregate Bertrand output.
- The Stackelberg price is lower than the Cournot price, but greater than the Bertrand price.
- The Stackelberg consumer surplus is greater than the Cournot consumer surplus, but lower than the Bertrand consumer surplus.
- The aggregate Stackelberg output is greater than pure monopoly or cartel, but less than the perfectly competitive output.
- The Stackelberg price is lower than the pure monopoly or cartel price, but greater than the perfectly competitive price.

## Applications

The Stackelberg concept has been extended to dynamic Stackelberg games. With the addition of time as a dimension, phenomena not found in static games were discovered, such as violation of the principle of optimality by the leader.

In recent years, Stackelberg games have been applied in the security domain. In this context, the defender (leader) designs a strategy to protect a resource, such that the resource remains safe irrespective of the strategy adopted by the attacker (follower). Stackelberg differential games are also used to model supply chains and marketing channels. Other applications of Stackelberg games include heterogeneous networks, genetic privacy, robotics, autonomous driving, electrical grids, and integrated energy systems.

## See also

- Economic theory
- Cournot competition
- Bertrand competition
- Extensive form game
- Industrial organization
- Mathematical programming with equilibrium constraints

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

- Stackelberg on Monopolistic Competition: <https://www.journals.uchicago.edu/doi/10.1086/254962>
- On the Stackelberg strategy in nonzero-sum games: <http://link.springer.com/10.1007/BF00935665>
- Additional aspects of the Stackelberg strategy in nonzero-sum games: <http://link.springer.com/10.1007/BF00935561>
- A survey of Stackelberg differential game models in supply and marketing channels: <http://link.springer.com/10.1007/s11518-007-5058-2>
- E²M³: energy-efficient massive MIMO–MISO 5G HetNet using Stackelberg game: <https://link.springer.com/10.1007/s11227-021-03809-1>
- Stackelberg-based Coverage Approach in Nonconvex Environments, MIT Press: <https://www.mitpressjournals.org/doi/abs/10.1162/978-0-262-31709-2-ch066>
- Incentive-based coordination mechanism for distributed operation of integrated electricity and heat systems: <https://www.sciencedirect.com/science/article/pii/S0306261920317499>

---
Text from Wikipedia, "Stackelberg competition", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388809021), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
