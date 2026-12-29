---
description: 'What to test when you are one person: tests at boundaries and for bugs that already bit you, golden/snapshot tests, property tests and fuzzing, smoke tests, and verify scripts that can actually fail. Read before writing tests, a verify script, or trusting a green check.'
tags: [engineering-fundamentals]
updated: 2026-12-03
---
# Testing strategy for solo devs

Goal: catch the bugs that would hurt you, at the lowest upkeep. A green check that cannot fail is worse than no check.

## How-to / examples
### Pick tests by risk, not by coverage
Test first what is expensive if wrong and cheap to check:
1. Data in and out: save/load round trip, migrations, parsers, importers. Corrupt data is the worst bug ([[safe-persistence]]).
2. Pure logic with rules: economy math, damage, scoring, pricing, odds, DSP formulas.
3. Every bug you fix: add the repro as a regression test, so it never returns.
4. Skip: trivial getters, framework code, pixel-level UI you will redesign.
Coverage percent can hit 100% while serious bugs remain (Dan Luu); chase risk instead.

### Round-trip test (cheapest, highest value)
```csharp
[Fact] public void Save_then_load_is_identical() {
    var s = SampleState();
    var back = Serializer.Load(Serializer.Save(s));
    Assert.Equal(s, back);          // records compare by value
}
```
Also load every old-version fixture file you ever shipped and assert it migrates.

### Golden / snapshot tests
Store a known-good output (rendered text, JSON, image, audio buffer hash); the test compares fresh output to it. Good for parsers, generators, ffmpeg command lines, config writers, shader/texture pipelines, DSP at fixed input. 
- Keep snapshots small and human-reviewable; update them deliberately (diff first).
- Audio/graphics: compare with tolerance, not byte-equal, when floating point or driver differences exist.
- JUCE: render a fixed buffer through the processor and check peak/RMS/null-test against a stored result ([[plugin-testing-formats-and-shipping]]).

### Property tests and fuzzing
State a rule that must hold for any input and let a library try hundreds: "decode(encode(x)) == x", "output length <= input length", "no crash on any bytes".
- Libraries: Hypothesis (Python), fast-check (JS), FsCheck (C#), jqwik (Java). GDScript/Luau: write a loop with a seeded random generator.
```python
from hypothesis import given, strategies as st
@given(st.lists(st.integers()))
def test_sort_idempotent(xs):
    assert sorted(sorted(xs)) == sorted(xs)
```
Dan Luu: a simple random test generator finds tens of bugs in about an hour; a simple fuzzer written from your own knowledge of the software "works very well in roughly an hour". Cheap enough for parsers of save files, chat commands, mod configs. Always record the seed so a failure replays.

### Smoke tests
Launch the real thing and check it reaches a known good state: app starts and shows main window, game scene loads headless and runs N frames without errors, plugin loads in a host, bot logs in and replies to a ping, site returns 200 and key text. 30 seconds, catches most "it does not even start" breakage. Matches a basic rule: "compiles" and "launches" are not "works", so pair with one real user-path check.

### Verify scripts that can fail
A verify script is a test of the whole project. It is only trustworthy if it has been seen to fail.
1. Run on a known-good tree: passes.
2. Plant a defect (break a constant, delete a file, flip a condition, introduce a compile error, corrupt a save fixture) in a throwaway copy.
3. Run verify: it must fail on each defect. If one passes, the check is hollow; fix it.
4. Exit non-zero on failure; do not swallow errors; check that expected output files exist and are non-empty; do not match "success" text alone (a tool saying "success" can have done nothing).
Automate this where you can; a verify script that passed three times while the build was broken is a common failure.

### Tests that force failure paths
Kill the network, return 429/500, truncate the save file, fill the disk, `kill -9` mid-write, load a save from the future. These cover the code that otherwise only runs in disasters ([[eng-failure-and-resilience]]).

### Keep them fast and stable
- Under a few seconds for the unit set, so you run them on every change. Slow tests stop being run (Dan Luu notes most frameworks he tried were slow).
- No sleeping on real time; inject a clock. Seed all randomness.
- A flaky test is a bug in the test or a real race; do not retry-until-green ([[eng-debugging-fundamentals]]).
- Test one per shared component, not every button .

## Gotchas
- Mocks that mirror the implementation test nothing; prefer real small objects and fake only the edges (clock, network, disk).
- Testing through the UI is slow and brittle; test the model underneath, plus one smoke test.
- Passing tests do not prove a property; only failing ones prove something.
- Snapshot tests rubber-stamped with "update all" stop catching anything.
- Some things only a human can verify: sound, feel, a real host or game session. Say so rather than claiming done.

## Related
- [[eng-debugging-fundamentals]] — repro becomes a regression test
- [[eng-failure-and-resilience]] — which failure paths to force
- [[eng-state-and-data-modeling]] — what to round-trip
- [[plugin-testing-formats-and-shipping]] — JUCE/pluginval/host checks
- [[windows-gotchas]] — script and exit-code traps in verify scripts
- [[godot-testing-and-ci]] — GUT and gdUnit4 for the Godot side
- [[rbx-testing-and-tooling]] — Jest Lua and Studio tests on Roblox
- [[fabric-1-21-1-essentials]] — Fabric JUnit and GameTest setup

## Sources
- https://danluu.com/testing/ (checked 2026-12-03)
- Property-testing library names are from general knowledge; not re-verified this session.
