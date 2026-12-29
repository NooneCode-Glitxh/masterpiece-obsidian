---
description: 'Sound design basics for game SFX: layering by job (transient, body, tail), pitch and timing variation, frequency space, sweeteners, selling an action, and how a punch, gunshot and footstep get built. Read before building any sound effect from scratch.'
tags: [sound-design, sfx, layering, fundamentals]
updated: 2026-12-03
---
# Sound design fundamentals

This note assumes you already know synths, EQ and compression from music production ([[snd-eq-how-it-works]], [[snd-compression-how-it-works]]). This note is the game-SFX layer on top: what a sound effect has to do, and how pros stack sources to do it.

## Recommendations
- Judge by hearing it in the running game. A sound is done when it fits the action on screen at the same frame, not when it sounds good alone ([[gl-audio-lessons]], [[time-perception-and-sync-thresholds]]).
- Build from layers you can swap, not one baked file. Keeps variants cheap.

## How-to / examples

### The one idea: sell the action
A sound effect is not a recording of the thing. It tells the player what happened and how big it was. A real punch is a dull thud; the game punch is a thud plus a snap plus a low hit, because the player needs to feel weight. Decide first: what happened, how heavy, how good or bad for the player. Then pick layers.

### Layer by job [secondary]
| Layer | Job | Typical content | Where the energy sits |
|---|---|---|---|
| Transient (crack, click) | Says "it just happened", gives punch | short noise burst, snap, click, snare top | mostly above 1 kHz |
| Body | Gives weight and character | tom, kick, thump, pitched-down slam, synth stab | low-mids, 100 to 500 Hz |
| Sub | Felt, not heard, on big hits | sine with falling pitch | below ~100 Hz |
| Tail | Gives size and space | reverb, rumble, ring | wide, quiet, long |
| Sweetener | Adds identity, polish | metal ring, whoosh, glass, sparkle, vocal grunt | anywhere, low level |

- A strong body with no transient feels muffled. A sharp transient with no body feels thin and toy-like [secondary, Violet Recording weapons guide].
- Small timing offsets between transient and body change perceived size and punch. Line every layer up at the start, then nudge by a few milliseconds and listen [secondary].
- Give each layer its own frequency band so they do not mask each other. Two body layers both centered near 200 Hz fight or cancel [secondary]. Check with a spectrum view and by soloing pairs ([[psychoacoustics-for-mixing]] for masking).
- Cut below about 25 Hz on hits to save headroom [secondary].

### Keep the tail separate for games
Print the dry hit and the tail as separate files when you can. The engine can then put the right reverb on it per level [secondary]. Frequently repeated sounds (footsteps, hits, UI) should have short or no tails; long tails pile up and tire the ear.

### Variation, the cheap part
- 3 or more files per frequent event. Two random clips already feel repetitive [community, forum advice].
- Random pitch about 0.9 to 1.1 (about plus or minus 1.6 semitones) is the usual starting point; 0.85 to 1.15 is plus or minus 2.7 semitones [community, forum posts; semitone math by estimate]. Pitch shifting also shifts the spectrum and loses highs, so keep it small.
- Volume jitter 1 to 3 dB and a no-immediate-repeat rule ([[gl-audio-design]]). Implementation: [[sd-game-implementation]].
- Better than pitch alone: vary which layers fire. Swap the transient layer between 3 clips, keep the body.

### Frequency space (what lives where)
- Sub (20 to 60 Hz): felt weight on impacts and explosions only. Disappears on laptop and phone speakers.
- Low-mid (100 to 400 Hz): body, "thump", also where mud builds up.
- Mids (1 to 4 kHz): the player's ears are most sensitive here; clarity and also harshness ([[psychoacoustics-for-mixing]]).
- Highs (above 5 kHz): air, sizzle, crack.
- Leave room: dialogue and key cues own the mids. A loud explosion that fills every band hides the voice line. Design hits that duck themselves quickly.
- Phones and cheap speakers: saturate the body so harmonics carry the low note, because the fundamental is not reproduced [secondary]. See [[snd-saturation-and-harmonics]].

### How pros build common sounds (recipes in short)
- **Punch:** dull body thump (pillow, chest, kick), cloth or leather snap for the transient, low sub at big hits, grunt or breath as sweetener. Pitch the body down for heavier hits.
- **Gunshot:** transient (sharp crack), body (boomy low shot), mechanical layer (bolt, hammer click), tail (room slap, kept separate), optional sub [secondary]. Different guns change body pitch and tail, not the whole stack.
- **Footstep:** two parts per step, heel and toe or contact and scuff, one clip per surface, 3 to 5 variations, and a separate cloth or gear layer for the character ([[sd-foley-and-recording]]).
- **Impact in general:** sine sub with a falling pitch (about 200 to 400 ms, ending around 30 to 60 Hz), a body, a bright transient, then glue with light bus compression ([[sd-game-sfx-recipes]]).

### Process that saves time
1. Write the one-line intent ("heavy, dull, bad for the player").
2. Gather 3 to 6 sources from Freesound, your own mic, synth.
3. Trim each to its useful 50 to 300 ms. Fade ends to avoid clicks.
4. Align on the transient, EQ lanes, pitch to taste.
5. Print a bounce, then listen in the game at game volume with music running.

## Gotchas
- Judging a sound solo. It must work with music and ambience on ([[gl-audio-lessons]]).
- Too much sub on a sound that fires often: it builds into a low rumble and masks everything.
- Stacking many layers at full level: the sum clips. Gain-stage each layer and check the bounce peaks.
- Pitch-shifting small sounds down makes them sound slow and soft, not big. Add a real body layer.

## Related
- [[sd-game-sfx-recipes]] — concrete recipes per sound type
- [[sd-foley-and-recording]] — getting your own source sounds
- [[sd-game-implementation]] — variation pools, voices, loudness
- [[gl-audio-design]] — the system side of game audio
- [[psychoacoustics-for-mixing]] — masking, loudness, hearing
- [[snd-saturation-and-harmonics]] — harmonics to carry low notes
- [[game-feel]] — how audio joins hit-stop and shake
- [[multisensory-feedback-and-haptics]] — why sound plus visual beats either alone

## Sources
- https://violetrecording.com/how-to-design-weapon-sounds/ — layer roles, tail separation, timing offsets (via search summary, checked 2026-12-03)
- https://violetrecording.com/how-to-make-impact-sounds/ — sub drop, body and transient layers, EQ lanes (checked 2026-12-03)
- https://discussions.unity.com/t/foot-step-audio-randomize-pitch/26725 — typical pitch range forum advice (search result, checked 2026-12-03)
