---
description: 'Rhythm games (note-highway, VR slicing, rhythm-hybrids): what makes timing fun, latency calibration, music licensing and a solo scope. Beat Saber, NecroDancer and Rhythm Doctor evidence. Read before designing any music-driven action.'
tags: [game-genres]
updated: 2026-12-03
---
# Genre: rhythm

Tags: **[src]** = page I fetched; **[snip]** = search summary only; **[rule]** = my judgment, unsourced.

## How-to / examples

### Fantasy and loop
- Fantasy: you are performing the song; the music rewards your body.
- Second: hit a note on the beat. Minute: a phrase of patterns, combo grows or breaks. Session: a setlist or a run through a track list, 15-45 min **[rule]**.
- Sub-types: **note highway** (Guitar Hero/osu-style), **VR slicing** (Beat Saber), **rhythm hybrids** (NecroDancer = roguelike moving on the beat; Rhythm Doctor = one-button medical rhythm puzzles).

### What makes it fun (levers)
- **Flow with the music**: patterns that follow melody and rhythm so inputs feel like playing, not reacting. Beat Saber's team said they built what they wanted to play; Ilavský started after buying a Vive and finding existing rhythm games disappointing **[snip: Road to VR, Red Bull, UploadVR]**.
- **Body-puzzle**: Beat Saber is described as puzzles your body solves, with note layout designed to be physically readable **[snip: Road to VR title/interview summary]**.
- **Immediate feedback**: judgement text, hit sound on the same frame, combo meter, screen pulse on beat. Feel numbers: [[game-feel]].
- **Hybrids**: Ryan Clark of NecroDancer said it began as a prototype where moving felt like moving to a beat, then merged with roguelike structure; a beat-detection feature lets players use their own music **[snip: Gameranx, Destructoid]**.
- **Simple core, hard expansion**: Rhythm Doctor's team says moving from "press space on the 7th beat" to a larger design is hard work; the game has been in development since 2014 **[snip: Gaming Trend interview]**.

### Difficulty and onboarding
- Multiple difficulty tiers per song, practice mode with slowdown, and a calibration screen are standard **[rule]**. A tutorial that teaches the first pattern in 30 seconds.
- Latency calibration (audio and visual offset) is not optional on PC: sound card, Bluetooth and display add delay. See [[pcwin-audio-latency-for-daw]] and [[pcwin-input-and-display-latency]] for what a Windows player may be fighting.
- Always provide a toggle to turn off screen effects that obscure the lane ([[game-onboarding-and-accessibility]]).

### Hits vs flops
- **Beat Saber**: videos viewed over a billion times collectively, over 100,000 sold in one month **[snip]**. The gimmick looked incredible in a clip, a VR killer app for an early market.
- Flop pattern **[rule]**: a rhythm game that needs music rights it cannot afford, or where charts feel random compared to the song.
- Rhythm hits tend to be either **platform-defining** (VR) or **hybrid** (roguelike + rhythm), not another generic note highway.

### Audience and discovery
- Players: music fans, skill-chasers (leaderboards, accuracy), VR owners, streamers who show off high scores. Quantic Foundry did not give a rhythm-specific cut in what I read.
- Discovery: short clips with the song audible ([[short-form-video]]), Steam rhythm tag, osu!/custom chart communities, YouTube let's plays. Music trending on TikTok/YouTube drives interest if licensed.

### Monetization
- Premium indie $5-$25; VR $30; extra song packs (DLC) are the dominant model; licensing means pack pricing (Beat Saber sold track packs) **[rule]**. F2P rhythm exists on mobile via gacha/events. Original music removes licensing cost.

### Solo-dev scope
- Feasible if **you make or commission the music**: a developer who also produces music has the advantage, and a game with original tracks is the natural fit **[rule]**.
- Charting is the hard labor: hours per song; an editor or auto-chart plus manual polish helps.
- Licensed pop music is a legal/financial problem; avoid.
- Engine: audio timing in Godot needs a dedicated clock based on audio playback position, not the frame timer **[rule]**.

### Minimum fun prototype
One 60-second track at 120 BPM, four lanes, four buttons, perfect/good/miss windows, a calibration offset slider. Test with the music off and eyes closed: if the beat sound is wrong, fix timing before charts. Then chart 30 seconds you love and play it fifty times.

### Examples (own words)
- **Beat Saber**: slice blocks to the beat with two light sabers; works because it looks good in a clip.
- **Crypt of the NecroDancer**: dungeon crawler where every move happens on the beat.
- **Rhythm Doctor**: one-button heartbeat puzzles with surprising twists.
- **osu!** and similar: community-driven charts and global leaderboards **[rule]**.

## Gotchas
- Using `_process` delta for timing drifts; use the audio playback position.
- Bluetooth headphones can add 100+ ms; warn users or calibrate.
- Music pirated or sampled from commercial tracks can get a store page removed.
- Hit window leniency decides the genre feel; test with non-gamers.

## Related
- [[game-feel]] — impact and beat-synced feedback
- [[pcwin-audio-latency-for-daw]] — audio path latency on Windows
- [[pcwin-input-and-display-latency]] — input and display delay
- [[genre-roguelike]] — NecroDancer hybrid structure
- [[time-perception-and-sync-thresholds]] — audio-video sync limits and calibration
- [[gl-audio-design]] — audio buses and sync design for the music

## Sources
- Road to VR, Beat Saber creator interview https://www.roadtovr.com/beat-saber-voices-of-vr-interview-jan-ilavsky-jaroslav-beck/ (search summary)
- Red Bull, Beat Saber launch interview https://www.redbull.com/int-en/beat-saber-launch-interview (search summary)
- Gameranx, NecroDancer interview https://gameranx.com/features/id/17305/article/crypt-of-the-necrodancer-interview-an-accidental-roguelike-rhythm-game/ (search summary)
- Gaming Trend, 7th Beat Games interview https://gamingtrend.com/feature/interviews/is-there-a-rhythm-doctor-in-the-house-7th-beat-games-members-on-game-development (search summary)
- All checked 2026-12-03. Sales for NecroDancer and Rhythm Doctor not found.
