---
description: 'Common traps from r/godot and r/Unity3D threads: autoload and signal-bus overuse, load-order races, reinventing tools, learning without finishing, polishing before the prototype is fun. Read before structuring a Godot or Unity project.'
tags: [community-wisdom, godot, unity, gamedev]
updated: 2026-12-03
---
# Godot and Unity: "I wish I knew"

Reddit could not be fetched on 2026-12-03. Findings come from mirror snippets of three threads plus Godot forum and Unity Discussions threads. [reddit] = mirror snippet, [src] = forum or article. Commenters disagree in places; that is noted.

## How-to / examples

**Godot**
- **Do not make everything an autoload.** Why: a commenter in the r/godot "common GDScript bad practices" thread (May 2025) warns against abusing autoload scenes when a static var would do. Backing: 1 [reddit].
- **A signal bus is fine; hundreds of untracked signals are not.** Why: the same thread describes a global autoload with many signals emitted from anywhere as the messy version. Godot docs notes describe the bus itself as a normal pattern. Backing: 1 [reddit], 1 [src]. Disagreement exists.
- **Learn creation and ready order before relying on globals.** Why: forum replies say autoloads load first, but the scripts using them may not be ready, and most race conditions come from not knowing the order nodes are created, added and made ready. Backing: 2 [src] Godot forum threads.
- **Read the "must-know tips for beginners" thread** ([reddit] r/godot, Aug 2024) for the list. I only saw its title, not its contents. Not verified.

**Unity**
- **Check for a built-in or existing tool before building a system.** Why: the top answer in an r/unity "what do you wish you knew" thread (Apr 2025) is weeks lost rebuilding things that existed. A reply argues to build your own for most things, with save systems and tweening as exceptions. Backing: 1 [reddit], disagreement inside it.
- **Finish more small projects instead of studying more.** Why: another commenter in that thread says so; the same thread mentions learning inheritance and polymorphism earlier. Backing: 1 [reddit].
- **Rough prototype first, polish later.** Why: Unity Discussions replies: polishing a system before knowing it is fun wastes the polish. Also: save often. Backing: 1 [src] thread.

## Gotchas

- Both engines: the loudest advice is the same, small scope and finishing. See [[cw-indie-gamedev]].
- I could not open r/Unity3D itself; the Unity thread above is r/unity.
- Version drift: Godot 4 and Unity 6 threads from before 2024 may be out of date.

## Related

- [[godot4-patterns]] — Godot patterns
- [[godot-to-unity-map]] — concept map between engines
- [[unity-lessons]] — Unity lessons
- [[unity-architecture-patterns]] — Unity structure
- [[small-multiplayer-netcode]] — multiplayer basics
- [[finishing-solo-projects]] — finishing habit
- [[unity-performance]] — Unity performance traps

## Sources

- https://www.reddit.com/r/godot/comments/1knszww/ (common GDScript bad practices; mirror snippet, checked 2026-12-03)
- https://www.reddit.com/r/godot/comments/1esq2nb/ (must-know tips for beginners; title only)
- https://www.reddit.com/r/unity/comments/1k2s935/ (one thing you wish you knew; mirror snippet)
- https://forum.godotengine.org/t/discussing-architectural-patterns-in-godot-after-2-years-of-development/138668 (snippet)
- https://discussions.unity.com/t/what-have-you-learned-from-your-latest-project/682997 (snippet)
