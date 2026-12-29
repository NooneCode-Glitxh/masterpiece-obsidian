---
type: idea
words: 315
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1378563782"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-05
made: build.py
aliases:
  - "Penrose square root law"
---

# Penrose square root law

In the mathematical [[Game theory|theory of games]], the **Penrose square root law**, originally formulated by Lionel Penrose, concerns the distribution of the voting power in a voting body consisting of *N* members. It states that the *a priori* voting power of any voter, measured by the [[Banzhaf power index|Penrose–Banzhaf index]] scales like .

This result was used to design the Penrose method for allocating the voting weights of representatives in a decision-making body proportional to the square root of the population represented.

## Short derivation

To estimate the voting index of any player one needs to estimate the number of the possible winning coalitions in which his vote is decisive. Assume for simplicity that the number of voters is odd, *N* = 2*j* + 1, and the body votes according to the standard majority rule. Following Penrose one concludes that a given voter will be able to effectively influence the outcome of the voting only if the votes split half and half: if *j* players say 'Yes' and the remaining *j* players vote 'No', the last vote is decisive.

Assuming that all members of the body vote independently (the votes are uncorrelated)

and that the probability of each vote 'Yes' is equal to *p* = 1/2 one can estimate likelihood of such an event using the Bernoulli trial. The probability to obtain *j* votes 'Yes' out of 2*j* votes reads

For large *N* we may use the Stirling's approximation for the factorial *j* ! and obtain the probability that the vote of a given voter is decisive

The same approximation is obtained for an even number *N*.

A mathematical investigation of the influence of possible correlations between the voters for the Penrose square root law was presented by Kirsch.

Penrose law is applied to construct Penrose-like systems of two-tier voting, including the Jagiellonian Compromise designed for the Council of the European Union.

## See also

- Jagiellonian Compromise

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
Text from Wikipedia, "Penrose square root law", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1378563782), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
