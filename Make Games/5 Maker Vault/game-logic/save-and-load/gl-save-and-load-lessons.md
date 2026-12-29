---
description: 'Lessons from real incidents about saves: a test run that overwrote real user state, an old save thrown away whole on upgrade, made-up data saved as real, newer saves written back as older, exits that lose the last write. Read before changing a save format, loading old saves or running anything that could touch real user state.'
tags: [lessons, game-logic, save-and-load, persistence, testing, safety]
updated: 2026-12-03
---
# Save and load lessons

Save bugs that touched real user data.

## Check every time
- **Tests and automated runs never touch the real save folder.** Incident: a verifier passed the exe arguments as one string, so the `--state` flag was ignored; the app ran visibly on real state for a long stretch. A later run passed an array to the lock script and made more visible runs on real saves. Fix: every run gets `--headless` and a fresh `--state` file in a temp folder; the lock script flattens arrays. Check: the app refuses to start with test flags and no `--state`; verify scripts assert the state path is under a temp folder.
- **One bad part never throws away the whole save.** Incident: an older file had a field as an integer where the new code wanted a string; the upgrade discarded the whole file and set the user's file aside as a `.bad-*.json`. Fix: a `mend::read` keeps every field that reads, defaults only the broken part, never clobbers an existing copy, and queues a note saying what was mended. Check: tests that load every older format sample and a sample with one corrupt field, and assert every other field survived.
- **A newer save is read but never written back by an older build.** Writing it back would drop fields the older build does not know. Check: a test with a save marked VERSION+1 that asserts no write happens; a field-list test tied to VERSION fails when a field is added without bumping it.
- **Made-up data never reaches a real save.** Incident: `Default` held made-up demo content, so real files saved made-up data; made-up facts reached signs in a real run; one screen always wrote the made-up list. Fix: `Default` is empty, demo data lives behind a demo tag, and a `--real` mode exists. Check: a test that a real-mode save contains no demo-tagged value.
- **Exit flushes every save file inside one deadline.** Fix: exit hands all files to the saver thread and waits once, inside one short deadline, instead of waiting per file. Check: steps that change state, exit, restart and assert the change is there.
- **Old saves load with defaults for new fields.** Later settings such as FOV load as their default from an old save; the upgrade keeps a copy of the file it upgraded. Check: one sample save per past VERSION kept in the test fixtures.
- **Each test run starts from a fresh state, sidecars included.** Stale state and sidecar files left in the output folder skewed later runs. Fix: a fresh state file per run and the sidecar deleted.
- **A save never resumes into an impossible state.** Symptom: closing the window on a claim form saved a living run at 0 health; Continue sat the player at a table that read itself as over, with no form, counter or leave key (softlock). Fix: the run-activation hook books the death on resume. Check: a dead-resume probe that fails without the fix.
- **Write through a temp file; an unreadable index is parked, never overwritten; the run list must survive a big save.** An unreadable run index plus its backup is parked under a new name before the next save rewrites it; a failed save removes its `.tmp`; settings save via `.tmp` + rename. A very long run index grew the Continue screen off-screen with BACK unreachable; the run picker now scrolls. Tests use an isolated storage dir. Check: a save probe case (fails without the fix), and a presentation probe with a long index.
- **On Windows, a save retries a held file, and only that.** Unity: a save on quit hit a file another program held (sharing violation) and the single attempt gave up. Fix: retry only real sharing or lock errors, one small budget of tries per write; the temp is written and verified once; after `File.Replace` error 1176 the primary is already gone, so the temp is renamed in, never rewritten; once a save has failed, periodic saves try once with no wait. Check: save-held tests, each planted revert fails.
- **A refused save asks before the game loses the run.** Covers Quit game, Save and quit to menu, and closing the window (player builds only, never in the editor or batchmode).
- **Renaming the project moves the save folder.** In Godot `user://` follows `config/name`, so a rename would lose every save; keep the window title free of characters you would not want in a folder name (see [[godot-lessons]]).
- **Roblox DataStore: lazy and guarded, session-locked, loud when not saving, receipts idempotent.** A module-scope `GetDataStore` crashes unpublished places, so the store is acquired lazily inside `pcall`; the data service is session-locked; unpublished or no API access warns and runs in MEMORY MODE (everything runs, nothing persists); `ProcessReceipt` stores the PurchaseId so a retry never grants twice (see [[roblox-lessons]], [[gl-economy-lessons]]).

## Recommendations
- Everything the person sets is saved and comes back exactly (window size, settings, room contents), with no save button.
- Secrets never go in the save file; they live only in the system keychain.

## Related
- [[gl-save-and-load-design]] — save design this note adds incidents to
- [[gl-save-and-load-by-engine]] — engine save recipes
- [[safe-persistence]] — atomic writes and backups
- [[eng-state-and-data-modeling]] — versioned data
- [[godot-lessons]] — `user://` and `config/name` trap
- [[unity-lessons]] — Windows file locks in the port
- [[roblox-lessons]] — DataStore rules for the kit
