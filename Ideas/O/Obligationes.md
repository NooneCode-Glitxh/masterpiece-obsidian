---
type: idea
words: 287
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1330477391"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-12-31
made: build.py
aliases:
  - "Obligationes"
---

# Obligationes

***Obligationes*** or **disputations *de obligationibus*** were a medieval disputation format common in the 13th and 14th centuries. Despite the name, they had nothing to do with ethics or morals but rather dealt with logical formalisms; the name comes from the fact that the participants were "obliged" to follow the rules. Typically, there were two disputants, one *Opponens* and one *Respondens*. At the start of a debate, both the disputants would agree on a ‘*positum*’, usually a false statement. The task of *Respondens* was to answer rationally to the questions from the *Opponens*, assuming the truth of the *positum* and without contradicting himself. On the opposite, the task of the *Opponens* was to try to force the *Respondens* into contradictions.

Several styles of *Obligationes* were distinguished in the medieval literature with the most widely studied being called "*positio*" (positing). "Obligational" disputations resemble recent theories of counterfactual reasoning and are believed to precede the modern practice of the academic "thesis defense." *Obligationes* also resembles a stylized, highly formalized, version of Socratic dialogues. It can also be a form a Aristotelian dialectical situation with an Answerer and a Questioner. It precedes other more modern dialogical accounts of logic such as Lorenzen games, Hintikka games and [[Game semantics|game semantics]].

William of Ockham said *Obligationes*:...consists of this that in the beginning some proposition has to be posited, and then propositions have to be proposed as pleases the opponent, and to these the respondent has to answer by granting or denying or doubting or distinguishing. When these answers are given, the opponent, when it pleases him, has to say: “time is finished”. This is, the time of the obligation is finished. And then it is seen whether the respondent has answered well or not.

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

- Logic and Games : Games of dialogue, communication and proof, Metaphysics Research Lab, Stanford University: <https://plato.stanford.edu/archives/fall2019/entries/logic-games/>
- Medieval Theories of Obligationes, Stanford Encyclopedia of Philosophy: <http://plato.stanford.edu/entries/obligationes/>
- Logics for Dialogue: <https://halshs.archives-ouvertes.fr/halshs-00122732>

---
Text from Wikipedia, "Obligationes", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1330477391), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
