---
description: 'AI video generation for trailers and promo (Veo, Kling, Runway, Sora status), free-tier limits and commercial terms, captions and thumbnails, and where AI footage fits in a game or music promo without breaking Steam, itch or YouTube rules. Read before making AI video for a trailer, teaser or short.'
tags: [ai-for-creators, video, promo]
updated: 2026-12-03
---
# AI video and promo

Promo should be real footage first: gameplay capture, your own mods and music ([[short-form-video]], [[auto-clipping-pipeline]]). AI video is a garnish, not the trailer.

## Recommendations
- A game trailer shows the game. Steam requires marketing to match the game, so AI footage must not show features that are not there ([[aic-rules-and-disclosure]]).
- Render a 5-second test and look at it before spending more credits.

## How-to / examples
| Tool | Good at | Free tier and terms (2026, all [secondary] unless noted) |
|---|---|---|
| Veo (Google, via Flow / Gemini API) | Realistic motion, built-in audio | Veo 3.1 Lite listed at $0.05/s (720p) and $0.08/s (1080p). Free output has a "Made with Veo" watermark and no commercial license |
| Kling | Cheap daily credits, good motion | 66 credits/day free, 720p, watermark, no commercial use; paid about $0.10/s for Kling 3.0 (one source) |
| Runway | Editing tools, control | 125 one-time free credits, no commercial use; Standard about $15/mo with commercial use |
| Sora (OpenAI) | Was the headline tool | One roundup says the app closed 26 Apr 2026 and the API 24 Sep 2026. Single secondary source; confirm before relying on it |
- Prices come from SEO roundups that disagree. Vendor pages were not read. Check before paying.
- Pattern: free tier means watermark plus no commercial use. Commercial rights start on paid plans.

### Where AI footage fits
- Abstract intro loops, logo stingers, background plates, album-visualizer clips, lyric-video backdrops.
- Poor fit: character action, UI, anything the viewer will compare to the real game. Hands, text and physics drift.
- Clips are 5-10 seconds. Edit in DaVinci Resolve ([[davinci-resolve-workflow]]); export per [[platform-export-specs]].
- Generation is a cloud job. Local video models exist but need a lot of VRAM; see [[toolbox-local-ai]].

### Captions and thumbnails
- Captions: speech-to-text models such as Whisper run locally and are the usual free route (general knowledge, not checked this round). Resolve also has built-in transcription (not re-checked). Always proofread names and slang.
- Thumbnails: generate a background or prop with an image tool ([[aic-image-and-texture]]), then compose text and the real game screenshot yourself. Rules for clicks and titles: [[youtube-titles-thumbnails]].
- Real screenshots and capture beat generated art for Steam capsules; Steam only reviews shipped content for AI, but store art that misleads can fail marketing consistency.

### Platform rules that touch promo
- YouTube: disclose realistic AI-made or altered content in the upload "Altered content" setting; clearly unrealistic content and minor edits are exempt; disclosure does not hurt monetization [src]. July 2026 wording on "inauthentic content" targets generic, repetitive, mass-produced AI videos [secondary].
- Steam: AI disclosure covers content players consume in the game. Trailers are marketing, not shipped content, but must match the game [src, Content Survey wording].
- itch.io: project-level AI tags apply to project content; store-page media not checked.
- Roblox and Modrinth: see [[aic-rules-and-disclosure]].

## Gotchas
- Free-tier clips with a watermark cannot go in a release. Re-render on a paid month, or leave them out.
- Likeness: never prompt real people, streamers or known IP.
- Watermarks and C2PA metadata may flag the video as AI on upload; disclose it.
- Credits burn on retries. Cap tries per shot.

## Related
- [[short-form-video]] — vertical clips from real footage
- [[auto-clipping-pipeline]] — automated cuts
- [[platform-export-specs]] — export sizes
- [[youtube-titles-thumbnails]] — thumbnail and title rules
- [[mod-and-game-pages]] — store page media
- [[aic-rules-and-disclosure]] — the platform table
- [[aic-image-and-texture]] — stills for thumbnails

## Sources
- https://support.google.com/youtube/answer/14328491 — YouTube altered content disclosure, search summary, checked 2026-12-03
- https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ — monetization wording, search result
- https://invideo.io/blog/ai-video-model-pricing — per-second rates (vendor blog), search result
- https://www.getaiperks.com/en/blogs/70-free-ai-video-credits-2026 — free credits, search result; Sora dates in a coverr/aiperks style roundup, unverified
