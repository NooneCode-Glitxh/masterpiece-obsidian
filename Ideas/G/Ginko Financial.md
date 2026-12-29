---
type: idea
words: 122
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1392728676"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-21
made: build.py
aliases:
  - "Ginko Financial"
---

# Ginko Financial

**Ginko Financial** was a financial institution and alleged Ponzi scheme on the social networking video game [[Second Life]]. It offered accounts denominated in Linden Dollars, which would be paid extremely high interest rates (at one point 0.145% per day or 69.7% per year), ostensibly funded by undisclosed investments.

Many of the bank's investments were believed to be in in-game casinos. In 2007, after Linden Lab placed restrictions on in-world gambling, there was a run on the bank which caused it to collapse. All remaining accounts (by then worth 200 million Linden Dollars) were compulsorily converted into perpetual bonds.

After the collapse, Linden Lab introduced a rule that interest-paying accounts in Second Life could only be offered by organisations with real-life banking licenses.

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

- Ginkos Going...Going?, Second Thoughts: <http://secondthoughts.typepad.com/second_thoughts/2007/08/ginkos-goinggoi.html>

---
Text from Wikipedia, "Ginko Financial", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1392728676), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
