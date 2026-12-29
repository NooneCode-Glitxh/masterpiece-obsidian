---
type: idea
words: 207
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1329541904"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-12-26
made: build.py
aliases:
  - "Exporter (computing)"
---

# Exporter (computing)

An **exporter** is a software application that writes out a data file in a format different from its native format. It does this via special algorithms (such as filters). An exporter often is not an entire program by itself, but an extension to another program, implemented as a plug-in. When implemented in this way, the exporter converts the hosting application's native format into the desired format and writes it to the file.

For example, a 3D model may be written with a modeler, such as 3D Studio Max. A [[Video game developer|game developer]] may want to use that model in its game, but uses a custom format that is different from 3D Studio Max's native format. Using the exporter, the model can be saved in the developer's native format and then read into the game (or a [[Game development tool|tool]]) without any extra conversion. Using exporters, [[Game development tool|game tools]] can also export from their native format into formats for other applications (such as the modeler or a paint program, such as Photoshop).

Exporters are important tools in the video game industry. A plug-in or application that does the converse of an exporter is called an [[Importer (computing)|importer]]. Importers and exporters are often used in conjunction with one another in many software development environments.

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

- Exporting to other File Formats, Inkscape: <https://inkscape-manuals.readthedocs.io/en/latest/export-other-formats.html>

---
Text from Wikipedia, "Exporter (computing)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1329541904), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
