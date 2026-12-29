---
description: 'Cover art file specs and rejection rules by distributor and store (DistroKid, TuneCore, Spotify, Apple), plus Spotify Canvas and YouTube art track facts. Read before exporting any cover or Canvas for upload.'
tags: [design-art, cover-art, music]
updated: 2026-12-03
---
# Cover art specs and rules

The Spotify and Apple numbers are already in [[release-checklist]]; this note adds distributor rules, Canvas and YouTube. DistroKid and TuneCore help pages returned HTTP 403 when fetched, so their numbers below come from search summaries and are marked [secondary].

## Recommendations
- One master: 4000x4000 px, sRGB, flat PNG or JPG (high quality), no embedded profile problems. Export a 3000x3000 JPG copy if a distributor caps size. This satisfies every row in the table.
- Text on the art: artist name and title only, and it must match the metadata you type at upload.

## How-to / examples
| Where | Size | Format / color | Source |
|---|---|---|---|
| Spotify | square, 640 to 10,000 px | TIFF, PNG, JPG; sRGB 24-bit; no embedded profile or orientation metadata | [src] in [[release-checklist]] |
| Apple Music | square, 4000x4000 min (artists page); older partner page 3000 rec., 1400 min | JPG, PNG, GIF | [src] in [[release-checklist]] |
| TuneCore | perfect square, 1600x1600 to 3000x3000 | JPG, PNG, GIF; RGB (b/w ok); 72 dpi min, 300 better; under 10 MB | [secondary] search summary of its help page |
| DistroKid | perfect square; 3000x3000 usual, 1600 sometimes quoted as minimum | JPG or PNG; RGB; avoid CMYK | [secondary] third-party guides only |

**What gets rejected** (Apple rules [src]; the rest [secondary])
- Not square, too small, blurry, pixelated or tilted.
- URLs, social handles, emails, store or format logos (vinyl, CD, "on Spotify"), barcodes, prices, promo wording, year or date.
- Text that does not match the release title or artist name in the metadata.
- Images you have no rights to (stock without a license, brand logos, someone else's photo). Rights detail: [[client-work-ip-and-stock-licenses]], [[copyright-basics-and-fair-use]], [[ai-generated-content-rights]] (AI art disclosure rules at distributors).
- CMYK files, or files that error on upload. TuneCore says re-exporting as PNG fixes some encoding errors.
- Parental advisory logo only on explicit releases, and only the official one.

**Spotify Canvas** [src: Spotify guidelines page]
- 9:16 vertical, 720 to 1080 px tall, MP4 or JPG, 3 to 8 seconds. File size not stated on that page.
- Loop types: continuous loop, hard cut, rebound (forward then reverse).
- Spotify advises: no talking, singing or rapping (too short to sync), no rapid cuts or flashing, keep key visuals away from the edges, skip artist and song name (Now Playing shows them).
- Design it from the cover: same palette and one moving element. Promo timing: [[music-release-promo]].

**YouTube art track** [src: YouTube help]
- Auto-generated video from the audio plus the release image, built from the distributor's feed; credit line reads "Provided to YouTube by <distributor>".
- It uses the first image in the delivery, so the cover you upload is the only art it shows. Title, artist, album and copyright line come from your metadata. Fix wrong info by redelivering metadata.
- Thumbnail work for your own uploads is separate: [[youtube-titles-thumbnails]].

## Gotchas
- Spec numbers differ between stores and drift. Check the distributor upload page on the day, not this table.
- A cover that looks fine at 4000 px can fail at 150 px (Spotify queue, Apple list). Test at small size: [[cover-art-design-craft]].
- Changing art after release goes through the distributor and can take days to reach all stores (not checked: timing per store).
- Generated or upscaled art that looks soft at 100% gets flagged as blurry: sharpen the source, do not just upscale.

## Related
- [[release-checklist]] — Spotify and Apple spec, ISRC, audio deliverables
- [[cover-art-design-craft]] — what to put on the cover
- [[logo-and-brand-process]] — small-size test list
- [[music-release-promo]] — Canvas and pre-save timing
- [[ai-generated-content-rights]] — AI art and distributors
- [[client-work-ip-and-stock-licenses]] — photo and stock licensing

## Sources
- https://support.spotify.com/us/artists/article/canvas-guidelines/ — Canvas specs, checked 2026-12-03
- https://support.spotify.com/us/artists/article/cover-art-requirements/ — Spotify art (via [[release-checklist]])
- https://artists.apple.com/support/1120-cover-art — Apple rules (via [[release-checklist]])
- https://support.google.com/youtube/answer/6007071 — art track definition (seen in search results, page not fetched)
- https://support.tunecore.com/hc/articles/115006685728 — TuneCore artwork (search summary; direct fetch blocked)
- https://unanswered.io/guide/distrokid-album-artwork-requirements — DistroKid figures, third party
