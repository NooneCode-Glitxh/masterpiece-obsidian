---
type: game
year: 1995
developer:
  - "GNU Project"
platform:
  - "Linux"
  - "Microsoft Windows"
  - "macOS"
  - "DOS"
complete: 70
words: 661
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1388532795"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "Liquid War"
image: "https://upload.wikimedia.org/wikipedia/commons/3/34/Liquid_war_3.jpeg"
---

# Liquid War

![Liquid War|360](https://upload.wikimedia.org/wikipedia/commons/3/34/Liquid_war_3.jpeg)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Liquid_war_3.jpeg)*

***Liquid War*** is a [[Open-source video game|free software]] multi-player [[Action game|action game]] based on particle flow mechanic. Thomas Colcombet developed the core concept and the original [[Ideas/P/Pathfinding|shortest path]] algorithm, the software was programmed by Christian Mauduit. Liquid War 6 is a GNU package distributed as free software and part of the GNU project.

## Gameplay

Gameplay takes place on a 2D battlefield, usually with some obstacles. Each player (2 to 6, computer or human) has an army of particles and a cursor. The objective of the game is to assimilate all enemy particles. The players can only move their cursors and cannot directly control the particles. Each particle follows the [[Ideas/P/Pathfinding|shortest path]] around the obstacles to its team's cursor. A player may have several thousands particles at a time, giving the collection of particles a look of a liquid blob. When a particle moves into a particle from a different team, it will fight and if the opponent particle fails to fight back (it is not moving in the opposite direction) it will eventually be assimilated by its attacker. As particles cannot die but only change teams, the total number of particles on the map remains constant. Since a particle can only fight in one direction at a time (towards its team's cursor), a player that surrounds its opponents will have a distinct advantage. The game ends when one player controls all of the particles or when the time runs out. When the time runs out, the player with the most particles wins.

There are multiple maps which affect the obstacles in the battlefield. These obstacles may affect the strategies of the game.

Liquid War is a [[Multiplayer video game|multiplayer]] game and can be played by up to 6 people on one computer, or over the Internet or a LAN. A single player mode is available in which the opponents are controlled by the computer. The computer AI's "strategy" is to constantly choose a random point in the enemy and move its cursor to it.

## History

The Liquid War shortest path algorithm was invented by Thomas Colcombet before the game itself in Spring 1995. The game came as a result of the algorithm, when he realized its applicability to gaming. Colcombet's friend, Christian Mauduit, enhanced the algorithm and coded the game.

Liquid War 3.0 was released on 1 July 1995. It was a "barely usable" MS-DOS game with no network support. Version 5.0 was released on 26 September 1998. It was a complete rewrite and used the Allegro library. Network support was introduced in version 5.4.0, released on 7 July 2001. , the current stable version is 5.6.4 and is available under MS-DOS, Microsoft Windows, Mac OS X, Linux and FreeBSD. Its author, Christian Mauduit, has announced that a complete rewrite is in progress to produce version 6.0, which will abandon the Allegro used for 5.x releases for a full OpenGL implementation. Version 6.0 is a part of the GNU project and was expected to be released in 2008. Version 0.0.7 beta, a testing version, was released in October 2009. Version 0.0.8 beta was released in 2010. Most parts of the game and engine are finished, and playing [[Hotseat (multiplayer mode)|hotseat]] and/or against bots works fine, just like version 5.x. Network mode is in prototype stage.

## Reception

In 2000 a CNN article on Linux games highlighted the fun with Liquid War.

In 2002, Liquid War received the "Most Original Linux Game" award by The Linux Game Tome, and in 2003 it was nominated for the Les Trophées du Libre, an International Free Software Competition. Liquid War was also distributed by various download portals, for instance computerbild.de counted 20,000 downloads.

## Similar software

A mobile adaptation titled **Liquid Wars** has been developed for the Android operating system, inspired by the mechanics of the original game. It makes use of multitouch input, allowing players to split their particle armies and attack from multiple sides simultaneously.

## Literature

-
-

## See also

- List of open-source video games

## Where the facts come from

- Features, www.gnu.org: <https://www.gnu.org/software/liquidwar6/>
- Procrastinate with these Linux games, CNN.com: <http://www-cgi.cnn.com/2000/TECH/computing/07/21/linux.fun.games.idg/index.html>
- And the winners are..., The Linux Game Tome: <http://www.happypenguin.org/forums/viewtopic.php?t=549>
- Remise des premiers Trophées du Libre, linuxfr.org: <https://linuxfr.org/news/remise-des-premiers-trophees-du-libre>
- Liquid Wars for Android, F-Droid: <https://f-droid.org/en/packages/com.xenris.liquidwarsos/>

---
Text from Wikipedia, "Liquid War", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388532795), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
