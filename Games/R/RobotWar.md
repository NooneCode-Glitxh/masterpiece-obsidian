---
type: game
year: 1981
genre:
  - "[[Programming game|programming game]]"
developer:
  - "Silas Warner"
publisher:
  - "[[Muse Software]]"
platform:
  - "Apple II series"
  - "PLATO"
mode:
  - "single-player video game"
complete: 50
words: 550
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1384892948"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-10
made: build.py
aliases:
  - "RobotWar"
---

# RobotWar

***RobotWar*** is a [[Programming game|programming game]] written by Silas Warner. This game, along with the companion program ***RobotWrite***, was originally developed in the TUTOR programming language on the PLATO system in the 1970s. Later the game was commercialized and adapted for the Apple II and published by [[Muse Software]] in 1981. The premise is that in the distant future of 2002, war was declared hazardous to human health, and now countries settled their differences in a battle arena full of combat robots. As the manual states, "The task set before you is: to program a robot, that no other robot can destroy!"

The main activity of the game is to write a computer program that operates a (simulated) robot. The player selects multiple robots which do battle in an arena until only one is left standing. The robots do not have direct knowledge of the location or velocity of any of the other robots; they only use radar pulses to deduce distance, and perhaps use clever programming techniques to deduce velocity. There is no way for the player to actually take part in the battle.

## Robot programming

The robots' language is similar to BASIC. There are 34 registers that can be used as variables or for the robots' I/O functions. An example program from the game manual is:

SCAN

AIM + 5 TO AIM ; MOVE GUN

AIM TO RADAR ; SEND RADAR PULSE

LOOP

IF RADAR &lt; 0 GOSUB FIRE ; TEST RADAR

GOTO SCAN

FIRE

0 - RADAR TO SHOT ; FIRE THE GUN

ENDSUB

The robot with this program sweeps its radar in a circle, firing off radar pulses, and when it detects another robot, fires a projectile set to explode at the correct distance as estimated by the radar pulse. This particular robot stands still throughout the entire battle, as it never assigns any number to its movement registers.

## Reception

Harry White reviewed *RobotWar* in *The Space Gamer* No. 45. White commented that "*RobotWar* is worth [...] the price. And if you don't have an Apple, but do own some other brand of personal computer, just wait - there'll be a similar game for you soon. It has to happen."

In its first issue *Computer Gaming World* praised *RobotWar*'s language as easy to learn, and for several years hosted contests for robot programs. In 1996, the magazine named it the 85th best game ever. *BYTE* also praised Battle Language and its potential for teaching programming, as well as the sophisticated editor and debugger, but noted that the language's slow performance caused robots to sometimes behave in unexpected ways.

In a 2020 interview, Stewart Cheifet, the host and producer of *Computer Chronicles* told ZDNET that RobotWar was one of his favorite games, telling them "you didn't fight and shoot, you programmed your robot, it was a battle between the software, the robot you designed, and the robot the other guy designed,...it was brilliant."

## See also

- *[[Color Robot Battle]]* is a similar game for the TRS-80 Color Computer released in the same year.
- *[[RoboWar]]* is a similar game that was released later on the Macintosh.
- *[[Crobots]]* uses a simplified version of the 'C' programming language to program the robots.
- *[[MindRover]]* is a 2000 implementation of concepts taken from *RobotWar* and *[[Robot Odyssey]]*.

## Where the facts come from

- RobotWar, Muse Software: <https://corewar.co.uk/robotwar/robotwar.txt>
- Never Trust A Gazfluvian Flingschnogger!, Computer Gaming World: <http://www.cgwmuseum.org/galleries/index.php?year=1994&pub=2&id=118>
- 150 Best Games of All Time, Computer Gaming World: <http://www.cgwmuseum.org/galleries/index.php?year=1996&pub=2&id=148>
- Robotwar, BYTE: <https://archive.org/stream/byte-magazine-1981-12/1981_12_BYTE_06-12_Computer_Games#page/n25/mode/2up>
- Looking back: Famous tech breakthroughs and failures: <https://www.youtube.com/watch?v=MJmMzHmKSzQ>

---
Text from Wikipedia, "RobotWar", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1384892948), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
