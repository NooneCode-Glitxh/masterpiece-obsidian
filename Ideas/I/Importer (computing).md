---
type: idea
words: 177
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1284548805"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-04-08
made: build.py
aliases:
  - "Importer (computing)"
---

# Importer (computing)

An **importer** is a software application that reads in a data file or metadata information in one format and converts it to another format via special algorithms (such as filters). An importer often is not an entire program by itself, but an extension to another program, implemented as a plug-in. When implemented this way, the importer reads the data from the file and converts it into the hosting application's native format.

For example, the data file for a 3D model may be written by a modeler, such as 3D Studio Max. A [[Video game developer|game developer]] may then want to use that model in their game's [[Level editor|editor]]. An importer, part of the editor, may read in the 3D Studio Max model and convert it to the game's native format for game levels.

Importers are important [[Game development tool|tools]] in the video game industry. An [[Exporter (computing)|exporter]] is a plug-in or application that does the converse of an importer.

## See also

- Data scraping
- Web scraping
- Report mining
- Mashup (web application hybrid)
- Metadata
- Comparison of feed aggregators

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

- Import Definition, PCMag: <https://www.pcmag.com/encyclopedia/term/import>

---
Text from Wikipedia, "Importer (computing)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1284548805), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
