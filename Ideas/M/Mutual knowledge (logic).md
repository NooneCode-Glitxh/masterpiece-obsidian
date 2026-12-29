---
type: idea
words: 252
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1391487862"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-14
made: build.py
aliases:
  - "Mutual knowledge (logic)"
---

# Mutual knowledge (logic)

**Mutual knowledge** is a fundamental concept about information in [[Game theory|game theory]], (epistemic) logic, and epistemology. An event is mutual knowledge if all agents know that the event occurred. However, mutual knowledge by itself implies nothing about what agents know about other agents' knowledge: i.e. it is possible that an event is mutual knowledge but that each agent is unaware that the other agents know it has occurred. [[Common knowledge (logic)|Common knowledge]] is a related but stronger notion; any event that is common knowledge is also mutual knowledge.

The philosopher Stephen Schiffer, in his book *Meaning*, developed a notion he called "mutual knowledge" which functions quite similarly to David K. Lewis's "common knowledge".

Communications (verbal or non-verbal) can turn mutual knowledge into common knowledge. For example, in the Muddy Children Puzzle with two children (Alice and Bob, ), if they both have muddy face (viz. ), both of them know that there is at least one muddy face. Written formally, let , and then we have . However, neither of them know that the other child knows , which makes *mutual knowledge*. Now suppose if Alice tells Bob that she knows (so that becomes *common knowledge*, i.e. ), and then Bob tells Alice that he knows as well (so that becomes *common knowledge*, i.e. **'), this will turn into *common knowledge* (**'), which is equivalent to the effect of a public announcement "there is at least one muddy face".

## See also

- Elephant in the room
- The Emperor's New Clothes
- Distributed knowledge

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
Text from Wikipedia, "Mutual knowledge (logic)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1391487862), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
