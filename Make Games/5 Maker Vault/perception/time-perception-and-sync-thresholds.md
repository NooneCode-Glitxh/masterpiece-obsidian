---
description: 'Measured timing thresholds of human perception: audio-video sync limits (ITU-R BT.1359), audio latency for playing music, touch latency, how much asynchrony still feels simultaneous, flicker fusion and frame rate, anticipation. Read when setting latency budgets, syncing sound to visuals, tuning hit feedback, or choosing a frame rate or buffer size.'
tags: [perception]
updated: 2026-12-03
---
# Time perception and sync thresholds

[[responsiveness-and-latency]] has the UI response-time budgets (0.1/1/10 s, 16 ms press feedback). This note is the layer under it: what the senses can and cannot resolve, so you know which budgets are hard (physiology) and which are comfort. Pick the row for your case; thresholds depend on task, so read the "depends on" column.

## How-to / examples

### Master table
| What | Number | Depends on / source quality |
|---|---|---|
| UI "feels instant" | about 0.1 s; 1 s keeps flow of thought; 10 s keeps attention | NN/g, Miller 1968 (see [[responsiveness-and-latency]]) |
| Audio ahead of picture: detectable / unacceptable | about 45 ms / about 90 ms | ITU-R BT.1359-1 (1998), broadcast-type material, average viewers |
| Audio behind picture: detectable / unacceptable | about 125 ms / about 185 ms | same; asymmetry because sound normally arrives after light in the real world |
| Tighter broadcast guidance | audio lead at most 15 ms, lag at most 45 ms | ATSC recommendation, as reported on Wikipedia (Audio-to-video synchronization); search summary, not read at the source |
| Ensemble playing together | trouble beyond about 20-30 ms one-way | commonly cited ensemble performance threshold; small studies (8-12 musicians typical), treat as a band |
| Audio latency JND (2024, 37 participants) | about 49 ms (base 0 ms), about 27 ms (base 64 ms), about 77 ms (base 512 ms) | highly task- and medium-dependent (Regensburg JND study) |
| Tempo drift with delay (clapping) | under about 11.5 ms: slight speed-up; beyond about 30 ms: slow-down and worse sync | Chafe/Stanford CCRMA summaries via search; small tasks |
| Touch: common commercial devices | up to about 125 ms | Jota et al., CHI 2013 abstract (via search listing) |
| Touch "land-on" tap: distinguishable? | participants could not tell 1 ms from 64 ms for the land-on event, but drag tasks are far more sensitive | Annett et al. as quoted in search summary; dragging is the harsh case |
| Flicker fusion (moving image) | human threshold usually taken as about 48-60 Hz; flicker visible up to about 80 Hz; cones about 60 Hz max, rods about 15 Hz | Wikipedia, Flicker fusion threshold; statistical (50% detection) |

### Audio-video sync (games, video, UI sound)
- Sound slightly late is tolerated more than sound early. If you cannot be perfect, bias late, not early: a hit sound that plays before the visible hit is detected at about 45 ms; after, at about 125 ms (BT.1359).
- That is for passive viewing. A player pressing a button is a tighter test, because the input moment is a known anchor: fighting games, rhythm games and instruments feel off at lower numbers. No clean player-input number was verified in this session; measure your own build with a click-to-sound recording (camera plus audio waveform).
- Camera-to-audio check: record the screen and the speaker with one phone at 240 fps; count frames between the visual impact and the waveform start. At 240 fps one frame is 4.2 ms.
- Authoring: align SFX on the frame where the visual contact occurs, not where the animation starts; cut the leading silence in the sample (a 30 ms silent head is a 30 ms late sound). Sample transient first.
- Streaming/Bluetooth audio adds tens to hundreds of ms of latency; pre-compensate or use wired when sync matters (video editing in DaVinci, playtests).

### Audio latency when playing instruments or monitoring
- Round-trip = input buffer + processing + output buffer (+ driver). One-way ensemble studies start to hurt at about 20-30 ms; for monitoring your own live input aim well below that, since you also hear the unmonitored direct sound (flam/comb filtering).
- Buffer math: latency per buffer = samples / sample rate. 128 samples at 48 kHz = 2.7 ms; 512 samples = 10.7 ms. Round-trip is typically 2+ buffers plus converter and driver overhead. Details and Windows settings: [[pcwin-audio-latency-for-daw]].
- Record at a small buffer, mix at a large one (plugins with lookahead and heavy CPU need it). Latency-compensated recording hides the delay in the file, not in what the performer hears.
- Plugin design: report latency honestly (lookahead limiters, linear-phase EQ) so the host can compensate; see [[juce-audio-thread-realtime-rules]].

### Visual rates
- Flicker: aim for 60 Hz or more refresh for any large bright flashing area; peripheral vision is rod-dominated and cone-rich central vision shows higher fusion frequency at high luminance (Wikipedia). Stroboscopic and phantom-array artifacts exist up to thousands of Hz for fast-moving or saccading objects, which is why mouse trails and PWM backlights can look stepped.
- Frame-rate perception is not one threshold: fluid motion appears around 24-30 fps for film with motion blur, but interactive control and fast motion show benefit up to 120-240 Hz mostly through lower latency and less stepping (general knowledge, not re-verified here). Consistent frame time matters more than a high average; see the frame-budget table in [[responsiveness-and-latency]].
- Flashing safety: no more than 3 flashes in any 1-second period (WCAG 2.3.1, via [[motion-and-timing]]).

### Anticipation and prediction (why timing feels the way it does)
- Perception is predictive: the brain estimates when something will happen from rhythm and context, which is why a steady beat feels locked and a late or early hit feels "wrong" at smaller offsets than the same offset in an irregular context. (General principle; no number sourced.)
- Animation: anticipation, a small wind-up before a big action, tells the viewer what is coming and makes the action read as intentional. Game feel use: a 2-6 frame wind-up on a heavy attack, but never on the player's own immediate input actions, which must respond instantly. See [[game-feel]].
- Hit-stop: a few frames of freeze at the moment of impact emphasizes contact (see [[game-feel]]); it works because the brain pins the impact to that frame, and length is a feel parameter you tune by playing it.
- Cause and effect: effects that follow the cause by under roughly 100 ms are felt as caused by it. (The 100 ms causality figure is widely quoted via NN/g response-time work; the exact causal-perception window depends on the task.) Longer gaps need a bridge: a press state, a sound, a progress hint.

### Applied examples
- **UI:** show pressed state on pointer-down (1 frame), results under 100 ms, otherwise a visible state at once. Hover transitions of 0-100 ms. A click sound should play with the pressed state, not after the action completes.
- **Games:** hit sound + flash + camera nudge on the same frame; haptic on the same frame too (see [[multisensory-feedback-and-haptics]]). Do not delay SFX to wait for a long animation; instead cut the animation pre-roll.
- **Audio/FL Studio:** use a low buffer to record or play MIDI live, a high one to mix; check that a virtual instrument's plugin delay compensation is on; delay-time knobs in ms vs note value matter relative to the groove.
- **Art / video:** cut on action: cut during motion so the eye does not notice the cut; audio cuts slightly before the picture cut (an "L/J cut") because audio-first is natural for scene changes.

## Gotchas
- The BT.1359 numbers are for "average viewers" on broadcast-type content; sensitive individuals and rhythmic content (drumming, speech close-ups) are less tolerant.
- Sign conventions flip between sources: BT.1359-1 uses a positive value for sound advanced; an NTIA report uses the opposite sign. Always say "audio early/late" not "+/-".
- Latency JNDs vary hugely by task; ensemble thresholds come from small samples. Never state any of these as a single magic number to a client or in UI copy.
- Tap latency is forgiving; drag/track latency is not. A UI that feels fine for buttons can feel drunk for dragging a slider or a knob.
- Hidden latency stacks: input device polling, OS, app frame queue, display refresh, panel response, speaker/Bluetooth. A "16 ms" app can still be 80 ms end to end. See [[pcwin-input-and-display-latency]].

## Related
- [[responsiveness-and-latency]] — the UI budgets built on these limits
- [[motion-and-timing]] — duration and easing numbers
- [[game-feel]] — hit-stop, buffering, anticipation in practice
- [[pcwin-audio-latency-for-daw]] — buffer sizes and drivers on a Windows PC
- [[multisensory-feedback-and-haptics]] — sync windows across sound, sight and touch
- [[genre-rhythm]] — rhythm games as the strictest timing case

## Sources
- ITU-R BT.1359-1 (1998), via search results: https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf (PDF not opened; figures taken from the search excerpt of its considerations, checked 2026-12-03)
- Wikipedia, Audio-to-video synchronization (ATSC 15/45 ms; not opened): https://en.wikipedia.org/wiki/Audio-to-video_synchronization
- Regensburg, JND of audio latency: https://epub.uni-regensburg.de/59003/1/JND_Audio_Latency.pdf (figures via search summary, 2026-12-03)
- Stanford CCRMA, Audio latency and networked musical performance: https://mediax.stanford.edu/research-projects/lat-chafe (via search summary)
- Jota, Ng, Dietz, Wigdor, How fast is fast enough? CHI 2013, doi 10.1145/2470654.2481317 (ACM page returned 403; abstract fact from search listing)
- Wikipedia, Flicker fusion threshold: https://en.wikipedia.org/wiki/Flicker_fusion_threshold (checked 2026-12-03)
- NN/g, Response times: https://www.nngroup.com/articles/response-times-3-important-limits/
