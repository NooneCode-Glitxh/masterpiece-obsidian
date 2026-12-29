---
type: idea
words: 2371
sources: 2
source: "https://en.wikipedia.org/w/index.php?oldid=1392214462"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-18
made: build.py
aliases:
  - "Martingale (probability theory)"
image: "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/44/HittingTimes1.png/500px-HittingTimes1.png"
---

# Martingale (probability theory)

![Martingale (probability theory)|360](https://thumb.wikimedia.org/wikipedia/commons/thumb/4/44/HittingTimes1.png/500px-HittingTimes1.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HittingTimes1.png)*

In probability theory, a **martingale** is a stochastic process in which the expected value of the next observation, given all prior observations, is equal to the most recent value. In other words, the conditional expectation of the next value, given the past, is equal to the present value. Martingales are used to model fair games, where future expected winnings are equal to the current amount regardless of past outcomes.

## History

Originally, *martingale* referred to a class of betting strategies that was popular in 18th-century France.

The historical development of the concept can be summarized as follows:
- The simplest of these strategies was designed for a game in which the gambler wins their stake if a coin comes up heads and loses it if the coin comes up tails.
- The strategy had the gambler double their bet after every loss so that the first win would recover all previous losses plus win a profit equal to the original stake.
- As the gambler's wealth and available time jointly approach infinity, their probability of eventually flipping heads approaches 1, which makes the martingale betting strategy seem like a sure thing.
- However, the exponential growth of the bets eventually bankrupts its users due to finite bankrolls. Stopped Brownian motion, which is a martingale process, can be used to model the trajectory of such games.
- The concept of the martingale in probability theory was introduced by Paul Lévy in 1934, though he did not formally name it.
- The term "martingale" was introduced later by , who also extended the definition to continuous martingales.
- Much of the original development of the theory was done by Joseph Leo Doob among others. Part of the motivation for that early work was to mathematically prove the impossibility of successful betting strategies in games of chance.

## Definitions

A basic definition of a discrete-time martingale is a discrete-time stochastic process (i.e., a sequence of random variables) that satisfies for any time :

That is, the conditional expected value of the next observation, given all the past observations, is equal to the most recent observation.

### Martingale sequences with respect to another sequence

More generally, a sequence is said to be a **martingale with respect to** another sequence if for all :

Similarly, a **continuous-time martingale with respect to** the stochastic process is a stochastic process such that for all :

This expresses the property that the conditional expectation of an observation at time , given all the observations up to time , is equal to the observation at time (provided that ). The second property implies that is measurable with respect to .

### General definition

In full generality, a stochastic process taking values in a Banach space with norm is a **martingale with respect to a filtration** **and probability measure** if:
- is a filtration of the underlying probability space ;
- is adapted to the filtration , i.e., for each in the index set , the random variable is a -measurable function;
- for each , lies in the *Lp* space , i.e.,

- for all and with and all ,

where denotes the indicator function of the event . In Grimmett and Stirzaker's *Probability and Random Processes*, this last condition is denoted as:

which is a general form of conditional expectation. This is also called the martingale property.

The property of being a martingale involves both the filtration *and* the probability measure (with respect to which the expectations are taken). It is possible that could be a martingale with respect to one measure but not another one; the Girsanov theorem offers a way to find a measure with respect to which an Itō process is a martingale.

In the Banach space setting the conditional expectation is also denoted in operator notation as .

## Examples of martingales

- An unbiased random walk, in any number of dimensions, is an example of a martingale. For example, consider a 1-dimensional random walk where at each time step a move to the right or left is equally likely.
- A gambler's fortune (capital) is a martingale if all the betting games which the gambler plays are fair. Suppose is the gambler's fortune after tosses of a fair coin, such that the gambler wins $1 if the coin toss outcome is heads and loses $1 if the outcome is tails. The gambler's conditional expected fortune after the next game, given the history, is equal to his present fortune.
- Let where is the gambler's fortune from the prior example. Then the sequence is a martingale. This can be used to show that the gambler's total gain or loss varies roughly between plus or minus the square root of the number of games played.
- de Moivre's martingale: Suppose the coin toss outcomes are unfair (biased), with probability of coming up heads and probability of tails. Let

with "+" in case of "heads" and "−" in case of "tails". Let

Then is a martingale with respect to . To show this:

- Pólya's urn contains a number of different-coloured marbles; at each iteration a marble is randomly selected from the urn and replaced with several more of that same colour. For any given colour, the fraction of marbles in the urn with that colour is a martingale.
- Likelihood-ratio testing in statistics: A random variable is thought to be distributed according either to probability density or to a different probability density . A random sample is taken. Let be the "likelihood ratio":

If is actually distributed according to the density rather than , then is a martingale with respect to .
- **Doob martingale:** Let be any random variable with a finite expected value, and let be a filtration. The sequence defined by is a martingale. This represents the sequentially updated best estimate of as more information becomes available.

- In an ecological community, the number of individuals of any particular species of fixed size is a function of time, and may be viewed as a sequence of random variables. This sequence is a martingale under the unified neutral theory of biodiversity and biogeography.
- In population genetics, the frequency of an allele in a population of fixed size evolving under genetic drift (with no mutation or selection) follows a martingale. This is a defining feature of the Wright–Fisher model.
- If is a Poisson process with intensity , then the compensated Poisson process is a continuous-time martingale with right-continuous/left-limit sample paths.
- **Exponential martingale:** If is a standard one-dimensional Brownian motion, then the process is a continuous-time martingale for any real parameter . This process plays a critical role in stochastic calculus and the Girsanov theorem for changing probability measures.
- **Wald's martingale:** If are independent and identically distributed random variables with moment-generating function , and their partial sums are denoted by , then the sequence is a martingale.
- **Asset pricing in mathematical finance:** By the fundamental theorem of asset pricing, in an arbitrage-free market, the discounted price of any tradable asset is a martingale under the risk-neutral measure. For example, if is a stock price and is the risk-free interest rate, then is a martingale under the equivalent martingale measure.
- A -dimensional process in some space is a martingale if each component is a one-dimensional martingale in .

## Submartingales, supermartingales, and relationship to harmonic functions

There are two generalizations of a martingale that include cases when the current observation is not necessarily equal to the future conditional expectation, but instead acts as an upper or lower bound on the conditional expectation.

These generalizations reflect the relationship between martingale theory and potential theory (the study of harmonic functions):
- Just as a continuous-time martingale satisfies for all , a harmonic function satisfies the partial differential equation where is the Laplacian operator.
- Given a Brownian motion process and a harmonic function , the resulting process is also a martingale.

**Submartingales:**
- A discrete-time **submartingale** is a sequence of integrable random variables satisfying:

- Likewise, a continuous-time submartingale satisfies:

- In potential theory, a subharmonic function satisfies . Any subharmonic function bounded above by a harmonic function for all points on the boundary of a ball is bounded above by the harmonic function inside the ball.
- Similarly, if a submartingale and a martingale have equivalent expectations for a given time, the history of the submartingale tends to be bounded above by the history of the martingale. Roughly speaking, the prefix "sub-" is consistent because the current observation is *less than* (or equal to) the conditional expectation. Consequently, the process tends to increase in future time.

**Supermartingales:**
- Analogously, a discrete-time **supermartingale** satisfies:

- Likewise, a continuous-time supermartingale satisfies:

- In potential theory, a superharmonic function satisfies .
- Roughly speaking, the prefix "super-" is consistent because the current observation is *greater than* (or equal to) the conditional expectation. Consequently, the process tends to decrease in future time.

### Examples of submartingales and supermartingales

- Every martingale is also a submartingale and a supermartingale. Conversely, any stochastic process that is *both* a submartingale and a supermartingale is a martingale.
- Consider again the gambler who wins $1 when a coin comes up heads and loses $1 when it comes up tails. Suppose now that the coin may be biased, coming up heads with probability .

 - If , the gambler on average neither wins nor loses money, and the fortune over time is a martingale.

 - If , the gambler loses money on average, and the fortune over time is a supermartingale.

 - If , the gambler wins money on average, and the fortune over time is a submartingale.
- A convex function of a martingale is a submartingale, by Jensen's inequality. For example, the square of the gambler's fortune in the fair coin game is a submartingale (which also follows from the fact that is a martingale). Similarly, a concave function of a martingale is a supermartingale.

## Martingales and stopping times

A stopping time with respect to a sequence of random variables is a random variable with the property that for each , the occurrence or non-occurrence of the event depends only on the values of . The intuition behind the definition is that at any particular time , you can look at the sequence so far and tell if it is time to stop. An example might be the time at which a gambler leaves the gambling table, which might depend on previous winnings, but not on games that haven't been played yet.

In some contexts the concept of *stopping time* is defined by requiring only that the occurrence or non-occurrence of the event is probabilistically independent of but not completely determined by the history up to time .

One of the basic properties of martingales is that, if is a (sub-/super-) martingale and is a stopping time, then the corresponding stopped process defined by is also a (sub-/super-) martingale.

The concept of a stopped martingale leads to a series of important theorems, including the optional stopping theorem which states that, under certain conditions, the expected value of a martingale at a stopping time is equal to its initial value.

## Martingale convergence

One of the central results of martingale theory is Doob's martingale convergence theorem. In one standard discrete-time form, if is a supermartingale satisfying

then there exists an integrable random variable such that

almost surely.

In particular, every nonnegative supermartingale converges almost surely, and its limiting expectation satisfies

For martingales, stronger convergence is characterized by uniform integrability. A martingale is uniformly integrable if and only if it converges almost surely and in to an integrable random variable . In that case,

for every . Thus each value of the martingale is the conditional expectation of its terminal value given the information available at that time. Almost-sure convergence alone does not generally imply convergence or preservation of expectations.

## Martingale problem

The martingale problem is a framework in stochastic analysis for characterizing solutions to stochastic differential equations (SDEs) through martingale conditions.

### General martingale problem (A, μ)

Let be a Polish space with Borel -algebra , and let be the set of probability measures on . Suppose is a Markov pregenerator, where is a dense subspace of . A probability measure on the Skorokhod space solves the martingale problem for if:

- For every ,
- For every , the process is a local martingale under with respect to its natural filtration.

If (the Dirac measure at ), then is said to solve the martingale problem for with initial point .

### Martingale problem for diffusions M(a, b)

A process on a filtered probability space solves the martingale problem for measurable functions and if:

- For each , is a local martingale.
- For each , is a local martingale.

### Connection to Stochastic Differential Equations

Solutions to correspond (in a weak sense) to solutions of the SDE , where . One sees this by applying the generator to simple functions such as or , thereby recovering the drift and the diffusion matrix .

## Applications in mathematical finance

Martingales form the foundational mathematics behind modern quantitative finance and asset pricing theory.

- **The Fundamental Theorem of Asset Pricing:** This theorem states that a financial market is free of arbitrage if and only if there exists a risk-neutral probability measure (also known as an equivalent martingale measure).
- **Risk-Neutral Pricing:** Under this equivalent martingale measure, the discounted price process of any tradable asset is a martingale. This implies that the current price of an asset is exactly equal to the expected value of its future discounted payoffs.
- **Derivatives Pricing:** Models such as the Black–Scholes model rely heavily on martingale representations. By finding the correct martingale measure via the Girsanov theorem, complex financial derivatives and options can be priced accurately without needing to predict the actual real-world direction of the stock market.

## See also

- Azuma's inequality
- Brownian motion
- Doob martingale
- Doob's martingale convergence theorems
- Doob's martingale inequality
- Doob–Meyer decomposition theorem
- Local martingale
- Markov chain
- Markov property
- Martingale (betting system)
- Martingale central limit theorem
- Martingale difference sequence
- Martingale representation theorem
- Normal number
- Semimartingale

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

- Money Management Strategies for Futures Traders, Wiley Finance: <https://archive.org/details/moneymanagements00bals>
- The origins of the Word "Martingale": <http://www.jehps.net/juin2009/Mansuy.pdf>

---
Text from Wikipedia, "Martingale (probability theory)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392214462), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
