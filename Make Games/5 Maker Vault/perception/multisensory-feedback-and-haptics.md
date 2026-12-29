---
description: 'How sight, sound and touch combine: integration rules (same place, same time, weak cues gain most), how much audio/visual/tactile asynchrony still fuses, redundant-cue design, rumble and haptic guidelines, and what "juice" is really doing. Read when designing hit feedback, button/click sounds, controller rumble, notifications, or "make it feel alive/satisfying".'
tags: [perception]
updated: 2026-12-03
---
# Multisensory feedback and haptics

The brain fuses sight, sound and touch into one event when they agree in time and place. "Feel" and "juice" are mostly this: several weak cues arriving together read as one strong, physical event. Use this when something should feel solid, satisfying or urgent, and when one channel is not enough.

## How-to / examples

### The integration rules
- Spatial rule: signals from about the same place integrate more. Temporal rule: signals at about the same time integrate more. Inverse effectiveness: weak signals benefit most from combining (Stein and Meredith principles, Wikipedia, Multisensory integration).
- Ventriloquist effect: sound location is pulled toward a visible cause; when the visual cue is unambiguous it usually wins. McGurk effect: a visual "ga" with audio "ba" is heard as "da" (same article). So vision can change what you hear. Put the sound where the visual event is, and expect picture timing and position to override small audio mismatches.
- Practical reading: a click sound, a button depress and a slight haptic arriving together produce one "that was a click"; the same elements staggered by tens of milliseconds read as separate events (see windows below).

### How far apart can cues be and still fuse
One lab study (18 participants, simultaneity judgments; Scientific Reports 2015, PMC4664927):
| Pair | Point of subjective simultaneity (offset from true sync) | Temporal binding window width |
|---|---|---|
| Audio-visual | about 9 ms, not significantly different from 0 | about 176 ms |
| Audio-tactile | about 52 ms | about 139 ms |
| Visual-tactile | about 73 ms | about 136 ms |
- Reading: the windows are wide (over 100 ms) but the felt "best sync" is not zero for touch pairs; a related 2009 study found audio-tactile pairs have better temporal resolution than audio-visual or visual-tactile. Treat the table as lab simultaneity judgments, not a game-feel spec: a game's input-to-feedback tolerance is much tighter (see [[time-perception-and-sync-thresholds]]).
- Practical rule: fire all channels of one event on the same frame (same input callback or physics event), then tune offsets by feel only if you have a measured reason. For touch, expect to need the haptic about when the visible contact occurs, not after the animation finishes.

### Redundant cues (the main design rule)
- Important information goes on two or more independent channels: color + icon + sound + motion + (haptic). A user who is color-blind, deaf, muted, looking away or inattentive still gets it (see [[motion-attention-and-visual-limits]] on missed changes, [[color-perception-and-contrast]] on color blindness).
- Different cues should be separable by type: a success and an error must differ in shape/pitch/vibration pattern, not only color or intensity.
- Match intensity across channels: a big event gets bigger sound, bigger motion, stronger haptic together; a mismatch (loud sound, tiny visual) reads as a bug.
- Reserve the strongest cue for rare events. If every action buzzes, buzz means nothing (Apple HIG: overuse diminishes the feedback's significance).

### Haptics and controller rumble
Apple's guidance (HIG "Playing haptics" and WWDC sessions, via search excerpts; check the live page for exact wording):
- Prefer short haptics for discrete events; long haptics suit game flow but dilute meaning in an app.
- Build a clear cause-and-effect link, using the same haptic for the same action every time.
- Match a haptic's intensity and sharpness to the accompanying animation; sound can be synchronized with it (Core Haptics also plays audio tightly synced to haptics).
- Reserve haptics and audio for significant moments; test on hardware (the simulator cannot play haptics).
Generalized to controllers (rule of thumb; general design practice, not sourced here):
- Use rumble for contact and state: impact on hit, engine/terrain for ongoing, a short pulse for pickup. Layer a short strong spike (the hit) on a lower sustained rumble.
- Distinguish by pattern and duration, not only strength: short sharp = impact, long low = engine or heavy, pulsing = warning. Large and small motors, or adaptive triggers where available, give two distinct textures.
- Always include an intensity slider and an off toggle (fatigue, tremor, battery); never use haptics as the only cue.
- Low-frequency rumble is felt in the hand and travels into the audio recording of the mic or the player's lap; keep it off during voice chat or streaming if it picks up.

### "Juice" and screen shake: what it is doing
- Juice is extra feedback that makes input feel responsive and physical; the GDC talks "Juice It or Lose It" (Jonasson and Purho) and "The Art of Screenshake" (Nijman, Vlambeer) are the field's main primary sources, built around layering many small cues on one action. (I did not read the talks in this session; details in [[game-feel]].)
- Why it works, in terms of the rules above: several weak, co-timed, co-located cues (flash, particles, sound, camera nudge, controller pulse) integrate into one strong event, and the cues confirm that the input caused the result.
- Order of value for one hit: (1) sound on the exact frame, (2) a visual change on the contact point, (3) a short hit-stop or camera nudge, (4) rumble, (5) particles/extras. Stop when the event reads; more reads as noise and fatigues.
- Scale with importance: footsteps get almost nothing; a boss hit gets all of it. A constant maximum teaches the player to ignore it.
- Accessibility: make shake, flash and rumble scalable and optional ([[motion-attention-and-visual-limits]]).

### Applied examples
- **UI (desktop/site):** a click is pressed-state change (instant) + optional soft 20-50 ms tick; destructive confirmation adds a distinct sound and a color/shape change, not color alone. Sounds are off by default or very quiet for productivity tools.
- **Games:** weapon hit = hit sound with a short transient, flash on target, 2-4 frame hit-stop, short rumble spike; low-health = edge pulse + heartbeat + number. Pickup = rising short sound + icon pop + tiny pulse. See [[game-feel]], [[ui-and-feel]].
- **Audio / plugins:** meters and knobs give visual feedback of what you hear; sync meter updates to the audio they show, since a meter that lags the sound by 100 ms or more feels wrong (the audio-visual window above is wide, but musical meters read tight). Knob detents that click in time with a sound read as physical.
- **Art / video:** sound design raises the perceived quality of visuals and vice-versa; a hit sound over a weak animation makes the animation feel stronger, so add the sound before adding more frames. Audio-first cuts (sound begins before the visual cut) smooth transitions.
- **Roblox/mobile:** touch devices have strong haptic engines; a light tap on selection and a stronger one on confirm is the common pattern. Test on real hardware.

## Gotchas
- Lab binding windows come from simple flashes/beeps/taps with small samples; real content is more forgiving in passive viewing and less forgiving in interaction.
- Haptic and sound sync can be broken by buffering and wireless links (Bluetooth controller, Bluetooth audio add delay); measure on the real setup.
- Do not stack all cues on every event; fatigue and habituation are real. Vary or reduce frequently repeated cues (footsteps, UI clicks).
- Mismatched cues (a bright flash with a dull thud) read as unrealistic or broken; design the set together.
- A feeling of impact can come from the sound alone; do not assume haptics are required for it.
- Rumble triggers can interfere with users who have tremor or hand injuries; always provide an off.

## Related
- [[time-perception-and-sync-thresholds]] — sync tolerances and input latency
- [[motion-attention-and-visual-limits]] — why redundant cues catch missed changes
- [[game-feel]] — hit-stop, screen shake, juice in practice
- [[ui-and-feel]] — Roblox-specific feedback
- [[psychoacoustics-for-mixing]] — masking decides whether an SFX is audible over music
- [[gl-visual-design]] — hit feedback built on these rules

## Sources
- Wikipedia, Multisensory integration: https://en.wikipedia.org/wiki/Multisensory_integration (checked 2026-12-03)
- True and Perceived Synchrony are Preferentially Associated With Particular Sensory Pairings, Sci Rep 2015: https://pmc.ncbi.nlm.nih.gov/articles/PMC4664927/ (checked 2026-12-03)
- Apple HIG, Playing haptics: https://developer.apple.com/design/human-interface-guidelines/playing-haptics (excerpts via search, 2026-12-03; page not opened directly)
- GDC Vault, Juice It or Lose It: https://gdcvault.com/play/1016789/Juice-It-or-Lose (listing only)
- Game Developer, Vlambeer co-founder advice: https://gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games (listing only)
