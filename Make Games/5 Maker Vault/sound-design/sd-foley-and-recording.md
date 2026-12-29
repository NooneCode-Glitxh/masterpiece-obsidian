---
description: 'Making your own source sounds at home: phone or mic recording basics, classic foley stand-ins (celery bones, leather glove wings, cornstarch snow), recording footsteps and cloth, and cleaning noise with Audacity. Read before recording or cleaning up a sound for a game.'
tags: [sound-design, foley, recording, audacity]
updated: 2026-12-03
---
# Foley and recording

Own recordings make a game sound unlike every other CC0 project. Layering rules: [[sd-fundamentals]]. Mics and room: [[gear-recording-vocals-cheap]], [[gear-room-treatment-diy]].

## Recommendations
- Studio gear is not needed. A phone voice memo app in a quiet room, or a vocal mic, is enough as a layer source.
- Check recordings on headphones at a safe level (hearing protection).

## How-to / examples

### Recording basics
- Quiet room, no fan, fridge or PC noise if you can help it. Close to the source, 10 to 30 cm, because proximity beats room noise [est, common practice].
- Record each hit 5 to 10 times. Variation is free this way ([[sd-game-implementation]]).
- Peak around -12 to -6 dBFS. Never clip; a clipped recording cannot be fixed. Leave a second of silence at the start for a noise profile.
- Phone: use a plain recorder app or the camera video audio; turn off any auto gain or noise suppression if the app allows it (not checked per phone).
- Save WAV or the highest quality the app gives, 44.1 or 48 kHz. Edit in the DAW or Audacity, export WAV ([[sd-game-implementation]]).
- Soft furnishings help: record into a closet with clothes or under a duvet to kill room echo [est].

### Classic foley stand-ins [secondary]
| Sound | Trick |
|---|---|
| Breaking bone | Snap a celery stalk or a head of lettuce; one horror foley artist wraps a chamois around the celery first, then layers wet cloth and voice |
| Bird wings, flapping | Flick or wave a pair of leather gloves; latex gloves or an umbrella open and close also work |
| Snow footsteps | Cornstarch in a cloth pouch, crunched or squeezed |
| Horse hooves | Two coconut halves clapped together |
| Body punches | Phone book or paperback hit, sources differ on which |
| Footsteps | Stand-in surfaces match footwear; match shoe and floor to the scene |

Other ideas to try (not from the sources, tested only by logic): wet sponge squeeze for gore, ziplock bag crinkle for fire, a zipper for a ratchet, a metal spoon on a pan for a coin, a stack of poker chips or washers for casino chips, a deck of cards for shuffles.

### Footsteps
- Two events per step: contact and scuff or heel and toe. Record each surface separately (tile, wood, carpet, gravel, grass).
- 3 to 5 clips per surface, walk and run sets ([[gl-audio-design]]).
- Record cloth (jacket movement) as its own layer so it can sit under any surface.
- Trim each step to its own file, normalize them to a similar loudness, and keep the pitch random range small.

### Cleaning noise with Audacity (free) [src, Audacity manual]
Works on steady noise such as hiss, hum, fan. It does not work on clicks, pops or irregular noise.
1. Select a stretch with only the noise, at least 2048 samples (about 0.05 s at 44.1 kHz); longer is better.
2. Effect > Noise Reduction > Get Noise Profile. The profile is not saved when Audacity closes.
3. Select the whole clip, set values, Preview (listen to Residue to check you are not removing real sound), then Reduce.
- Defaults: Noise reduction 6 dB, Sensitivity 6.00, Frequency smoothing 6 bands. Use the lowest reduction that works.
- If you hear short random tones ("tinkly bells"), lower Sensitivity or set smoothing between 1 and 6.
- Do notch filter or click removal before noise reduction; do compression and effects after.
- Noise close in level or pitch to the wanted sound cannot be removed without damage. Re-record instead.
- RX Elements: ownership not checked. If you have it, Voice De-noise and De-click do the same job more gently.

### Turning a recording into a game sound
Trim, fade ends, high-pass the rumble (about 80 to 120 Hz for most foley), EQ the one band that defines it, add the sub or tail layer from [[sd-game-sfx-recipes]], pitch down for bigger.

## Gotchas
- Room reverb baked into a recording cannot be removed, and it clashes with the engine's reverb. Record dry.
- Sounds recorded near a PC fan bring the same noise into every copy.
- Do not pitch down a lot on a thin recording; it sounds slow, not big.
- Using voices of others, or copyrighted audio from videos as a layer, is not clear for release ([[copyright-basics-and-fair-use]]).

## Related
- [[sd-fundamentals]] — how to layer what you record
- [[sd-game-sfx-recipes]] — recipes that use recorded layers
- [[gear-recording-vocals-cheap]] — budget mic and setup
- [[gear-room-treatment-diy]] — cheap room fixes
- [[free-game-assets]] — when not to record, just download CC0
- [[snd-how-processors-interact]] — order of EQ, compression, saturation

## Sources
- https://manual.audacityteam.org/man/noise_reduction.html — steps, defaults, limits (checked 2026-12-03)
- https://www.npr.org/2007/02/20/7400850/how-hollywood-makes-noise — foley overview (search result only, not read, 2026-12-03)
- https://www.motionpictures.org/2012/10/did-you-hear-that-nightmare-on-elm-street-foley-artist-gary-hecker-reveals-how-horror-movies-scariest-sound-effects-are-made/ — celery and chamois trick (search summary, checked 2026-12-03)
- https://www.premiumbeat.com/blog/art-of-making-sound-effects — gloves, coconuts, cornstarch (search summary, checked 2026-12-03)
