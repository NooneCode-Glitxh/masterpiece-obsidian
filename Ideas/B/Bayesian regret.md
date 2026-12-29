---
type: idea
words: 188
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1363866467"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-07-12
made: build.py
aliases:
  - "Bayesian regret"
---

# Bayesian regret

In stochastic game theory, **Bayesian regret** is the expected difference ("regret") between the utility of a given strategy and the utility of the best possible strategy in hindsight—i.e., the strategy that would have maximized expected payoff if the true underlying model or distribution were known. This notion of regret measures how much is lost, on average, due to uncertainty or imperfect information.

## Etymology

The term *Bayesian* refers to Thomas Bayes (1702–1761), who proved a special case of what is now called Bayes' theorem, who provided the first mathematical treatment of a non-trivial problem of statistical data analysis using what is now known as Bayesian inference.

## Economics

This term has been used to compare a random buy-and-hold strategy to professional traders' records. This same concept has received numerous different names, as *The New York Times* notes:

"In 1957, for example, a statistician named James Hanna called his theorem Bayesian Regret. He had been preceded by David Blackwell, also a statistician, who called his theorem Controlled Random Walks. Other, later papers had titles like 'On Pseudo Games', 'How to Play an Unknown Game', 'Universal Coding' and 'Universal Portfolios'".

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

- Controlled random walks: <http://www.dklevine.com/archive/refs4465.pdf>
- Universal Portfolios: <https://onlinelibrary.wiley.com/doi/10.1111/j.1467-9965.1991.tb00002.x>
- Pity the Scientist Who Discovers the Discovered, The New York Times: <https://www.nytimes.com/2006/02/05/weekinreview/pity-the-scientist-who-discovers-the-discovered.html>

---
Text from Wikipedia, "Bayesian regret", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1363866467), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
