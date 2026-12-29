---
type: idea
words: 2554
sources: 17
source: "https://en.wikipedia.org/w/index.php?oldid=1374126945"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-10
made: build.py
aliases:
  - "Dynamic game difficulty balancing"
---

# Dynamic game difficulty balancing

**Dynamic game difficulty balancing** (**DGDB**), also known as **dynamic difficulty adjustment** (**DDA**), **adaptive difficulty**, or **dynamic game balancing** (**DGB**), is the process of automatically adjusting parameters, scenarios, and behaviors in a video game in real-time based on the player's ability. Its purpose is to prevent the player from becoming bored if the game is too easy or frustrated if it is too difficult. The aim of dynamic difficulty balancing is to maintain the player's interest throughout the game by providing an appropriate level of challenge.

## Dynamic game elements

Some elements of a game that might be changed via dynamic difficulty balancing include:
- Speed of enemies
- Health of enemies
- Frequency of enemies
- Frequency of powerups
- Power of player
- Power of enemies
- Duration of gameplay experience

## Approaches

> [A]s players work with a game, their scores should reflect steady improvement. Beginners should be able to make some progress, intermediate people should get intermediate scores, and experienced players should get high scores ... Ideally, the progression is automatic; players start at the beginner's level and the advanced features are brought in as the computer recognizes proficient play.

Different approaches are found in the literature to address dynamic game difficulty balancing. In all cases, it is necessary to measure, implicitly or explicitly, the difficulty the user is facing at a given moment. This measure can be performed by a heuristic function, which some authors call "challenge function". This function maps a given game state to a value that specifies how easy or difficult the game feels to the user at a specific moment. Examples of heuristics used are:

- The rate of successful shots or hits
- The numbers of won and lost pieces
- Life points
- Evolution
- Time to complete some task

... or any metric used to calculate a [[Score (video games)|game's score]]. Chris Crawford said, "If I were to make a graph of a typical player's score as a function of time spent within the game, that graph should show a curve sloping smoothly and steadily upward. I describe such a game as having a positive monotonic curve". Games without such a curve seem "either too hard or too easy", he said.

Hunicke and Chapman's approach controls the game environment settings to make challenges easier or harder. For example, if the game is too hard, the player gets more weapons, recovers life points faster, or faces fewer opponents. Although this approach may be effective, its application can cause implausible situations. A straightforward approach is to combine such "parameter manipulation" with some mechanisms to modify the behavior of the [[Non-player character|non-player character]]s (characters controlled by the computer and usually modeled as intelligent agents). This adjustment, however, should be made with moderation to avoid the "rubber band" effect. One example of this effect in a [[Racing video game|racing game]] would involve the AI driver's vehicles becoming significantly faster when behind the player's vehicle, and significantly slower while in front, as if a large rubber band connected the two vehicles.

A traditional implementation of such an agent's intelligence is to use behavior rules defined during [[Video game development|game development]]. A typical rule in a [[Fighting game|fighting game]] would state "punch opponent if he is reachable, chase him otherwise". Extending such an approach to include opponent modeling can be made through Spronck *et al.*'s dynamic scripting, which assigns to each rule a probability of being picked. Rule weights can be dynamically updated throughout the game according to the opponent's skills, leading to adaptation to the specific user. With a simple mechanism, rules can be picked that generate tactics that are neither too strong nor too weak for the current player.

Andrade *et al.* divide the DGB problem into two dimensions: competence (learn as well as possible) and performance (act just as well as necessary). This dichotomy between competence and performance is well known and studied in linguistics, as proposed by Noam Chomsky. Their approach faces both dimensions with reinforcement learning (RL). Offline training is used to bootstrap the learning process. This can be done by letting the agent play against itself (self-learning), other pre-programmed agents, or human players. Then, online learning is used to continually adapt this initially built-in intelligence to each specific human opponent, in order to discover the most suitable strategy to play against him or her. Concerning performance, their idea is to find an adequate policy for choosing actions that provide a good game balance, i.e., actions that keep both the agent and human player at approximately the same performance level. According to the difficulty the player is facing, the agent chooses actions with high or low expected performance. For a given situation, if the game level is too hard, the agent does not choose the optimal action (provided by the RL framework), but chooses progressively less and less suboptimal actions until its performance is as good as the player's. Similarly, if the game level becomes too easy, it will choose actions whose values are higher, possibly until it reaches optimal performance.

Demasi and Cruz built intelligent agents employing genetic algorithm techniques to keep alive agents that best fit the user level. Online coevolution is used to speed up the learning process. Online coevolution uses pre-defined models (agents with good genetic features) as parents in the genetic operations, so that the evolution is biased by them. These models are constructed by offline training or by hand when the agent's genetic encoding is simple enough.

Other work in DGB is based on the hypothesis that the player-opponent interaction—rather than the audiovisual features, the context or the genre of the game—is the property that contributes most of the quality features of entertainment in a computer game. Based on this fundamental assumption, a metric for measuring the real-time entertainment value of predator/prey games was introduced and established as efficient and reliable by validation against human judgment.

Further studies by Yannakakis and Hallam have shown that artificial neural networks (ANN) and fuzzy neural networks can extract a better estimator of player satisfaction than a human-designed one, given appropriate estimators of the challenge and curiosity (intrinsic qualitative factors for engaging gameplay according to Malone) of the game and data on human players' preferences. The approach of constructing user models of the player of a game that can predict which variants of the game are more or less *fun* is defined as *Entertainment Modeling*. The model is usually constructed using machine learning techniques applied to game parameters derived from player-game interaction and/or statistical features of player's physiological signals recorded during play. This basic approach applies to a variety of games, both computer and physical.

## Caveats

Designing a game that is fair without being predictable is difficult. Andrew Rollings and Ernest Adams cite an example of a game that changed the difficulty of each level based on how the player performed in several preceding levels. Players noticed this and developed a strategy to overcome challenging levels by deliberately playing badly in the levels before the difficult ones. The authors stress the importance of covering up the existence of difficulty adaptation so that players are not aware of it.

## Uses in video games

Dynamic difficulty (DDA) refers to automated adjustments to make gameplay easier or harder based on player performance, whereas cheating AI involves the game appearing to override realistic mechanics, giving the AI unfair advantages. Some games may have a blend of both these systems at once.

An early example of difficulty balancing can be found in *[[Zanac]]*, developed in 1986 by Compile. The game featured a unique adaptive artificial intelligence, in which the game automatically adjusted the difficulty level according to the player's skill level, rate of fire, and the ship's current defensive status/capability. Earlier than this can be found in Midway's 1975 [[Gun Fight]] coin-op game. This head-to-head shoot-'em-up would aid whichever player had just been shot by placing a fresh additional object, such as a cactus plant, on their half of the playfield, making it easier for them to hide.

*[[Archon - The Light and the Dark|Archon]]*'s computer opponent slowly adapts over time to help players defeat it. Danielle Bunten designed both *[[M.U.L.E|M.U.L.E.]]* and *[[Global Conquest]]* to dynamically balance gameplay between players. Random events are adjusted so that the player in first place is never lucky and the last-place player is never unlucky.

The first *[[Crash Bandicoot (video game)|Crash Bandicoot]]* game and its sequels make use of a "Dynamic Difficulty Adjustment" system, slowing down obstacles, giving extra hit points, and adding continue points according to the player's number of deaths. According to the game's lead designer Jason Rubin, the goal was to "help weaker players without changing the game for the better players".

Both [[Insomniac Games]], *[[Spyro the Dragon]]* and *[[Ratchet & Clank]]* series make use of dynamic difficulty with a system termed Automatic Challenge Tuning (ACT). Sometimes, in the first released versions of these games, malfunctions in this system resulted in the player being unable to complete the game 100% due to programming oversights.

The video game *[[Flow (video game)|Flow]]* was notable for popularizing the application of mental immersion (also called flow) to video games with its 2006 Flash version. The [[Video game design|video game design]] was based on the master's thesis of one of its authors and was later adapted for the PlayStation 3.

*[[Sin Episodes - Emergence|Sin Episodes: Emergence]]* released in 2006 featured a "Personal Challenge System" where the numbers and toughness of enemies faced would vary based on the player's performance to ensure the level of challenge and pace of progression through the game. The developer, [[Ritual Entertainment]], claimed that players with widely different levels of ability could finish the game within a small range of time of each other.

In 2005, *[[Resident Evil 4]]* employed a system called the "Difficulty Scale", unknown to most players, as the only mention of it was in the Official [[Strategy guide|Strategy Guide]]. This system grades the player's performance on a number scale from 1 to 10 and adjusts both enemy behavior/attacks used and enemy damage/resistance based on the player's performance (such as deaths, critical attacks, etc.). The selected difficulty levels lock players at a certain number; for example, on Normal difficulty, one starts at Grade 4, can move down to Grade 2 if doing poorly, or up to Grade 7 if doing well. The grades between difficulties can overlap.

*[[God Hand]]*, a 2006 video game developed by [[Clover Studio]], directed by *Resident Evil 4* director Shinji Mikami, and published by [[Capcom]] for the PlayStation 2, features a meter during gameplay that regulates enemy intelligence and strength. This meter increases when the player successfully dodges and attacks opponents, and decreases when the player is hit. The meter is divided into four levels, with the hardest level called "Level DIE." The game also has three difficulties, with the easy difficulty only allowing the meter to ascend to level 2, while the hardest difficulty locks the meter to level DIE. This system also offers greater rewards when defeating enemies at higher levels.

The 2008 video game *[[Left 4 Dead]]* uses an artificial intelligence technology dubbed "The AI Director". The AI Director is used to procedurally generate a different experience for the players each time the game is played. It monitors individual players' performance and how well they work together as a group to pace the game, determining the number of zombies that attack the players and the location of boss infected encounters based on the information gathered. The Director also determines how quickly players are moving through the level towards each objective; if it detects that players have remained in one place for too long or are not making enough progress, it will summon a horde of common infected to force any players and AI Characters present to move from their current location and combat the new threat. Besides pacing, the Director also controls some video and audio elements of the game to set a mood for a boss encounter or to draw the players' attention to a certain area. Valve calls the way the Director is working "procedural narrative" because instead of having a difficulty level which just ramps up to a constant level, the A.I. analyzes how the players fared in the game so far, and try to add subsequent events that would give them a sense of narrative.

*[[Madden NFL 09]]* introduces "Madden IQ", which begins with an optional test of the player's knowledge of the sport and abilities in various situations. The score is then used to control the game's difficulty.

In the match-3 game *[[Fishdom]]*, the time limit is adjusted based on how well the player performs. The time limit is increased should the player fail a level, making it possible for any player to beat a level after a few tries.

In the 1999 video game *[[Homeworld]]*, the number of ships that the AI begins with in each mission is set depending on how powerful the game deems the player's fleet to be. Successful players have larger fleets because they take fewer losses. In this way, a player who is successful over a number of missions will be challenged more and more as the game progresses.

In *[[Fallout - New Vegas|Fallout: New Vegas]]* and *[[Fallout 3]]*, as the player increases in level, tougher variants of enemies, enemies with higher statistics and better weapons, or new enemies will replace older ones to retain a constant difficulty, which can be raised, using a slider, with experience bonuses and vice versa in *Fallout 3*. This can also be done in *New Vegas*, but there is no bonus to increasing or decreasing the difficulty.

The *[[Mario Kart]]* series features items during races that help an individual driver get ahead of their opponents. These items are distributed based on a driver's position in a way that is an example of dynamic game difficulty balancing. For example, a driver near the bottom of the field is likely to get an item that will drastically increase their speed or sharply decrease the speed of their opponents, whereas a driver in first or second place can expect to get these kinds of items rarely (and will probably receive the game's weaker items). The game's computer racers also adapt to the player's speed - slowing down when the leading player racer is too far behind the best computer racer, and vice versa - as the rival computer racers catch up to the player in first.

### Alleged use to shape player buying behaviour

In 2020, a class-action lawsuit in the United States District Court for the Northern District of California accused game developer [[Electronic Arts]] of using its patented *Dynamic Difficulty Adjustment* technology in three of its EA Sports franchises—[[Madden NFL]], [[FIFA (video game series)|FIFA]], and [[NHL (video game series)|NHL]]—across all games ranging back to the 2017 versions. The plaintiffs say that EA uses this technology to push players into purchasing more loot boxes as Player Packs, saying that it effectively makes even high-stat players not play as well as they should.

The suit also notes that EA uses this technology without disclosing it to players, noting that EA has denied its use in the past in multiple games mentioned in the suit. When asked for comment on the allegations, EA called the claims "baseless" and that they "misrepresent our games." The plaintiffs voluntarily dismissed the lawsuit in 2021.

## See also

- Difficulty level
- [[Nonlinear gameplay]]
- [[Game balance]]
- Game artificial intelligence
- Flow (psychology)
- Nintendo hard
- [[FIFA (video game series)]]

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

- Design Techniques and Ideas for Computer Games, BYTE: <https://archive.org/stream/byte-magazine-1982-12/1982_12_BYTE_07-12_Game_Plan_1982#page/n97/mode/2up>
- In Search of the Ultimate Computer Game, InfoWorld: <https://books.google.com/books?id=Cz4EAAAAMBAJ&pg=PA11>
- Free Fall Associates: The Designers Behind Archon and Archon II: Adept, Compute!s Gazette: <https://archive.org/stream/1984-11-computegazette/Compute_Gazette_Issue_17_1984_Nov#page/n53/mode/2up>
- Designing People..., Computer Gaming World: <http://www.cgwmuseum.org/galleries/index.php?year=1992&pub=2&id=97>
- Making Crash Bandicoot – part 6, All Things Andy Gavin: <http://all-things-andy-gavin.com/2011/02/07/making-crash-bandicoot-part-6/>
- PS1 Bugs - Spyro 3 Guide, IGN: <https://www.ign.com/wikis/spyro-year-of-the-dragon/PS1_Bugs>
- How Ratchet and Clank secretly changes difficulty: <https://www.youtube.com/watch?v=6CnfnhTBWX0>
- Monki interviews Tom Mustaine of Ritual about SiN: Emergence, Aint It Cool News: <http://www.aintitcool.com/display.cgi?id=23404>
- Left 4 Dead, Valve Corporation: <http://www.l4d.com/info.html>
- Left 4 Dead Hands-on Preview, Left 4 Dead 411: <http://www.left4dead411.com/left-4-dead-preview-pg2>
- Gabe Newell Writes for Edge, edge-online.com: <http://www.next-gen.biz/opinion/gabe-newell-writes-edge>
- "Madden NFL 09 Preseason Report", April 25, 2008: <http://www.gamespot.com/xbox360/sports/maddennfl09/news.html?sid=6189938&om_act=convert&om_clk=newsfeatures&tag=newsfeatures;title;1:>

---
Text from Wikipedia, "Dynamic game difficulty balancing", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1374126945), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
