---
description: 'Decibel math (gain to dB and back), dBFS vs LUFS, octaves, semitones and cents, MIDI note to Hz, and why sliders for gain and frequency need log or skewed curves. Read before writing any audio gain, EQ, pitch, meter or parameter-range code.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Decibels and log scales

Use when: JUCE parameters, FL Studio gain staging talk, volume sliders in games or apps, pitch shifting, EQ frequency ranges, meters, anything where "twice as much" should feel like equal steps.

## Decibels
Hearing and gain are ratios, so audio uses logarithms.
```
gain_dB  = 20 * log10(amplitudeRatio)         amplitude (voltage, sample value)
gain_dB  = 10 * log10(powerRatio)             power, energy
linear   = 10^(dB / 20)
```
Anchors (verified by script):
| dB | amplitude ratio |
|---|---|
| +6.02 | x2 |
| 0 | x1 (unity) |
| -6.02 | x0.5 |
| -20 | x0.1 |
| -60 | x0.001 |
| -inf | 0 (silence) |
So "-6 dB" is half the amplitude, "+3 dB" is double the power (10*log10(2) = 3.01) but only x1.41 amplitude. Adding dB = multiplying gains: two -6 dB stages = -12 dB = x0.25. Mixing two uncorrelated equal signals gains about +3 dB; two identical signals gain +6 dB.
```cpp
// C++ (JUCE has juce::Decibels::decibelsToGain / gainToDecibels with a -100 dB floor)
float gainToDb(float g)  { return 20.0f * std::log10(std::max(g, 1.0e-5f)); }  // floor avoids log10(0) = -inf
float dbToGain(float db) { return std::pow(10.0f, db / 20.0f); }
```
```gdscript
# Godot has linear_to_db() and db_to_linear(); AudioServer bus volume is in dB
AudioServer.set_bus_volume_db(bus, linear_to_db(slider_value))   # slider 0..1 -> dB
```
```lua
-- Roblox Sound.Volume is linear (0 to 10); convert yourself
local function dbToGain(db) return 10 ^ (db / 20) end
```
```js
// Web Audio GainNode.gain is linear
const dbToGain = db => 10 ** (db / 20);
node.gain.setTargetAtTime(dbToGain(-6), ctx.currentTime, 0.02); // smooth, avoids clicks
```
- A volume slider mapped linearly to gain feels wrong: most of the useful range is crammed into the bottom of the slider. Map the slider to dB (for example -60 to 0) or use `gain = slider^2` to `slider^3` as a cheap curve.

## dBFS, LUFS, peak vs loudness
- dBFS: level relative to digital full scale. 0 dBFS is the loudest a sample can be; every digital level is negative. Float processing can exceed 0 internally but the output clips at 0 dBFS.
- Peak (dBFS or true peak) measures the highest sample; it does not tell loudness. RMS and LUFS estimate perceived loudness.
- LUFS (ITU-R BS.1770, K-weighted, gated). Integrated LUFS is the whole-track average. Spotify normalizes to -14 LUFS integrated by default (Spotify for Artists, checked 2026-12-03). The EBU R128 broadcast target is -23 LUFS (known value, not re-fetched here). A track louder than the target is turned down, not penalized by hearing; a track quieter may be turned up.
- 1 LU = 1 dB of loudness change. Headroom for mastering: leave true peak around -1 dBTP so lossy codecs do not clip (common practice, platform guidance varies).
- Gain staging in a DAW: keep individual tracks peaking around -18 to -6 dBFS so plugin and master stages have headroom; this is practice, not law. See [[fl-studio-workflow]] and [[mix-translation-and-stereo]].

## Pitch is logarithmic too
```
octave           = frequency x2
semitone ratio   = 2^(1/12) = 1.059463   (12 equal steps per octave)
cent             = 1/100 semitone; ratio 2^(1/1200)
MIDI note n to Hz: f = 440 * 2^((n - 69) / 12)        A4 = note 69 = 440 Hz
Hz to MIDI note:   n = 69 + 12 * log2(f / 440)
cents between f1 and f2: 1200 * log2(f2 / f1)
```
Verified: note 60 (middle C) = 261.626 Hz; note 21 (lowest piano A) = 27.5 Hz; 440 vs 441 Hz = 3.93 cents. Pitch shift by n semitones multiplies playback rate by `2^(n/12)`.
```js
const midiToHz = n => 440 * 2 ** ((n - 69) / 12);
const hzToMidi = f => 69 + 12 * Math.log2(f / 440);
```
Speaking of tempo: BPM to ms per beat = `60000 / bpm`; delay of a dotted eighth = `60000 / bpm * 0.75`.

## Sliders: why linear sliders feel wrong
Frequency 20 Hz to 20 kHz: a linear slider puts 10 kHz at the halfway point, so the entire bass and mid range (where most musical detail lives) squeezes into the first 5 percent. Map position to value exponentially:
```
value = min * (max/min)^pos          pos in 0..1;  inverse: pos = log(value/min) / log(max/min)
```
Midpoint of 20 Hz to 20 kHz becomes 632 Hz (the geometric mean, sqrt(20*20000)).
JUCE NormalisableRange: a skew factor below 1 gives the low end more slider length; `setSkewForCentre(1000.0f)` makes the middle of the slider equal 1 kHz. The mapping in the JUCE source is `proportion^skew` (my recollection of `juce_NormalisableRange.h`; docs only describe the behavior), and the centre skew is `log(0.5) / log((centre-start)/(end-start))`.
```cpp
juce::NormalisableRange<float> freqRange (20.0f, 20000.0f, 0.0f, 1.0f);
freqRange.setSkewForCentre (1000.0f);   // slider middle = 1 kHz
// gain in dB: just make the parameter in dB (-60..+12) and convert with dbToGain in processBlock
```
Same idea for any "multiplicative" quantity: zoom, playback speed, camera exposure, ADSR times (attack 1 ms to 5 s), game volume sliders.

## Gotchas
- 20*log10 for amplitude, 10*log10 for power. Mixing them gives a 2x error in dB.
- `log10(0)` is -inf; clamp to a floor (-100 dB) before display or math.
- Convert dB to linear on parameter change, not per sample with `pow` in the audio thread; smooth the linear gain (see [[math-interpolation-easing-and-smoothing]]) to avoid zipper noise.
- Panning that keeps loudness constant uses equal-power gains `L=cos(p*pi/2), R=sin(p*pi/2)`, which are -3 dB at center; linear pan dips by 3 dB in the middle.
- "Louder sounds better" bias: match loudness (within 0.5 dB) before A/B comparing plugins or masters.
- Displaying: show dB with 1 decimal, and "-inf" below the floor, never "-100.0".

## Related
- [[juce-parameters-state-and-presets]] — parameter ranges, skew and state in JUCE
- [[juce-dsp-building-blocks-cookbook]] — gain, smoothing, filters in processBlock
- [[mix-translation-and-stereo]] — level and loudness checks across systems
- [[math-interpolation-easing-and-smoothing]] — smoothing gain changes
- [[gl-audio-design]] — game volume sliders and bus gain
- [[psychoacoustics-for-mixing]] — equal-loudness and perceived loudness
- [[snd-how-sound-and-hearing-work]] — dB and hearing basics in audio terms
- [[snd-how-processors-interact]] — gain staging with dBFS math
- [[mix-reading-the-audio]] — reading meters in dB and LUFS
- [[master-how-mastering-works]] — loudness targets in LUFS and true peak

## Sources
- Spotify for Artists, Loudness normalization: https://support.spotify.com/us/artists/article/loudness-normalization/ (checked 2026-12-03)
- JUCE NormalisableRange docs: https://docs.juce.com/master/classNormalisableRange.html (checked 2026-12-03; skew exponent formula not on the page)
- dB, MIDI and cents formulas run in Python 2026-12-03. EBU R128 -23 LUFS and equal-power pan law from general knowledge, not fetched.
