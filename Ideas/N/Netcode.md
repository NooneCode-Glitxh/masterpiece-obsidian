---
type: idea
words: 1711
sources: 18
source: "https://en.wikipedia.org/w/index.php?oldid=1387821289"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-25
made: build.py
aliases:
  - "Netcode"
---

# Netcode

**Netcode** is a blanket term most commonly used by [[Gamer|gamer]]s relating to networking in online games, often referring to synchronization issues between clients and servers.

Players often blame "bad netcode" when they experience lag or reverse state transitions when synchronization between players is lost. Although these events are sometimes caused by bugs, other networking-related causes include high latency between server and client, packet loss, or network congestion. Depending on the game implementation, these issues can also be caused by non-network factors such as frame rendering time or inconsistent frame rate. Netcode is often designed to mask networking irregularities and create a synchronous and smooth game state between users.

## Netcode types

Unlike a local game where the inputs of all players are executed instantly in the same simulation or instance of the game, in an online game there are several parallel simulations (one for each player) where the inputs from their respective players are received instantly, while the inputs for the same frame from other players arrive with a certain delay (greater or lesser depending on the physical distance between the players, the quality and speed of the players' network connections, etc.). During an online match, games must receive and process players' input within a certain time for each frame (roughly 16.5 ms per frame at 60 FPS), and if a remote player's input of a particular frame (for example, of frame number 10) arrives when another one is already running (for example, in frame number 20, roughly 170 ms later), desynchronization between player simulations is produced. There are two main resolutions to this conflict implemented in modern games: delay-based and rollback-based resolution.

### Delay-based

The classic solution to this problem is the use of a delay-based netcode. When the inputs of a remote player arrive late, the game delays the inputs of the local player accordingly to synchronize the two inputs and run them simultaneously. This added delay can be disruptive for players (especially when latency is high), but overall the change is not very noticeable. However, these delays can be inconsistent due to sudden fluctuations in current latency. Should the latency between players exceed an established buffer window for the remote player, the game must wait, causing the screens to "freeze". This occurs because a delay-based netcode does not allow the simulation to continue until it receives the inputs from all the players in the frame in question. This variable delay causes an inconsistent and unresponsive experience compared to offline play (or to a LAN game), and can negatively affect player performance in timing-sensitive and fast-paced genres such as [[Fighting game|fighting game]]s.

### Rollback

An alternative system to the previous netcode is rollback netcode. This system immediately runs the inputs of the local player (so that they are not delayed as with delay-based netcode), as if it were an offline game, and predicts the inputs of the remote player or players instead of waiting for them (assuming they will make the same input as the one in the previous tick). Once these remote inputs arrive (suppose, e.g., 45 ms later), the game can act in two ways: if the prediction is correct, the game continues as-is, in a totally continuous way; if the prediction was incorrect, the game state is reverted and gameplay continues from the corrected state, seen as a "jump" to the other player or players (equivalent to 45 ms, following the example). Some games utilize a hybrid solution in order to disguise these "jumps" (which can become problematic as latency between players grows, as there is less and less time to react to other players' actions) with a fixed input delay and then rollback being used. Rollback is quite effective at concealing lag spikes or other issues related to inconsistencies in the users' connections, as predictions are often correct and players do not even notice. Nevertheless, this system can be troublesome whenever a client's game slows down (usually due to overheating), since rift problems can be caused leading to an exchange of tickets between machines at unequal rates. This generates visual glitches that interrupt the gameplay of those players that receive inputs at a slower pace, while the player whose game is slowed down will have an advantage over the rest by receiving inputs from others at a normal rate (this is known as one-sided rollback). To address this uneven input flow (and consequently, an uneven frame flow as well), there are standard solutions such as waiting for the late entries to arrive to all machines (similar to the delay-based netcode model) or more ingenious solutions as the one currently used in *[[Skullgirls]]*, which consists of the systematic omission of one frame every seven so that when the game encounters the problem in question it can recover the skipped frames in order to gradually synchronize the instances of the games on the various machines.

Rollback netcode requires the game engine to be able to turn back its state, which requires modifications to many existing engines, and therefore, the implementation of this system can be problematic and expensive in [[AAA (video game industry)|AAA]] type games (which usually have a solid engine and a high-traffic network), as commented by *[[Dragon Ball FighterZ]]* producer Tomoko Hiroki, among others.

Although this system is often associated with a peer-to-peer architecture and fighting games, there are forms of rollback networking that are also commonly used in client-server architectures (for instance, aggressive schedulers found in database management systems include rollback functionality) and in other [[Video game genre|video game genre]]s.

There is a popular MIT-licensed library named GGPO designed to help implement rollback networking in games (mainly fighting games).

## Potential causes of netcode issues

### Latency

Latency is unavoidable in online games, and the quality of the player's experience is strictly tied to this (the more latency there is between players, the greater the feeling that the game is not responsive to their inputs). The latency of the players' network (which is largely out of a game's control) is not the only factor in question, but also the latency inherent in the way the game simulations are run. There are several lag compensation methods used to disguise or cope with latency (especially with high latency values).

### Tick rate

A single update of a game simulation is known as a tick. The rate at which the simulation is run on a server is often referred to as the server's tickrate; this is essentially the server equivalent of a client's frame rate, absent any rendering system. Tickrate is limited by the length of time it takes to run the simulation, and is often intentionally limited further to reduce instability introduced by a fluctuating tickrate, and to reduce CPU and data transmission costs. A lower tickrate increases latency in the synchronization of the game simulation between the server and clients. Tickrate for games like [[First-person shooter|first-person shooter]]s is often between 128 ticks per second (such is [[Valorant]]'s case)*,* 64 ticks per second (in games like [[Counter-Strike - Global Offensive|Counter-Strike: Global Offensive]] and [[Overwatch (2016 video game)|Overwatch]]), 30 ticks per second (like in [[Fortnite]] and [[Battlefield V]]'s console edition) and 20 ticks per second (such are the controversial cases of [[Call of Duty - Modern Warfare (2019 video game)|Call of Duty: Modern Warfare]], [[Call of Duty - Warzone (2020 video game)|Call of Duty: Warzone]] and [[Apex Legends]]). A lower tickrate also naturally reduces the precision of the simulation, which itself might cause problems if taken too far, or if the client and server simulations are running at significantly different rates.

Because of limitations in the amount of available bandwidth and the CPU time that's taken by network communication, some games prioritize certain vital communications while limiting the frequency and priority of less important information. As with tickrate, this effectively increases synchronization latency. Game engines may limit the number of times that updates (of a simulation) are sent to a particular client and/or particular objects in the game's world in addition to reducing the precision of some values sent over the network to help with bandwidth use. This lack of precision may in some instances be noticeable.

### Software bugs

Various simulation synchronization errors between machines can also fall under the "netcode issues" blanket. These may include bugs which cause the simulation to proceed differently on one machine than on another, or which cause some things to not be communicated when the user perceives that they ought to be. Traditionally, real-time strategy games (such as [[Age of Empires]]) have used lockstep protocol peer-to-peer networking models where it is assumed the simulation will run exactly the same on all clients; if, however, one client falls out of step for any reason, the desynchronization may compound and be unrecoverable.

### Transport layer protocol and communication code: TCP and UDP

A game's choice of transport layer protocol (and its management and coding) can also affect perceived networking issues.

If a game uses Transmission Control Protocol (TCP), there will be increased latency between players. This protocol is based on the connection between two machines, in which they can exchange data and read it. These types of connections are very reliable, stable, ordered and easy to implement. These connections, however, are not quite suited to the network speeds that fast-action games require, as this type of protocol automatically groups data into packets (which will not be sent until a certain volume of information is reached, unless this algorithm Nagle's algorithm is disabled) which will be sent through the connection established between the machines, rather than directly (sacrificing speed for security). This type of protocol also tends to respond very slowly whenever they lose a packet, or when packets arrive in an incorrect order or duplicated, which can be very detrimental to a real-time online game (this protocol was not designed for this type of software).

If the game instead uses a User Datagram Protocol (UDP), the connection between machines will be very fast, because instead of establishing a connection between them the data will be sent and received directly. This protocol is much simpler than the previous one, but it lacks its reliability and stability and requires the implementation of own code to handle indispensable functions for the communication between machines that are handled by TCP (such as data division through packets, automatic packet loss detection, etc.); this increases the engine's complexity and might itself lead to issues.

## See also

- [[Online game]]
- Lag (online gaming)
- GGPO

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

- An analysis of continuous consistency models in real time peer-to-peer fighting games: <http://urn.kb.se/resolve?urn=urn:nbn:se:hkr:diva-19404>
- Addressing "Netcode" in Battlefield 4, EA Digital Illusions CE: <http://battlelog.battlefield.com/bf4/news/view/addressing-netcode-in-bf4/>
- Netcode p1: Fightin Words, ki.infil.net: <https://ki.infil.net/w02-netcode.html>
- Explaining how fighting games use delay-based and rollback netcode, Ars Technica: <https://arstechnica.com/gaming/2019/10/explaining-how-fighting-games-use-delay-based-and-rollback-netcode/>
- The difference between LAN and Online esports, Pinnacle: <http://www.pinnacle.com/en/esports-old/betting-articles>
- Analysis: Why Rollback Netcode Is Better: <https://www.youtube.com/watch?v=0NLe4IpdS1w&ab_channel=Core-AGaming>
- Skullgirls receives an improved netcode update initially created by a fan of the game, EventHubs: <https://www.eventhubs.com/news/2020/apr/29/skullgirls-receives-improved-netcode-update-initially-created-fan-game/>
- The era of delay-based netcode may finally be over for good in fighting games depending on what SNK does with The King of Fighters 15, EventHubs: <https://www.eventhubs.com/news/2020/dec/10/delay-netcode-ending-kof-future/>
- Latency Compensating Methods in Client/Server In-game Protocol Design and Optimization, Valve Developer Community: <https://developer.valvesoftware.com/wiki/Latency_Compensating_Methods_in_Client/Server_In-game_Protocol_Design_and_Optimization#Lag_Compensation>
- Source Multiplayer Networking, Valve Corporation: <https://developer.valvesoftware.com/wiki/Source_Multiplayer_Networking>
- Titanfall, de limportance dun bon tickrate, gamekult.com: <http://www.gamekult.com/actu/titanfall-de-limportance-dun-bon-tickrate-A130413.html>
- Battlefield V Server Tick Rate Revealed & Why It Matters, www.glitched.online: <https://www.glitched.online/battlefield-v-server-tick-rate/>

---
Text from Wikipedia, "Netcode", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1387821289), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
