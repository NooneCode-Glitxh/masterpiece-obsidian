---
type: idea
words: 1266
sources: 11
source: "https://en.wikipedia.org/w/index.php?oldid=1389196712"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-02
made: build.py
aliases:
  - "Top trading cycle"
---

# Top trading cycle

**Top trading cycle (TTC)** is an algorithm for trading indivisible items without using money. It was developed by David Gale and published by Herbert Scarf and Lloyd Shapley.

## Housing market

The basic TTC algorithm is illustrated by the following house allocation problem. There are students living in the student dormitories. Each student lives in a single house. Each student has a preference relation on the houses, and some students prefer the houses assigned to other students. This may lead to mutually-beneficial exchanges. For example, if student 1 prefers the house allocated to student 2 and vice versa, both of them will benefit by exchanging their houses. The goal is to find a core-stable allocation – a re-allocation of houses to students, such that all mutually-beneficial exchanges have been realized (i.e., no group of students can together improve their situation by exchanging their houses).

The algorithm works as follows.
1. Ask each agent to indicate his "top" (most preferred) house.
1. Draw an arrow from each agent to the agent, denoted , who holds the top house of .
1. Note that there must be at least one cycle in the graph (this might be a cycle of length 1, if some agent currently holds his own top house). Implement the trade indicated by this cycle (i.e., reallocate each house to the agent pointing to it), and remove all the involved agents from the graph.
1. If there are remaining agents, go back to step 1.

The algorithm must terminate, since in each iteration we remove at least one agent. It can be proved that this algorithm leads to a core-stable allocation.

For example, suppose the agents' preference ordering is as follows (where only the at most 4 top choices are relevant):

In the first iteration, the only top-trading-cycle is {3} (it is a cycle of length 1), so agent 3 keeps his current house and leaves the market.

In the second iteration, agent 1's top house is 2 (since house 3 is unavailable). Similarly, agent 2's top house is 5 and agent 5's top house is 1. Hence, {1,2,5} is a top-trading-cycle. It is implemented: agent 1 gets house 2, agent 2 gets house 5 and agent 5 gets house 1. These three agents leave the market.

In the third iteration, the top-trading-cycle {4,6} is, so agents 4 and 6 exchange their houses. There are no more agents left, so the game is over. The final allocation is:

This allocation is core-stable, since no coalition can improve its situation by mutual exchange.

The same algorithm can be used in other situations, for example: suppose there are 7 doctors that are assigned to night-shifts; each doctor is assigned to a night-shift in one day of the week. Some doctors prefer the shifts given to other doctors. The TTC algorithm can be used here to attain a maximal mutually-beneficial exchange.

## Properties

TTC is a truthful mechanism. This was proved by Alvin Roth.

When the preferences are strict (there are no indifferences), TTC always finds a strictly Pareto-efficient allocation. Moreover, it always finds a core-stable allocation. Moreover, with strict preferences, there is a unique core-stable allocation, and it is the one found by TTC.

In the strict preferences domain, TTC is the only mechanism that satisfies Individual rationality, Pareto efficiency and Strategy-proofness.

## Preferences with indifferences

The original TTC algorithm assumed that the preferences are strict, so that each agent always has a single top house. In realistic settings, agents may be indifferent between houses, and an agent may have two or more top houses. Several different algorithms have been suggested for this setting. They were later generalized in several ways. The general scheme is as follows.

1. Ask each agent to indicate *all* his top houses.
1. Construct the *TTC-graph G*: a directed graph in which each agent points to *all* agents who hold his top houses.
1. Repeat:
1. * Analyze the strongly connected components of *G*.
1. * Identify the *sinks* - the components with no outgoing edges (there is at least one).
1. * Identify the *terminal sinks* - the sinks in which each agent owns one of his top choices.
1. ** If there are no terminal sinks - break and go to step 4.
1. ** Otherwise, for each terminal sink *S*: permanently assign each agent in *S* to his current house, remove them from the market, update the TTC graph, and go back to step 3.
1. Select a set of disjoint trading cycles, using a pre-determined selection rule. Implement the trade indicated by these cycles.
1. If there are remaining agents, go back to step 1.

The mechanisms differ in the selection rule used in Step 4. The selection rule should satisfy several conditions:

- Uniqueness: the rule selects, for each agent, a unique house from among his top houses.
- Termination: the algorithm using the rule is guaranteed to terminate.
- Persistence: in the reduced graph obtained by the rule, each directed path ending at an unsatisfied agent *i* (an agent who does not hold a top house) is *persistent* - the path remains in the graph until agent *i* leaves the market or trades his house.
- Independence of unsatisfied agents: if agent *i* is unsatisfied, and two TTC graphs only differ in the edges outgoing from *i*, then the reduced TTC graphs only differ in the edge outgoing from *i*.

If the selection rule satisfies Uniqueness and Termination, the resulting mechanism yields an allocation that is Pareto-efficient and in the *weak core* (no subset of agents can get a strictly better house for all of them by trading among themselves). Weak core also implies that it is individually-rational. If, in addition, the selection rule satisfies Persistence, Independence of unsatisfied agents, and some other technical conditions, the resulting mechanism is [[Strategyproofness|strategyproof]].

A particular selection rule that satisfies these conditions is the Highest Priority Object (HPO) rule. It assumes a pre-determined priority-ordering on the houses. It works as follows.

- (a) Every unsatisfied agent points to the owner of the highest-priority house among his top houses. All unsatisfied agents are labeled.
- (b) From the unlabeled agents, consider the ones that have a top house owned by a labeled agent. Among them, pick the agent *i* who owns the highest-priority house. Make *i* point to a highest-priority house owned by a labeled agent. Label agent *i*.
- (c) If there are unlabeled agents, go back to (b).

When the rule terminates, each all agents are labeled, and every labeled agent has a unique outgoing edge. The rule guarantees that, at each iteration, all cycles contain at least one unsatisfied agent. Therefore, in each iteration, at least one new agent becomes satisfied. Therefore, the algorithm ends after at most *n* iterations. The run-time of each iteration is , where is the maximum size of an indifference class. Therefore, the total run-time is .

## Other extensions

The TTC algorithm has been extended in various ways.

1. A setting in which, in addition to students already living in houses, there are also new students without a house, and vacant houses without a student.

2. The *school choice* setting. The New Orleans Recovery School District adopted school choice version of TTC in 2012.

3. The *kidney exchange* setting: **Top Trading Cycles and Chains** (TTCC).

## Implementation in software packages

- R: The Top-Trading-Cycles algorithm for the housing market problem is implemented as part of the matchingMarkets package.
- API: The MatchingTools API provides a free application programming interface for the Top-Trading-Cycles algorithm.

## See also

- Exchange economy
- Housing market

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

- Strategy-proofness and the strict core in a market with indivisibilities: <https://doi.org/10.1007/BF01242849>
- A short proof for the characterization of the core in housing markets: <https://www.sciencedirect.com/science/article/pii/S0165176514004388>
- Exchange of indivisible goods and indifferences: The Top Trading Absorbing Sets mechanisms: <https://www.sciencedirect.com/science/article/pii/S0899825610001971>
- The difference indifference makes in strategy-proof allocation of objects: <https://www.sciencedirect.com/science/article/pii/S0022053112000713>
- Housing Markets with Indifferences: A Tale of Two Mechanisms: <https://ojs.aaai.org/index.php/AAAI/article/view/8239>
- School Choice: A Mechanism Design Approach: <https://dukespace.lib.duke.edu/dspace/bitstream/10161/2090/1/fulltext.pdf>
- Centralized enrollment in Recovery School District gets first tryout, The Times-Picayune: <https://www.nola.com/news/education/centralized-enrollment-in-recovery-school-district-gets-first-tryout/article_e4575979-70e0-5b81-ad7f-b87ef293795c.html>
- Kidney Exchange: <http://nrs.harvard.edu/urn-3:HUL.InstRepos:2580565>
- Analysis of Stable Matchings in R: Package matchingMarkets: <https://cran.at.r-project.org/web/packages/matchingMarkets/vignettes/matching.pdf>
- matchingMarkets: Analysis of Stable Matchings, R Project: <https://cran.at.r-project.org/web/packages/matchingMarkets/index.html>
- MatchingTools API: <https://matchingtools.com>

---
Text from Wikipedia, "Top trading cycle", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1389196712), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
