---
type: idea
words: 179
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1381634539"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-23
made: build.py
aliases:
  - "Kuhn's theorem"
---

# Kuhn's theorem

In [[Game theory|game theory]], **Kuhn's theorem** is a foundational result in the analysis of extensive-form games, first formalized by American mathematician Harold W. Kuhn in 1953. The theorem establishes a formal equivalence between two types of strategies in extensive-form games with [[Perfect recall (game theory)|perfect recall]]: mixed strategies and behavior strategies.

A mixed strategy assigns probabilities to complete plans of action (also called pure strategies), while a behavior strategy assigns probabilities to individual actions at each decision point. Kuhn's theorem shows that in any finite extensive-form game where players have [[Perfect recall (game theory)|perfect recall]] (the ability to remember all of their previous moves and information), every mixed strategy has an equivalent behavior strategy that yields the same outcome probabilities, and vice versa. This result ensures that behavior strategies—often simpler and more intuitive in sequential settings—can be used without loss of generality.

The theorem plays a central role in simplifying the analysis of sequential games and underlies many results in both theoretical and applied game theory. It is valid both for finite games, as well as infinite games (i.e., games with continuous choices, or iterated infinitely).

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

- In Memoriam: Harold W. Kuhn (1925–2014) – Game Theory Society: <https://gametheorysociety.org/in-memoriam-harold-w-kuhn-1925-2014/>

---
Text from Wikipedia, "Kuhn's theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1381634539), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
