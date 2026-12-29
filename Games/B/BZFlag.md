---
type: game
year: 1993
genre:
  - "[[First-person shooter|first-person shooter]]"
developer:
  - "Tim Riker"
  - "David Trowbidge"
  - "Sean Morrison"
platform:
  - "Mac operating system"
mode:
  - "multiplayer video game"
complete: 90
words: 1651
sources: 10
source: "https://en.wikipedia.org/w/index.php?oldid=1388535155"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-28
made: build.py
aliases:
  - "BZFlag"
image: "https://upload.wikimedia.org/wikipedia/commons/4/46/MacBZFlag.png"
---

# BZFlag

![BZFlag|360](https://upload.wikimedia.org/wikipedia/commons/4/46/MacBZFlag.png)
*Picture and its licence: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:MacBZFlag.png)*

***BZFlag*** (an abbreviation for Battle Zone capture the Flag) is an online multiplayer free and open-source tank game. In the game of *BZFlag*, players drive around tanks, viewed from a first-person view, in a server-defined world (also known as a "map"), which can be modified.

## Development

Inspired by *[[Battlezone (1980 video game)|Battlezone]]*, *BZFlag* was first written in C by Chris Schoeneman in 1992 as a part of his studies at Cornell University. *BZFlag* was initially called "BZ" and despite its similarity to the SGI game of the same title by Chris Fouts, the games are completely independent of each other.

In 1993, *BZFlag* was released to the public for the first time. This release took a new turn compared to older versions after a cheater, who edited the source code of his client to give himself powers that do not come from official releases, inspired Schoeneman and Pasetto to add "super-flags." Super flags affect a tank's performance by adding abilities or weapons to its arsenal. The first four flags were High Speed (boosted tank speed), Quick Turn (tank turned faster), Rapid Fire (shots moved faster), and Oscillation Overthruster (tank could go through objects). There was only one of each flag, and each flag was marked with its type. Soon after, bad and good flags were added and remain part of gameplay today, only without markers, so that the flag type is unknown to the player until it is picked up (unless the player is carrying an Identify flag).

In 1997, the release of version 1.7d came with a groundbreaking new feature: an in-game public server list. Previously, players had to either set up their own servers, know of servers, or read a list published and maintained by a third-party. Now the server list is hosted on the official *BZFlag* website and allows anybody to play games on servers that choose to be public.

Schoeneman eventually re-wrote *BZFlag* in C++ for SGI's third IndiZone competition, which won in the "Reality Engine" category. Tim Riker was later given the project prior to version 1.7e to maintain and evolve. *BZFlag* is written in C++ and uses OpenGL for rendering. Its audio and several other sub-systems have been written using OS specific methods, although newer releases use SDL to perform low-level operations on all platforms. Textures for in-game objects are loaded from PNG files; audio, from WAVs. Zlib, which is written in C, is used to decompress data files.

### Developers

The number of contributors to the project has steadily increased over time. The project invites all sufficiently experienced developers to contribute. Though there are 64 listed developers, a much smaller number of those are active contributors.

Developers are able to edit any of the project's files to make changes at any time. When a developer makes an edit of which other developers do not approve, or is inappropriate for the game, they are requested to *revert* to the previous version of the file; most developers monitor source edits on IRC or GitHub.

The copyright holder for the game is Tim Riker, but maintenance is guided by Scott Wichser and Jeff Makey as project managers. The game's original author, Chris Schoeneman, is no longer involved in development.

## Gameplay

Tanks have the ability to drive through other tanks, but cannot travel through buildings or other world objects. The basic objective is to destroy opponents' tanks, which are tanks of another team's color. Since all players can see the position of all the tanks on their radar, it is a game of outmaneuvering rather than sneaking.

There are styles of game play that modify the objective. Styles are server-based, as the server operator chooses what style to host. If there is no special style indicated by the server owner, the only objective is the above (to simply kill opponent tanks); it is called a "free for all", or "FFA" for short.

There are three other objectives and corresponding styles (four in total): a style called "capture-the-flag" (or "CTF" for short) in which tanks try to pick up an opponent's flag and bring to their own *home base*; a style called "rabbit chase" in which the objective is to have every hunter (orange) tank try to destroy a particular white tank, called the "rabbit," and a different way of playing free-for-all called open free-for-all (OFFA), in which tanks shoot any other tanks regardless of the color. The player that kills the rabbit becomes the new rabbit, and is now hunted by the other players.

Servers can change the game mode and have custom maps made to fit the properties of the game. Certain thresholds are used to catch malicious players and kick them off the server, as well as message filters and an entire collection of other anti-cheating features. There are around 250 servers active at any given time (although only about 1-3% have active players).

### Teams

Tanks can join as one of the four team colors, as a rogue, or as an observer. Observers cannot play, but can move anywhere in the world or watch what the tank they are linked to is doing. Observers do not have a tank and are therefore not visible to players, but are shown in the scoreboard. The colored teams are Red, Green, Blue and Purple. Rogue players are teamless players: they are allowed to kill colored team players and other rogues. Rogue tanks are colored dark grey out the window, and yellow on the radar.

In rabbit-hunt games there is a white tank, known as the "rabbit", against the orange-brown "hunters", or every other player. The hunters are considered a team, so hunters with genocide, shockwave, Guided Missile, or Laser flags are dangerous, and often teamkills occur due to a group assault on the "rabbit."

Teams are necessary in capture-the-flag games, in which they have to protect their team flag from capture. Rogues are occasionally allowed on servers; a rogue tank does not have any flag to defend, nor can it capture flags. Rogues tend to aid other teams of choice, or add a distraction to all teams. There is a plugin to prevent this which is used on servers with two large teams and one or two rogue players.

### Maps

A *BZFlag* server can be configured to create a basic, random map for play, or users can load their own map files. *BZFlag* uses a customized text based map format to define the placement of objects. While writing a map is fairly simple in this format, most map-makers use a [[3D modeling]] program such as Wings 3D or Blender. Graphical map editors, BZEdit or iBZEdit have also been used. Note that BZEdit is not distributed with the game, and is no longer under active development (versions of it are available at the *BZFlag* SourceForge.net site). Using Blender in combination with a *BZFlag* map plug-in is currently the most popular mapping method, though it is getting some competition from WebBZEdit.

As to the simplicity of maps, there are a number of basic objects in a map: boxes, pyramids, teleporters, cones, arcs, cylinders, spheres, team bases and meshes. Teleporters are rectangular, yellow-bordered objects that teleport a tank to another teleporter. A mapmaker may choose to not have a teleporter teleport tanks by leaving out **links**, or simple definitions of two points for teleporters to link between. Teleporters are also capable of teleporting to themselves, reflecting bullets and tanks that enter. Team Bases are used for CTF style games. Full three dimensional meshes have been available in maps since the 2.0 release.

### Flags

*BZFlag* has three types of flags: team flags, bad flags and super flags. Team flags are only placed in a world during a [[Capture the flag|capture-the-flag]] game, and represent the team it is colored to. Super flags are flags that can be in both free-for-all games and capture-the-flag games, but are strongly controlled by a server operator. The number, types of super flags, as well as where they are placed can all be controlled by the operator when starting the server. The number cannot be modified while the server is running. Super flags come in both bad and good form, and affect a tank accordingly. A bad flag may take away a certain sense of the tank: its sight, speed, or related things, while a good flag does the opposite and actually helps a tank. Good super flags are usually held until the tank is killed and explodes, or until the player driving the tank chooses to drop the flag. Bad flags are dropped after a short amount of time, after a certain number of "wins" (kills), or until the tank dies. The rules for dropping bad flags are set by the operator at the start of the server. All super flags have a one or two letter code that is displayed next to a player's name on the scoreboard when that player has that flag. Once in a while, a new flag is suggested, though not always added.

### Server environment

Servers can have environments that simulate the real world. A server's environment consists of three things: The map in play, the time of day that is being simulated, and weather conditions, introducing elements of which players have no control, like rain, snow, icy and/or slippery ground, modified friction and gravity, and fog. *BZFlag* takes the local time from the geographical location of the server and creates a night or day-time atmosphere in the background. Servers may synchronize the local server time or allow players to change the time to any time they may desire.

## Critical reception

*BZFlag* was selected in Summer 2015 as "HotPick" by *Linux Format*. *BZFlag* was selected as the SourceForge.net Project of the Month for April 2004. Both *Free Software Magazine* and *Linux Magazine* noted that *BZFlag* was fun to play and suitable for younger gamers. *BZFlag* was a finalist in *Computer Gaming World*'s Strategy Games category at ZDNet's 7th Annual Shareware Awards.

## Where the facts come from

- COPYING, GitHub: <https://github.com/BZFlag-Dev/bzflag/blob/2.4/COPYING>
- Bzflag, Linux Format: <https://www.pressreader.com/australia/linux-format/20200630/282780653766556>
- Networked Graphics: Building Networked Games and Virtual Environments, Elsevier: <https://books.google.com/books?id=76C_quJqVXcC&pg=PA24>
- Chapter 8: Setting Up a Game Server with BZFlag, Linux Journal: <https://www.linuxjournal.com/article/9453>
- bzflag/README at d85df040e26d831cfea875338ad599a29f9614a0 · BZFlag-Dev/bzflag, GitHub: <https://github.com/BZFlag-Dev/bzflag/blob/d85df040e26d831cfea875338ad599a29f9614a0/README>
- Free Games for Linux, Linux Journal: <http://www.linuxjournal.com/node/1000435>
- Bzflags- Kill or be Killed, Free Software Magazine: <http://freesoftwaremagazine.com/articles/bzflags/>
- SVN revision 19236, sourceforge: <https://bzflag.svn.sourceforge.net/viewvc/bzflag/trunk/bzflag/man/bzflag.6.in?revision=19236&view=markup>
- April 2004 - BZFlag, Project of the Month: <https://sourceforge.net/potm/potm-2004-04.php>
- Computer Gaming World - Strategy Games, ZDNet: <http://www.zdnet.com/downloads/zdawards/00/strate00.html>

---
Text from Wikipedia, "BZFlag", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388535155), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
