---
description: 'Lessons from game audio: sounds that played with nothing on the table, sounds not lined up with the action, assets imported without checking they fit, audio that played aloud during automated runs, engine traps (Unity mixer in Awake, paused listener pool, Godot exit-time audio errors, browser gesture rule). Read before adding sound effects, music, voices or any automated run that could make noise.'
tags: [lessons, game-logic, audio, sound, playtest]
updated: 2026-12-03
---
# Audio lessons

Sound bugs and sound rules from real games.

## Check every time
- **A sound plays only when its event happens on screen.** Symptom: sound effects go off when there is nothing on the table. Cause: a shuffle cue fired on table open. Fix: sounds fire in the card's landing callback, on the frame it lands; no sound on an empty table. Check: tests assert no cue fires before a card lands.
- **Sound, readouts and motion share one clock.** The UI, the in-game timing and the sound effects must line up. A slap sound plays on the landing frame. Check: a probe that logs cue time and landing frame and asserts they match.
- **Every downloaded sound is judged in context and timed to its action, not just imported.** Confirm each sound works with the environment and lines up with the action. Fix: a sound map with every slot filled from licensed files, room and ambience buses, and a sound probe. Check: the probe lists every slot and its trigger; a human listens to the result, since only a person can judge how it sounds.
- **Every action in a fight makes a sound.** Part of fixing a table that does not feel like a game was a sound on every table action (see [[gl-activities-lessons]]).
- **Automated and overnight runs are silent.** Fix: pass a mute flag on every automated launch; test launchers do the same, and automated runs never play media aloud.
- **Engine audio traps, each proven:** Unity `AudioMixer.SetFloat` in Awake is ignored in the player (use Start; proven only in the player); a paused AudioListener fills Unity's source pool, so mute means volume 0; Godot prints "resources still in use" for audio streams after `--log-file` closes, so verify never sees it; browsers need a user gesture before audio can play.
- **Placeholder audio is tracked as open work, not shipped as silence.** Silent placeholder slots stay on a list of open items until licensed files are supplied.

## Recommendations
- NPC voice: a short blip per letter while dialogue reveals (no pause inside numbers).
- Sourced audio is CC0 or licensed and logged in an assets file with its source.
- Keep audio defaults identical across ports: bus count and volumes should match between engines.

## Related
- [[gl-audio-design]] — audio design this note adds failures to
- [[gl-audio-by-engine]] — engine audio recipes
- [[godot-audio]] — Godot buses and players
- [[rbx-sound-and-atmosphere]] — Roblox sound groups and ambience
- [[gl-activities-lessons]] — table timing these sounds follow
- [[multisensory-feedback-and-haptics]] — why sound must match the action
