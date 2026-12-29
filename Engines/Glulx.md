---
type: engine
words: 225
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1349269234"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-04-16
made: build.py
aliases:
  - "Glulx"
---

# Glulx

**Glulx** is a 32-bit portable virtual machine intended for writing and playing [[Interactive fiction|interactive fiction]]. It was designed by Andrew Plotkin to relieve some of the restrictions in the [[Z-machine]] format. For example, because the Z-machine uses 16-bit integers its RAM is limited to 64KB, while Glulx natively supports 32-bit integers and has a 32-bit address space, allowing gigabytes of memory. Glulx programs typically use the Glk API for input and output. In recent years Glulx has overtaken the Z-machine in terms of published works in each format.

## Compilers and interpreters

The Inform compiler, starting with version 6.30, can produce either [[Z-machine]] or Glulx story files. A Spanish interactive fiction development system called Superglús also uses Glulx.

The reference interpreter is Andrew Plotkin's Glulxe, but the Git interpreter is often used as it is somewhat faster. There is also a JavaScript interpreter called Quixe.

## File and MIME types

The MIME type for Glulx is "application/x-glulx".

Glulx files have the file extension .ulx, but they are commonly archived in Blorb packages. For Blorb packages containing a Glulx work, accepted file extensions are .gblorb, .glb, .blorb and .blb. The former two extensions are intended to make it easy for interpreters to figure out which type of game is inside the Blorb file.

## Works published in Glulx

- [[Counterfeit Monkey]]
- [[The Wizard Sniffer]]
- [[Photopia]]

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

- Glulxe: The Glulx VM interpreter, GitHub: <https://github.com/erkyrath/glulxe>
- Git: Fast Glulx interpreter, originally written by Iain Merrick., GitHub: <https://github.com/DavidKinder/Git>
- Quixe: A Glulx VM interpreter written in JavaScript, GitHub: <https://github.com/erkyrath/quixe>

---
Text from Wikipedia, "Glulx", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1349269234), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
