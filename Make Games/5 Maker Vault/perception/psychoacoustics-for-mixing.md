---
description: 'How hearing actually works for mixing and sound design: equal-loudness curves, masking and critical bands, precedence/Haas, stereo localization cues, why mono compatibility matters, LUFS vs perceived loudness, ear fatigue. Read when mixing in FL Studio, designing plugin behavior, choosing EQ/pan/delay moves, or translating plain feedback like "muddy" or "left right ear not like mid".'
tags: [perception]
updated: 2026-12-03
---
# Psychoacoustics for mixing

The ear is not a flat microphone. These are the effects behind most mix decisions. The practical mix recipes (low-end zones, mono checklist, streaming targets) live in [[mix-translation-and-stereo]]; this note is the reason those recipes work, so you can reason about a case no recipe covers.

## How-to / examples

### 1. Equal loudness: the ear's frequency response depends on level
- Equal-loudness contours (Fletcher-Munson, Robinson-Dadson, now ISO 226) show how loud each frequency must be to sound equally loud. A phon is the level of a 1 kHz tone at that SPL, judged equal by young listeners with healthy hearing. ISO 226:2003 redefined the curves; a third edition, ISO 226:2023, was published in March 2023 and differs from the 2003 contours by about -0.6 to +0.3 dB.
- The ear is most sensitive between roughly 2 and 5 kHz (ear canal resonance plus middle ear). Presence, consonants, snare crack, cymbal edge and harshness all live here: a small boost is very audible, so it is also where fatigue and "harsh" come from.
- Below about 100 Hz loudness grows steeply with level (up to about 24 dB per octave in the ISO data cited by Wikipedia): bass is hard to hear at low volume and balloons when loud.
- Standard consequence (well-known result; the page fetched did not spell it out): the contours flatten at high levels, so the same mix sounds bassier and brighter when loud and thin when quiet. Practical rules:
  - Louder always sounds better at first. Level-match (within about 0.5 dB, use a gain-matched A/B) before judging any EQ, compressor or plugin. Otherwise you will keep the louder option.
  - Mix at moderate, steady monitoring level; check low-end balance briefly quietly and briefly loudly, not by chasing one level.
  - A "bright, exciting" boost at 3-5 kHz that sounds great at 70 dB may be painful at 90 dB.

### 2. Masking and critical bands: why things "clash" and "mud"
- Two sounds close in frequency and time hide each other. Only masker energy inside the same critical band (ERB) contributes to masking of a signal (Wikipedia, Critical band).
- ERB (Glasberg and Moore, 1990): ERB(f) = 24.7 x (4.37 f/1000 + 1) Hz, valid 100 Hz-10 kHz. Computed: about 36 Hz wide at 100 Hz, about 133 Hz at 1 kHz. So the ear's frequency resolution is narrow in absolute Hz in the bass and wider in the highs, roughly constant on a log scale above about 500 Hz.
- Masking spreads upward: a low-frequency masker hides a wider range above it than a high one hides below (Wikipedia, Auditory masking). That is why a loud bass or kick buries the low-mids and why cutting the low end of everything that does not need it (HPF) clears the mix more than boosting highs.
- Temporal masking: a loud sound also masks what comes just after it (about 100 ms) and slightly before it (about 20 ms) per Wikipedia. A long reverb tail or sustained 808 hides the next quiet note; short, tightly gated sounds clear space for transients.
- Applied moves:
  - Two elements with the same fundamental range (kick and 808, vocal and lead synth in the 1-3 kHz band) fight in the same band. Give each a home: carve a dip in one where the other lives, or separate in time (sidechain), or in space (pan).
  - "Muddy" is usually many sources stacking in about 120-500 Hz; fix by removing low-mid from the non-owners, not by boosting highs.
  - EQ carving beats raising faders: a 2-3 dB cut in the masker often reveals the masked part at lower total level.
  - Panning separates streams: two similar sounds are easier to tell apart when they come from different places (auditory scene analysis; spatial separation and onset/spectral differences promote separate streams).

### 3. Time cues: precedence and Haas
- Two copies of a sound arriving within about 1-5 ms are fused as one source; below about 2 ms the position is between the two speakers (summing localization); between 2-5 ms the first arrival decides the direction. For speech and music, the fused window extends to about 40 ms; above about 50 ms most sounds split into an echo (Wikipedia, Precedence effect; numbers depend on the signal).
- Haas: a single reflection arriving 5-30 ms after the direct sound can even be up to 10 dB louder and still not be heard as a separate echo, and it adds loudness and spaciousness.
- Applied moves:
  - Short delay widening ("Haas widener", 10-30 ms delay on one side) makes a mono source feel wide and keeps the original's position. Cost: comb filtering when summed to mono (the delayed copy cancels certain frequencies). Check in mono.
  - Time-align doubles and stacked kicks before panning; a few ms of offset changes phase and weight.
  - Delay throws: set the delay time and feedback so repeats land after the fusion window to read as echoes, or inside it to read as thickness. Tempo-synced delays that land on the groove vs off it change the feel.
  - Pre-delay on a reverb (about 10-40 ms) keeps the dry transient clear of the tail; shorter pre-delay pulls the source back into the space.

### 4. Stereo localization and why mono compatibility matters
- Left-right position is read from two cues: interaural level difference and interaural time difference (standard result; magnitudes not re-checked in this session; ITD tops out under about 1 ms for a human head). Level differences dominate for high frequencies, timing for low frequencies. So hard-panning bass gives an odd, unlocatable low end, and pan-law/level choices matter more for highs.
- A phantom center between two speakers only works if you sit in the sweet spot. On a phone, a single speaker, a Bluetooth speaker, a club system or a mono-summed stream, the sides collapse into the center; the sum is L+R. Anything out of phase between channels cancels in that sum (the mono check in [[mix-translation-and-stereo]]).
- Feedback like "too ear-split, I want it more mono-solid" maps to: stereo placement should serve the song; the center stays solid and mono-safe; width is added by doubles, delays and reverb returns on the sides, not by widening the low end.
- Rules that follow from the cues: bass and kick mono (low frequencies carry little directional info anyway and bass out of phase is the first thing that vanishes on small speakers); keep lead vocal anchored center; use width for what is not the song's weight (pads, ambience, doubles).
- Headphones vs speakers: on headphones each ear gets only its own channel (no crosstalk), so hard-panned parts feel extreme and "inside the head"; on speakers both ears hear both channels. Check at least once on each.

### 5. Loudness: LUFS is a model, not the ear
- LUFS (ITU-R BS.1770 K-weighting) approximates perceived loudness by weighting frequencies the way the ear does and measuring over time. Windows: momentary 400 ms, short-term 3 s, integrated for the whole program with gating (below -70 LUFS ignored; then data 10 LU under the running level dropped). 1 LU = 1 dB. EBU R128's target is -23 LUFS integrated, true peak max -1 dBTP (EBU Mode, Wikipedia); streaming targets (about -14 for Spotify) are in [[mix-translation-and-stereo]].
- Why it matters: platforms turn loud tracks down, so crushed dynamics earn nothing, and the equal-loudness effect means the louder master wins in A/B anyway. Judge a master against references after matching their integrated LUFS.
- The meter does not see: spectral balance, stereo width, transient punch. Two tracks at -14 LUFS can feel very different. Use the meter to compare, the ears to decide.
- About 1 dB is the difference limit people can notice in loudness (Wikipedia: JND for amplitude is around 1 dB, depends on level and signal), so sub-dB gain moves are only audible in direct A/B, but a 1-2 dB lift is enough to make something "sound better" without being better.

### 6. Ear fatigue
- Long sessions at high level shift thresholds temporarily and make you chase brightness and low end. (Standard practice; not sourced here.) Rules of thumb used by engineers: take a short break roughly every hour, reference against a commercial track after the break, make final EQ calls fresh, and keep monitoring moderate.
- Constant exposure also makes a persistent tone or hiss stop being noticed; when you return, the problem is obvious. Fresh-ears checks are real tests, not superstition.
- Bass-heavy or bright-heavy mixes at high level cause earlier fatigue than balanced ones; use short A/B comparisons (about 10-30 s) rather than long loops.

### Applied examples
- **FL Studio mixing:** mute everything, add elements back in order of importance while solving each masking pair; level-match plugin on/off with the plugin's gain trim; check mono and a phone-sized speaker at the end. Use the FL tools (analysis) for numbers, ears for the call; see [[plain-words-to-fixes]].
- **JUCE plugins:** provide an output trim or auto gain-match so users can A/B fairly; a "bypass" that is quieter or louder than processed biases every test. Smooth parameter changes so no zipper noise sounds like a click (see [[juce-audio-thread-realtime-rules]]).
- **Games:** sound effects compete in the same bands as music and dialogue; duck music under key SFX and dialogue (masking), keep low-frequency impacts mono/center and use stereo for ambience and positional cues.
- **UI sound:** short sounds (under about 100 ms) with energy at about 2-4 kHz cut through background noise but fatigue fast; keep repeating UI sounds soft and low-passed.
- **Video:** dialogue lives in the 1-4 kHz range; music under it needs a midrange dip (masking), not just lower volume.

## Gotchas
- Equal-loudness curves are averages for young, healthy ears and pure tones; real music and individual hearing vary (age shifts the high end).
- Mid-range masking threshold numbers (critical bands, temporal windows) differ by signal and listener; the figures here are the ones the sources give, not constants of nature.
- Precedence-effect windows are signal-dependent (clicks fuse for a few ms, speech and piano up to about 40 ms; steady sounds can stay fused to 1-2 s). Do not present 30 ms as a law.
- Stereo wideners and phase tricks can sound huge on headphones and vanish in mono; always fold down.
- "Add highs to make it clearer" often just raises fatigue; check whether masking in the low-mids was the actual problem.
- A mix that translates sounds right at several levels and on several systems; one system and one level is only a guess.

## Related
- [[mix-translation-and-stereo]] — recipes, mono checklist, streaming loudness table
- [[plain-words-to-fixes]] — plain words mapped to mix moves
- [[rap-vocal-chain]] — vocal clarity and the 2-5 kHz region
- [[pcwin-audio-latency-for-daw]] — timing side of hearing in the DAW
- [[time-perception-and-sync-thresholds]] — how late a sound can be before it sounds late
- [[gl-audio-design]] — masking and loudness applied to game audio mixing
- [[juce-dsp-building-blocks-cookbook]] — what each DSP block does to what you hear
- [[math-decibels-and-log-scales]] — dB and loudness scales
- [[snd-how-sound-and-hearing-work]] — sound and hearing basics behind these effects
- [[snd-critical-listening-training]] — ear training that uses these effects
- [[mix-balance-and-low-end]] — masking applied to low-end balance

## Sources
- Wikipedia, Equal-loudness contour (ISO 226:2003/2023 facts): https://en.wikipedia.org/wiki/Equal-loudness_contour (checked 2026-12-03)
- Wikipedia, Critical band (ERB formula, masking within critical band): https://en.wikipedia.org/wiki/Critical_band (checked 2026-12-03)
- Wikipedia, Auditory masking (upward spread, temporal masking figures): https://en.wikipedia.org/wiki/Auditory_masking (checked 2026-12-03)
- Wikipedia, Precedence effect (time windows, Haas): https://en.wikipedia.org/wiki/Precedence_effect (checked 2026-12-03)
- Wikipedia, EBU R 128 (LUFS windows, gating, -23 LUFS): https://en.wikipedia.org/wiki/EBU_R_128 (checked 2026-12-03)
- Wikipedia, Just-noticeable difference (about 1 dB): https://en.wikipedia.org/wiki/Just-noticeable_difference (checked 2026-12-03)
- Wikipedia, Auditory scene analysis (stream segregation cues): https://en.wikipedia.org/wiki/Auditory_scene_analysis (checked 2026-12-03)
- Primary standards named, not opened: ISO 226, ITU-R BS.1770, EBU R128 text; Bregman, Auditory Scene Analysis (book)
