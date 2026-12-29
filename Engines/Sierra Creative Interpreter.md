---
type: engine
words: 584
sources: 17
source: "https://en.wikipedia.org/w/index.php?oldid=1388539408"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Sierra Creative Interpreter"
---

# Sierra Creative Interpreter

The **Sierra Creative Interpreter** (**SCI**) is a proprietary [[Game engine|game engine]] and development system developed by Sierra On-Line as the successor to the company's [[Adventure Game Interpreter]] (AGI). Sierra introduced SCI in 1988 with *King's Quest IV: The Perils of Rosella*. Games were written for SCI, which had a separate interpreter for each supported computer platform. This allowed games to be ported between platforms without rewriting the entire game for each machine.

SCI evolved substantially during its use. Its first generation expanded Sierra's graphics, animation, and sound capabilities while retaining the text-parser interface of the company's earlier adventure games. A major revision, SCI1, was introduced with *[[King's Quest V]]* in 1990 and combined 256-color VGA graphics with an icon-driven interface.

## Development

Sierra realized AGI (originally developed for the IBM PCjr) was “under-equipped” for the new multimedia era.

To meet this challenge, Sierra engineer Jeff Stephenson proposed a completely new, object-oriented interpreter. As he recalls, “AGI was written in such a way that it was going to take a major rework of the entire game engine…and so that’s when I pitched Ken on SCI…let’s go with a whole new language, we’re going to have to rewrite this thing anyway, let’s make things better.”

The result was SCI (initially called LSCI for Large-model Script Code Interpreter), a virtual “bytecode” engine that could be compiled for any platform. As Roberta Williams explained, SCI was designed as “a virtual machine language which means that it will work on any machine…Each machine format has its own version of SCI. Our games are never IBM conversions.”

SCI’s design drew on then-modern programming ideas. Stephenson was influenced by Object-Oriented languages like Smalltalk, which he discovered in a 1981 BYTE issue. He rewrote Sierra’s scripting language into a more structured, object-oriented form. As one retrospective notes, “Stephenson completely rewrote the language…going from a simplistically cryptic scripting language to a full-fledged modern programming language reminiscent of C++, incorporating all the latest thinking about object-oriented coding.” In practical terms, SCI scripts could define classes for rooms, actors, puzzles, etc., making the engine more flexible.

*[[King's Quest IV|King’s Quest IV]]* (1988) was the first title to employ Sierra’s Creative Interpreter engine, demonstrating the engine’s expanded multimedia support. It featured a full orchestral score by William Goldstein, one of the earliest uses of a Hollywood-style soundtrack in a computer game. These audio enhancements illustrated SCI’s ability to handle more complex musical arrangements and contributed to a more cinematic adventure experience.

## History

SCI was developed in successive versions, each offering technical advancements:

## Technical specifications

SCI was an interpreted engine using a proprietary scripting language with object-oriented features. It supported platforms including MS-DOS, Windows, Macintosh, Amiga, and FM Towns.

Graphics support ranged from 16-color EGA in SCI0 to 256-color SVGA in SCI2/SCI3. SCI also supported a variety of sound hardware, including AdLib, Sound Blaster, and Roland MT-32.

## Notable games

- *[[King's Quest|King’s Quest]] IV-VII*
- *[[Space Quest]] III-VI*
- *[[Leisure Suit Larry]] II-VII*
- *[[Police Quest]] II-IV*
- *[[Quest for Glory]] I-IV*
- *[[Gabriel Knight]] I-II*
- *[[Phantasmagoria (video game)|Phantasmagoria]] I-II*
- *[[Freddy Pharkas - Frontier Pharmacist|Freddy Pharkas: Frontier Pharmacist]]*
- *[[EcoQuest - The Search for Cetus|EcoQuest]] I-II*
- *The Laura Bow Mysteries ([[The Colonel's Bequest]]; [[The Dagger of Amon Ra]])*
- *[[The Sierra Network]]* (Later renamed to the *ImagiNation Network*)
- *[[The Realm Online]]*

## Legacy and influence

SCI was one of the leading adventure game engines of its time, alongside LucasArts' [[SCUMM]]. It influenced modern engines like [[Adventure Game Studio]]. Preservation efforts include support for SCI games in ScummVM, which merged with the FreeSCI project in 2009.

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

- A truly graphic adventure: the 25-year rise and fall of a beloved genre, Ars Technica: <https://arstechnica.com/gaming/2011/01/history-of-graphic-adventures/>
- Robertas Bequest: An Interview with Sierra On-Lines Roberta Williams, STart: <https://www.atarimagazines.com/startv4n8/robertas_bequest.php>
- Multimedia Masterpieces, Byte (magazine): <https://archive.org/stream/BYTEVolume20Number12/BYTE%20Volume%2020%20Number%2012_djvu.txt>
- Sierra Creative Interpreter, SCI Wiki – Sierra Help Pages: <http://sciwiki.sierrahelp.com/index.php?title=Sierra_Creative_Interpreter>
- Extending Experiences: Structure, Analysis and Design of Computer Game Player Experience, Lapland University Press: <https://www.academia.edu/39681183>
- Game Engine: Sierras Creative Interpreter (SCI), MobyGames: <https://www.mobygames.com/group/6528/game-engine-sierras-creative-interpreter-sci/>
- Kings Quest – IBM, Tandy, and Beyond, Retro365: <https://retro365.blog/2024/04/05/kings-quest-ibm-tandy-and-beyond/>
- Sierra Creative Interpreter—Scripts, Benshoof.org: <https://www.benshoof.org/blog/sci-scripts>
- Robertas Bequest: An Interview with Sierra On‑Lines Roberta Williams, START Magazine – Classic Computer Magazine Archive: <https://www.atarimagazines.com/startv4n8/robertas_bequest.php>
- Sierra Gets Creative, The Digital Antiquarian: <https://www.filfre.net/2016/08/sierra-gets-creative/>
- The Animation of Gamers and the Gamers as Animators in Sierra On-Lines Adventure Games, SAGE Publications: <https://www.researchgate.net/publication/353266870>
- Kings Quest IV Manual, Abandonware DOS: <https://www.abandonwaredos.com/docs.php?sf=king_s_quest_iv_manual.txt&st=manual&sg=King%27s+Quest+IV%3A+The+Perils+of+Rosella&idg=469>

---
Text from Wikipedia, "Sierra Creative Interpreter", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388539408), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
