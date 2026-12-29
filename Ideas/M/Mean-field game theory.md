---
type: idea
words: 1159
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1388498672"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Mean-field game theory"
---

# Mean-field game theory

**Mean-field game theory** is the study of strategic decision making by small interacting agents in very large populations. It lies at the intersection of [[Game theory|game theory]] with stochastic analysis and control theory. The use of the term "mean field" is inspired by mean-field theory in physics, which considers the behavior of systems of large numbers of particles where individual particles have negligible impacts upon the system. In other words, each agent acts according to his minimization or maximization problem taking into account other agents’ decisions and because their population is large we can assume the number of agents goes to infinity and a representative agent exists.

In traditional [[Game theory|game theory]], the subject of study is usually a game with two players and discrete time space, and extends the results to more complex situations by induction. However, for games in continuous time with continuous states (differential games or stochastic differential games) this strategy cannot be used because of the complexity that the dynamic interactions generate. On the other hand with MFGs we can handle large numbers of players through the mean representative agent and at the same time describe complex state dynamics.

This class of problems was considered in the economics literature by Boyan Jovanovic and Robert W. Rosenthal, in the engineering literature by Minyi Huang, Roland Malhame, and Peter E. Caines and independently and around the same time by mathematicians Jean-Michel Lasry and Pierre-Louis Lions.

In continuous time a mean-field game is typically composed of a Hamilton–Jacobi–Bellman equation that describes the optimal control problem of an individual and a Fokker–Planck equation that describes the dynamics of the aggregate distribution of agents. Under fairly general assumptions it can be proved that a class of mean-field games is the limit as of an *N*-player Nash equilibrium.

A related concept to that of mean-field games is "mean-field-type control". In this case, a social planner controls the distribution of states and chooses a control strategy. The solution to a mean-field-type control problem can typically be expressed as a dual adjoint Hamilton–Jacobi–Bellman equation coupled with Kolmogorov equation. Mean-field-type game theory is the multi-agent generalization of the single-agent mean-field-type control.

## General form of a mean-field game

The following system of equations can be used to model a typical Mean-field game:

The basic dynamics of this set of Equations can be explained by an average agent's optimal control problem. In a mean-field game, an average agent can control their movement to influence the population's overall location by:

where is a parameter and is a standard Brownian motion. By controlling their movement, the agent aims to minimize their overall expected cost throughout the time period :

where is the running cost at time and is the terminal cost at time . By this definition, at time and position , the value function can be determined as:

Given the definition of the value function , it can be tracked by the Hamilton-Jacobi equation (1). The optimal action of the average players can be determined as . As all agents are relatively small and cannot single-handedly change the dynamics of the population, they will individually adapt the optimal control and the population would move in that way. This is similar to a Nash Equilibrium, in which all agents act in response to a specific set of others' strategies. The optimal control solution then leads to the Kolmogorov-Fokker-Planck equation (2).

## Finite State Games

A prominent category of mean field is games with a finite number of states and a finite number of actions per player. For those games, the analog of the Hamilton-Jacobi-Bellman equation is the Bellman equation, and the discrete version of the Fokker-Planck equation is the Kolmogorov equation. Specifically, for discrete-time models, the players' strategy is the Kolmogorov equation's probability matrix. In continuous time models, players have the ability to control the transition rate matrix.

A discrete mean field game can be defined by a tuple , where is the state space, the action set, the transition rate matrices, the initial state, the cost functions and a discount factor. Furthermore, a mixed strategy is a measurable function , that associates to each state and each time a probability measure on the set of possible actions. Thus is the probability that, at time a player in state takes action , under strategy . Additionally, rate matrices define the evolution over the time of population distribution, where is the population distribution at time .

## Linear-quadratic Gaussian game problem

From Caines (2009), a relatively simple model of large-scale games is the linear-quadratic Gaussian model. The individual agent's dynamics are modeled as a stochastic differential equation

where is the state of the -th agent, is the control of the -th agent, and are independent Wiener processes for all . The individual agent's cost is

The coupling between agents occurs in the cost function.

## General and applied use

The paradigm of Mean Field Games has become a major connection between distributed decision-making and stochastic modeling. Starting out in the stochastic control literature, it is gaining rapid adoption across a range of applications, including:

**a. Financial market**

Rene Carmona reviews applications in financial engineering and economics that can be cast and tackled within the framework of the MFG paradigm. Carmona argues that models in macroeconomics, contract theory, finance, …, greatly benefit from the switch to continuous time from the more traditional discrete-time models. He considers only continuous time models in his review chapter, including systemic risk, price impact, optimal execution, models for bank runs, high-frequency trading, and cryptocurrencies.

**b. Crowd motions**

MFG assumes that individuals are smart players which try to optimize their strategy and path with respect to certain costs (equilibrium with rational expectations approach). MFG models are useful to describe the anticipation phenomenon: the forward part describes the crowd evolution while the backward gives the process of how the anticipations are built. Additionally, compared to multi-agent microscopic model computations, MFG only requires lower computational costs for the macroscopic simulations. Some researchers have turned to MFG in order to model the interaction between populations and study the decision-making process of intelligent agents, including aversion and congestion behavior between two groups of pedestrians, departure time choice of morning commuters, and decision-making processes for autonomous vehicle.

**c. Control and mitigation of Epidemics**

Since the epidemic has affected society and individuals significantly, MFG and mean-field controls (MFCs) provide a perspective to study and understand the underlying population dynamics, especially in the context of the Covid-19 pandemic response. MFG has been used to extend the SIR-type dynamics with spatial effects or allowing for individuals to choose their behaviors and control their contributions to the spread of the disease. MFC is applied to design the optimal strategy to control the virus spreading within a spatial domain, control individuals’ decisions to limit their social interactions, and support the government’s nonpharmaceutical interventions.

## See also

- Aggregative game
- Complex adaptive system
- Differential game
- Evolutionary game theory
- Quantal response equilibrium
- Potential game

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

- Large investor trading impacts on volatility: <https://www.numdam.org/item/AIHPC_2007__24_2_311_0/>
- Mean field games: <https://basepub.dauphine.fr/handle/123456789/2263>
- Notes on Mean Field Games: <https://www.ceremade.dauphine.fr/~cardaliaguet/MFG20130420.pdf>
- Mean Field Games and Mean Field Type Control Theory, Springer-Verlag: <https://www.springer.com/gp/book/9781461485070>
- On a mean field game approach modeling congestion and aversion in pedestrian crowds: <https://basepub.dauphine.fr/handle/123456789/5946>

---
Text from Wikipedia, "Mean-field game theory", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388498672), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
