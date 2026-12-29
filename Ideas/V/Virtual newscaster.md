---
type: idea
words: 127
sources: 0
source: "https://en.wikipedia.org/w/index.php?oldid=1289060471"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-05-06
made: build.py
aliases:
  - "Virtual newscaster"
---

# Virtual newscaster

A **virtual newscaster**, or also called a **virtual host**, **virtual presenter**, **virtual teleprompter** or **virtual anchor** is a computer-generated character created for the purpose of reading forth news from a website. While Ananova is often credited to be the first virtual newscaster on the web, it went off-line in 2004. Delta Seven, created by Bruce C. Pippin, uses Microsoft Agent technology to deliver real-time changes in news, weather, sports and stock market quotes in less than seven minutes.

Advantages of having such a character on a website include that it has a more familiar effect on viewers. Also, as newscasters are typically coupled with an audio reading of any article they are featured on, visually impaired or illiterate persons can benefit from this method of information delivery.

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
Text from Wikipedia, "Virtual newscaster", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1289060471), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
