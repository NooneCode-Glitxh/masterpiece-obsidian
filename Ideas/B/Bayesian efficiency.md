---
type: idea
words: 373
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1145704171"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2023-03-20
made: build.py
aliases:
  - "Bayesian efficiency"
---

# Bayesian efficiency

**Bayesian efficiency** is an analog of [[Pareto efficiency]] for situations in which there is incomplete information. Under Pareto efficiency, an allocation of a resource is Pareto efficient if there is no other allocation of that resource that makes no one worse off while making some agents strictly better off. A limitation with the concept of Pareto efficiency is that it assumes that knowledge about other market participants is available to all participants, in that every player knows the payoffs and strategies available to other players so as to have complete information. Often, the players have types that are hidden from the other player.

## Overview

The lack of complete information raises a question of when the efficiency calculation should be made. Should the efficiency check be made at the ex ante stage before the agent sees their types, at the interim stage after the agent sees their types, or at the ex post stage where the agent will have complete information about their types? Another issue is incentive. If a resource allocation rule is efficient but there is no incentive to abide by that rule or accept that rule, then the revelation principle asserts that there is no mechanism by which this allocation rule can be realized.

Bayesian efficiency overcomes problems of the [[Pareto efficiency]] by accounting for incomplete information, by addressing the timing of the evaluation (ex ante efficient, interim efficient, or ex post efficient), and by adding an incentive qualifier so that the allocation rule is incentive compatible.

Bayesian efficiency separately defines three types of efficiency: ex ante, interim, and ex post. For an allocation rule :

*Ex ante efficiency*: is incentive compatible, and there exists no incentive compatible allocation rule that

for all , with strict inequality for some .

*Interim efficiency*: is incentive compatible, and there exists no incentive compatible allocation rule that

for all and , with strict inequality for some and .

*Ex post efficiency*: is incentive compatible, and there exists no incentive compatible allocation rule that

for all , with strict inequality for some .

Here, are beliefs, are utility functions, and are agents. An ex ante efficient allocation is always interim and ex post efficient, and an interim efficient allocation is always ex post efficient.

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
Text from Wikipedia, "Bayesian efficiency", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1145704171), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
