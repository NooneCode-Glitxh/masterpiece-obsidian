---
type: idea
words: 924
sources: 104
source: "https://en.wikipedia.org/w/index.php?oldid=1386186396"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-17
made: build.py
aliases:
  - "Unofficial patch"
---

# Unofficial patch

An **unofficial patch**, a.k.a. **community patch** and **fan patch**, is a software update created by a third party, such as a user community, without the involvement of whoever is considered the official maintainer of the software (i.e. original developer). An unofficial patch generally does not change the intended use of the software, in contrast to other third-party adaptions such as mods or cracks.

An unofficial patch is typically intended to repair bugs and provide new capabilities such as support for newer operating systems, increased display resolutions and new display formats. While unofficial patches are most common for the PC platform, they can also be found for console games e.g. in context of the emulation community.

A fan translation is an unofficial patch that adds natural language support to software. Fan translations are most common for Japanese role-playing games which are often not localized for Western markets.

A slipstream like patch combines multiple official patches into one unofficial update package as a convenience to users when individual patches are only available online or as small incremental updates.

A common motivation for creating an unofficial patch is lack of technical support from the official maintainer which may result from:
- The software reached the maintainer's defined end-of-life
- The software was superseded by a successor product
- The software was originally designed to operate in a substantially different environment and may require improvement/optimization
- The maintainer went out of business
- Support is not economically viable (e.g. localization for small markets)
- A fast solution for a time critical problem (e.g. security holes) when an official one takes too long
- The official maintainer is unable to cope with the problems

## Methods

The most common case is that the source code and the original development tools are not available for the software. Therefore, the faulty software's binary must be analyzed at run time by reverse engineering and debugging. If the problem is found, a fix to the program must be applied. Sometimes only small changes in configuration files or the registry are required, sometimes binary hacks on the executable itself are required to fix bugs. If a software development kit (e.g. for modding) is available, fixes to the content can be easily produced, otherwise the community would need to create their own tools. These found fixes are typically packed to user deployable patches (e.g. with NSIS, Innosetup).

If the source code is available, support can by provided most effectively. Sometimes the source code is released intentionally, sometimes by leaking or mistake, such as what happened with the [[Game engine|game engine]] of the *[[Thief (series)|Thief]]* series. Sometimes fans even completely reverse-engineer source code from the original program binary. With the source code available even the support of completely different but recent platforms with source ports becomes possible.

## Law

While no court cases have directly addressed the legal ramifications of unofficial patches, similar cases have been tried on related issues. The case of *Galoob v. Nintendo* found that it was not copyright infringement by a user to apply an unauthorized patch to a system (while the scope was very specific to the Game Genie). On the other hand, the case Micro Star v. FormGen Inc. found that user-generated maps were derivative works of the original game. In *Sega v. Accolade*, the 9th Circuit held that making copies in the course of reverse engineering is a fair use, when it is the only way to get access to the "ideas and functional elements" in the copyrighted code, and when "there is a legitimate reason for seeking such access". According to Copyright law of the United States 17 U.S. Code § 117, the owner of a copy of a program can modify it as necessary for "Maintenance or Repair", without permission from the copyright holder; an argumentation also raised by Daniel J. Bernstein professor at the University of Illinois at Chicago.

Similar user rights are given also according to European copyright laws. The question of whether unauthorized changes of lawfully obtained copyright-protected software qualify as fair use is an unsettled area of law. An article of Helbraun law firm remarks, in the context of fan translations, that while redistributing complete games with adaptions most likely does *not* fall under fair use, distributing the modifications as a patch might be legally permissible; however, that conclusion has not been tested in court.

## Reception

Reception of unofficial patches is mixed, but by large, copyright holders are ambivalent. When the software is not considered commercially viable unofficial patches are ignored by the copyright holder as it is not seen as a source of lost revenue.

There have been seldom cases of cease and desist letters to unofficial patch and fan translation projects.

Sometimes the copyright holder actively support the patching and fixing efforts of a software community, sometimes even by releasing the source code under a software license which allows the software community the continued software support by themselves. Examples for such software are in the List of commercial video games with later released source code.

The free and open source software movement was founded in the 1980s to solve the underlying problem of unofficial patches, the limited possibility for user self-support in binary only distributed software due to missing source code. Free and open source software demands from distributed software the availability of source code, which prevents the technical problems and legal uncertainties of binary only user patching of proprietary software.

## Examples in general software

## See also

- Fan labor
- Server emulator
- Source port
- Right to repair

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

- Hacks – Bugfix, romhacking.net: <http://www.romhacking.net/?page=hacks&genre=&platform=&game=&category=4&perpage=50&title=&author=&hacksearch=Go>
- You Say Tomato: A Pro on Fan-Translating Nintendos Mother 3, Gamasutra: <https://www.gamedeveloper.com/design/you-say-tomato-a-pro-on-fan-translating-nintendo-s-mother-3>
- Japanese ROM Translation: <http://www.hardcoregaming101.net/Fantranslation/Romhacking.htm>
- Open Source, the only weapon against "planned obsolescence", theinquirer.net: <http://www.theinquirer.net/inquirer/news/1001739/open-source-weapon-planned-obsolescence>
- The Lost History of System Shock, g4tv.com: <http://www.g4tv.com/thefeed/blog/post/713030/the-lost-history-of-system-shock>
- IT Security & Network Security News – Another Unofficial WMF Patch Released, eweek.com: <http://www.eweek.com/c/a/Security/Another-Unofficial-WMF-Patch-Released/>
- Firms urged to use unauthorised Windows patch, ZDNet.co.uk: <http://www.zdnet.co.uk/news/security-management/2006/01/03/firms-urged-to-use-unauthorised-windows-patch-39245447/>
- Huge virus threat rocks Microsoft, CNNmoney: <https://money.cnn.com/2006/01/03/technology/windows_virusthreat/index.htm?cnn=yes>
- Interview with Kevin Klemmick – Lead Software Engineer for Falcon 4.0, Cleared-To-Engage: <http://www.cleared-to-engage.com/2011/03/12/interview-with-kevin-klemmick-lead-software-engineer-for-falcon-4-0/>
- Dark Engine Source Code Found In A Bag: <https://www.rockpapershotgun.com/2010/12/14/shipping-receiving-dark-engine-source/>
- Hooray! – System Shock 2, Thief 2 Get Usability Patches: <https://www.rockpapershotgun.com/2012/09/26/hooray-system-shock-2-thief-2-get-usability-patches/>
- Thief 2 V1.19 & System Shock 2 V2.4, ttlg.com: <http://www.ttlg.com/forums/showthread.php?t=140085>

---
Text from Wikipedia, "Unofficial patch", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1386186396), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
