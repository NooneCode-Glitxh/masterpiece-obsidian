---
type: idea
words: 400
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1360960470"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-06-24
made: build.py
aliases:
  - "Explore-then-commit algorithm"
---

# Explore-then-commit algorithm

**Explore Then Commit** (ETC) is an algorithm for the multi-armed bandit problem focused on finding the best trade-off between exploration and exploitation.

## Multi-armed bandit problem

The multi-armed bandit problem is a sequential game where one player has to choose at each turn between actions (arms). Behind every arm is an unknown distribution that lies in a set known by the player (for example, can be the set of Gaussian distributions or Bernoulli distributions).

At each turn the player chooses (pulls) an arm , they then get an observation of the distribution .

### Regret minimization

The goal is to minimize the regret at time that is defined as

where
- is the mean of arm
- is the highest mean
-
- is the number of pulls of arm up to turn

The player has to find an algorithm that chooses at each turn which arm to pull based on the previous actions and observations to minimize the regret .

This is a trade-off problem between exploration (finding the arm with the highest mean) and exploitation (playing the arm which is perceived to be the best as much as possible).

## Algorithm

The algorithm explores each arm times. For the rest of the game the algorithm exploits its discoveries by playing the arm with the highest mean. If the horizon is known, then the number of explorations can depend on .

Adaptations of the algorithm exist and can be found in the literature for other settings.

### Pseudocode

The player chooses M

**for** each arm **i** **do**:

select arm **i** M times

update empirical mean mu[**i**]

**for** t from MK+1 to T **do**:

select arm **a** with highest empirical mean mu[**a**]

## Theoretical results

When all arms are -sub gaussian, by choosing to explore each arm times, the regret at time verify

the first term is considered the cost of the exploration

.

The second term is the cost of not having explored enough, leading to a probability of not having an optimal arm as the arm with the highest empirical mean.

Increasing increases the first term while decreasing the second term. The best possible must depend on the which is unknown by the player.

For two arms with Gaussian distribution of variance , it was proved that ETC cannot achieve the asymptotic optimal regret of the Equation of Lai-Robbins.

## See also

- multi-armed bandit
- Confidence interval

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
Text from Wikipedia, "Explore-then-commit algorithm", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1360960470), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
