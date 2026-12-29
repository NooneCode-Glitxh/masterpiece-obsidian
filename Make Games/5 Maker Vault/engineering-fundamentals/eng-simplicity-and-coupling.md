---
description: 'Keeping code small and changeable: deep modules (Ousterhout), coupling and cohesion, information hiding, YAGNI and its four costs, rule of three, Chesterton''s fence, deleting code. Read before adding an abstraction, a setting, a dependency, a layer, or when a file is getting hard to change.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Simplicity and coupling

Simplicity means the fewest moving parts that solve the whole problem. This note is how to tell which parts earn their place.

## How-to / examples
### Complexity is what makes change hard
Ousterhout: system complexity is dominated by the worst module, so keep every module simple to use. Judge a module by its interface (everything a caller must know, including side effects and ordering rules), not by how short its code is.

### Deep modules
- Deep module: small interface, lots of work behind it. Shallow module: interface about as complex as the body; it hides nothing.
- Ousterhout's warning: "classes should be small" produces shallow classes. A simple interface matters more than a simple implementation; 200 to 2000 line classes are fine if the interface stays small.
- Smell: pass-through methods and layers that only rename the layer below.
```csharp
// Shallow: caller must know the order and the details
store.Open(); store.BeginTx(); store.WriteBytes(k, v); store.Commit(); store.Close();
// Deep: one call, the module owns the sequencing
store.Save(key, value);        // temp file + flush + replace + backup inside
```
Pull complexity downward: the module author absorbs the hard case (retry, atomic write, parsing quirks) so every caller does not (Ousterhout's "martyr" principle).

### Information hiding and coupling
- Each module owns one decision (file format, thread model, API vendor) and hides it. When one decision is spread over three files (information leakage), merge the knowledge into one place.
- Structuring code by execution order ("step 1 file, step 2 file") is a common cause of leakage.
- Coupling = how much A must know about B to work. Low coupling: depend on a small stable interface, not on internals, field order or call order.
- Cohesion = things in a module change together for the same reason.
- Test for coupling: "if I change X, how many files must I touch?" and "can I explain this module without opening another?"

### YAGNI, with its real costs
Fowler lists four costs of building a feature before you need it: build, delay (other features shipped later), carry (extra complexity slows everything after), and repair (the guess was wrong).
- YAGNI is not "skip cleanup": refactoring, self-testing code and quick delivery are what make YAGNI safe. Keep code easy to change.
- A choice that adds no complexity (naming a config value, using ids) needs no excuse.
- As a default: no plugin systems, config files, generic interfaces or second backend until a second real user of them exists.

### Rule of three (convention)
Copy once, tolerate twice, abstract on the third. Two examples rarely show what really varies; a premature shared function gains flags and turns shallow. Duplication is cheaper than the wrong abstraction.

### Chesterton's fence for code
Before deleting a strange line, check why it exists: `git blame`, `git log -S"text"`, the project's decision notes, a comment. If nobody can say, delete it behind a test or a build check and see what breaks. Odd workarounds in Windows, audio-host or Minecraft mixin code are usually fixes for a real bug ([[windows-gotchas]], [[fl-studio-plugin-host-behavior]]).

### Deleting code
- Code you delete has no bugs, no startup cost and nothing to maintain; git keeps history, so deleting is reversible.
- Delete dead flags, unused settings, commented-out blocks and abandoned experiments in their own commit.
- Prefer fewer dependencies: each one is code you did not write but must update, ship and debug. A dependency earns its place when it saves real, recurring work ([[desktop-packaging-and-installers]] shows what a runtime adds).

### Quick design checks
1. Can I describe this module in one sentence without "and"?
2. Is the interface smaller than the body?
3. Does a new reader need to open 3+ files to follow one action?
4. Is there a boolean parameter that switches behavior? (usually two functions)
5. What is the simplest thing that fixes the whole class of problem? ([[code-style]])

## Gotchas
- Splitting a big file into many tiny ones often adds interface without hiding anything.
- "Flexible" often means "every caller must make a decision". Pick sensible defaults inside the module.
- A giant `Utils` or `Manager` class is a symptom of unclear ownership.
- Premature generality: the second use case is almost never the one you guessed.
- Error handling spread through every caller is leaked complexity; where possible make the operation total (an empty list instead of an error) so the case disappears.

## Related
- [[eng-state-and-data-modeling]] — fewer states, fewer couplings
- [[eng-debugging-fundamentals]] — simple code is cheaper to debug
- [[code-style]] — the priority order
- [[godot4-patterns]] — signals and scenes as loose coupling in Godot
- [[desktop-stack-picker]] — choosing the least moving parts per app

## Sources
- https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign (Ousterhout, CS190 notes; checked 2026-12-03)
- https://martinfowler.com/bliki/Yagni.html (checked 2026-12-03)
- Rule of three and Chesterton's fence: common engineering folklore, not verified against a primary source here.
- Book: John Ousterhout, "A Philosophy of Software Design" (not read in full this session).
