---
type: engine
words: 363
sources: 9
source: "https://en.wikipedia.org/w/index.php?oldid=1388538975"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "IMUSE"
---

# IMUSE

**iMUSE** (*Interactive Music Streaming Engine*) is an interactive music system used in a number of LucasArts video games. The idea behind iMUSE is to synchronize music with the visual action in a video game so that the audio continuously matches the on-screen events and transitions from one musical theme to another are done seamlessly. iMUSE was developed in the early 1990s by composers Michael Land and Peter McConnell while working at LucasArts. The iMUSE system was patented by LucasArts in 1994, after being added to the fifth version of the [[SCUMM]] game engine in 1991.

## Development

iMUSE was developed out of Michael Land's frustration for the audio system used by LucasArts while composing *[[The Secret of Monkey Island]]*. His goal was to create a system which would enable the composer to set the mood via music according to the events of the game. The project was much more daring than he had imagined. He brought in an old friend, Peter McConnell, to collaborate on creating the system, which they later patented together. iMUSE was also found to be useful to account for differences in processing speed between personal computers at the time, as there was no direct means of synchronizing sound with gameplay rendering. To account for this, the iMUSE system acts as a pit orchestra, according to McConnell, playing back shorter or longer sections of music while waiting for key events to occur within the game's drawing engine.

The first game to use the iMUSE system was *[[Monkey Island 2 - LeChuck's Revenge|Monkey Island 2: LeChuck's Revenge]]*, and it has been used in all LucasArts adventure games since. It has also been used for some non-adventure LucasArts titles such as the DOS versions of *[[Star Wars - TIE Fighter|Star Wars: TIE Fighter]]* and *[[Star Wars - Dark Forces|Dark Forces]]*.

## Usage

One often cited example of the iMUSE system is at the very beginning of *Monkey Island 2* where [[Guybrush Threepwood|Guybrush]] finds himself in Woodtick, the small town on Scabb Island. Whenever Guybrush walks into a building, a variation of the Woodtick theme plays, each with a different instrument. When Guybrush then walks out again the music has a closing flourish that leads back into the basic Woodtick theme.

## See also

- INSANE (engine)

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

- iMUSE and the Secret of Organic Music, 1UP.com: <http://www.1up.com/features/imuse-secret-organic-music>
- SCUMM Versions, ScummVM: <http://wiki.scummvm.org/index.php/SCUMM/Versions>
- LucasArts Secret History: Monkey Island 2: LeChucks Revenge - The Music of LeChucks Revenge, The International House of Mojo: <http://mixnmojo.com/features/sitefeatures/LucasArts-Secret-History-Monkey-Island-2-LeChucks-Revenge/9>
- Day of the Tentacle Composer Peter McConnell on Communicating Cartooniness, USgamer: <http://www.usgamer.net/articles/day-of-the-tentacle-composer-peter-mcconnell-on-communicating-cartooniness>
- Jesse Harlin and Wilbert Roget Interview, The International House of Mojo: <http://mixnmojo.com/features/interviews/Jesse-Harlin-and-Wilbert-Roget>
- LucasArts Secret History: Monkey Island 2: LeChucks Revenge - Trivia, The International House of Mojo: <http://mixnmojo.com/features/sitefeatures/LucasArts-Secret-History-Monkey-Island-2-LeChucks-Revenge/5>
- Star Wars: TIE Fighter demo (MS-DOS), The International House of Mojo: <http://mixnmojo.com/media/files/Star-Wars-TIE-Fighter-demo-MS-DOS>
- Monkey Island 2: LeChucks Revenge - Special Edition Review, Adventure Gamers: <http://www.adventuregamers.com/articles/m_view/18445/page2>
- Writing Interactive Music for Video Games: A Composers Guide, Addison-Wesley: <https://books.google.com/books?id=CQqSBAAAQBAJ&q=grim+fandango+music&pg=PA99>

---
Text from Wikipedia, "IMUSE", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388538975), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
