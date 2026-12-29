---
type: engine
words: 184
sources: 8
source: "https://en.wikipedia.org/w/index.php?oldid=1388564664"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "BennuGD"
---

# BennuGD

**BennuGD** (also referred as **Bennu Game Development** or **Bennu**) is a high-level open-source [[Video game development|video game development]] suite, originally created as a Fenix Project fork by Argentinian hacker SpliterGU. It is officially supported for Windows, Linux, GP2X Wiz, GP2X Caanoo and Dingux, but can also be run on multiple other platforms to some extent, including FreeBSD, Mac OS X, iOS, and consoles such as GP2X, Dingoo A320, and Wii. Most recently BennuGD has been ported to Sega Dreamcast and PlayStation 2.

BennuGD focuses on modularity and portability and makes it easy for both beginners and experienced users to create their own games.

BennuGD is a console application. There are several integrated development environments (IDE) available, but none are officially supported. The package includes a compiler, run-time code, and different shared libraries to extend core functionality.

BennuGD was created as a Fenix Project fork by the Argentinian hacker SplinterGU after some disagreements in the Fenix Project's community.

In January 2010, the first part of a two-part series of articles on BennuGD was published in the Spanish *TodoLinux* magazine. In February 2010, the second part was published.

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

- Interview with SplinterGU where he explains why he forked took over Fenix and why he later forked it, Bennugd.org: <http://www.bennugd.org/?q=node/19#fork>
- Official downloads page with binaries for the officially supported platforms, Bennugd.org: <http://www.bennugd.org/?q=node/2>
- Portlibs version of bennugd-core, Freshports.org: <https://www.freshports.org/devel/bennugd-core/>
- Message with a link to a compiled version of BennuGD for Mac OS X (Spanish), Forum.bennugd.org: <https://forum.bennugd.org/index.php?topic=1129.15#msg22000>
- Download page for a fork of BennuGD with iOS binaries ready for download: <https://code.google.com/p/bennugd-monolithic/>
- Wiibrew forums message introducing BennuGD for Wii, Forum.wiibrew.org: <http://forum.wiibrew.org/read.php?11,52779>
- TodoLinux online website for issue 110 (Spanish), Iberprensa.com: <http://www.iberprensa.com/tienda/product_info.php?products_id=173>
- TodoLinux online website for issue 111 (Spanish), Iberprensa.com: <http://www.iberprensa.com/tienda/product_info.php?products_id=175>

---
Text from Wikipedia, "BennuGD", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388564664), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
