---
description: 'How to write a Modrinth or CurseForge mod page and an itch.io or Roblox game page that converts: platform rules, what top pages do, summary line, icon and thumbnail specs, description skeleton, changelog. Read before publishing or rewriting any mod or game page.'
tags: [promo-and-content]
updated: 2026-12-03
---
# Mod and game pages

Release mechanics (jar, versioning, CI) are out of scope; this is the page a stranger reads in 5 seconds. Labels: **(rule)** = platform's written rule, **(observed)** = seen on a live page on 2026-12-03, **(inference)** = my synthesis.

## Recommendations
- State the target loader and Minecraft version (for example Fabric 1.21.1) at the top of the page and in the version tags.
- Look of the page art follows the project's own identity, not a template ([[distinctive-design]]).

## How-to / examples
**What a visitor decides on, in order** (inference, consistent with the sources below): icon + title, one-line summary, first screenshot or GIF, the version/loader box, then the description.

**Modrinth** (rule = Modrinth Content Rules)
- Title is only the name, no filler (rule 5.2). Summary: small, unformatted, must not repeat the title (rule 5.3). Observed: Sodium "A high-performance rendering engine replacement for Minecraft, which greatly improves frame rates and reduces micro-stutter."; Lithium "No-compromises game logic optimization mod, useful for both single-player games and multi-player servers." Both say what it is and what you get.
- Description must explain (2.1): what it specifically does or adds, why someone should want it, and anything critical to know before downloading. No hiding info behind jargon. Needs a plain-text version. Headers are not for body text.
- Gallery images must be relevant and not give a false impression (rule). The gallery is its own tab, so put the best 1-2 images inside the description too (inference; observed: Farmer's Delight puts one banner in the body, the rest in the Gallery tab).
- Dependencies must be set in each version's Dependencies section (rule 5.6), e.g. Fabric API. Files with different functionality are separate projects, not versions (5.8).
- Links must lead to public, relevant resources (5.4): issue tracker, source, wiki, Discord. Observed: Sodium lists them in the sidebar.
- Generative AI: icon and gallery images may not be made or derived from generative AI output (rule 6.2); descriptions, summaries and changelogs that are AI-generated must be disclosed (per Modrinth's AI-policy announcement, found via search; read the current rules page before publishing). Plan hand-made or hand-edited art for the icon and gallery ([[real-art-routes]]).
- Reportable reasons include "Poor description" and "Invalid metadata", so a thin page can be taken down.
- Observed structure of two strong pages: Lithium is about 300 words, one-sentence definition first, then Installation, Configuration, Reporting Issues, compatibility mostly in the sidebar. Farmer's Delight (Fabric port): banner, breaking-changes warning in a blockquote, Getting Started, FAQ, Links. Sodium opens with a donation appeal before the product text, which is the opposite of the rule above; do not copy it.

**CurseForge** (CurseForge blog and moderation help)
- Summary gives purpose and synopsis; description must say what the project adds or changes. Avoid filler like "adds items to the game" (CurseForge blog "how to create the best project page").
- Storytelling is fine if it supports the functional info. Plain language, make instructions and common questions easy to find, show features with images, turn on the carousel and order images so they show key features.
- Logo must be original: not a blank square, not a reused avatar, not a generic game graphic (moderation help via search). No pixel size is given for mods on the pages read (400x400 appears only for modpacks).
- Forks must say what changed from the original and not copy its description.
- Keep updating: small updates signal the project is alive (CurseForge "tips for new creators").
- Social links go at the bottom of the description or as badges at the top, reasonable size.

**Description skeleton for a mod** (inference; every line must be true)
```
[Bold one-sentence what it adds, plain words]

[1 GIF or screenshot of the main thing working]

## What it adds
- [3-6 bullets: thing, then what the player does with it]

## Requirements
- Minecraft 1.21.1, Fabric Loader, Fabric API [other deps]. Client / server / both.

## Install
Drop the jar in mods. [one line if config or a world setting matters]

## Known issues / compatibility
[Sodium/Iris state, other mods you tested, from [[render-compat-sodium-iris]]]

## Links
Issues | Source | Discord
```
- Changelog (Modrinth has a Changelog tab; no rules on its style): one version heading, then Added / Changed / Fixed lines a player can understand, and state when a save needs a fresh world (inference). Keep version numbers matching the file.

**itch.io** (itch.io quality guidelines)
- The cover image is the first thing on browse pages; GIFs are allowed but no flashing. Add screenshots; many browsers decide from them. No pixel dimensions on the page read; use the page editor's recommended size.
- Be ready before you publish: a new page enters the Most Recent list once. Draft or restricted pages can be shared without being listed, so test the page privately first.
- Metadata must be honest (platforms you actually tested, languages included). Use suggested tags, no synonyms, no title or your name as a tag. AI-generated content must be disclosed in the AI Disclosure section.
- Self-promotion belongs on the Release announcements board, not in other people's comments or unrelated communities. Do not clone pages for minor changes; that hurts visibility.

**Roblox game page**
- Icon: square, at least 512x512, previews down to about 150x150 in places, so details must read small. Show theme/genre; avoid a tiny symbol in a corner. Must pass moderation.
- Thumbnails: up to 10 images or videos, 16:9, ideally 1920x1080, jpg/gif/png/tga/bmp; non-16:9 is stretched. They must show real gameplay: no features the game lacks, no enhanced graphics, no voice-over in videos, no ads or subjective claims. Keep key text off the bottom edge where player count can cover it.
- Thumbnail personalization needs 2-5 active thumbnails; Roblox reports an average +8.5% qualified play-through rate in its testing, up to +50% (Roblox's own figure). Test new thumbnails with a major update, then hold changes until the next update.
- Discovery: Roblox lists play-through rate, first-play bounce rate, play days and playtime per user as the main recommendation signals, measured per user so small games are not disadvantaged. Users acquired through ads do not count toward the Recommended-for-You signals. Accurate title, icon and thumbnails matter because a misleading page raises first-play bounce. See [[monetization-and-retention]] for the first 5 minutes.

**Capsule / cover readability** (Chris Zukowski, howtomarketagame.com, a games-marketing practitioner; Steam-focused, the principle carries)
- Shoppers should know the genre before clicking; use the genre's recognizable symbols. He says people give capsule art "a nanosecond". He advises not drawing it yourself unless you are an illustrator.
- Small-size test (a secondary source, unverified): view the small capsule at 120x45 px; if the title is unreadable, simplify. Same idea for a Roblox icon at 150 px and a Modrinth icon in the search list.

## Gotchas
- Do not lead with a donation ask or a Discord banner; the description rule is what/why/need-to-know first.
- Banner and gallery art made with generative AI can be removed on Modrinth.
- Do not claim compatibility you did not test; mismatched version tags and missing dependencies cause bad reviews and "Invalid metadata" reports.
- Roblox thumbnails with exaggerated visuals are a moderation violation, not just bad taste.
- CurseForge has no published pixel spec for mod logos in the pages I could read; check the upload form.

## Related
- [[render-compat-sodium-iris]] — what to say about Sodium/Iris
- [[monetization-and-retention]] — what the first 5 minutes of the game must do once the page works
- [[websites-by-type]] — the same page as a standalone site
- [[short-form-video]] — the GIF or clip that goes first
- [[ai-generated-content-rights]] — disclosing and owning AI-made art on a page
- [[trademarks-names-and-fan-content]] — naming a mod or game without trademark trouble

## Sources
Checked 2026-12-03.
1. https://modrinth.com/legal/rules - Content Rules (sections 2, 2.1, 5.2-5.8, 6.2)
2. https://modrinth.com/mod/sodium , https://modrinth.com/mod/lithium , https://modrinth.com/mod/farmers-delight-fabric - observed page structures
3. https://modrinth.com/news/article/ai-policy-and-disclosures/ - AI disclosure (seen in search results, not fetched)
4. https://blog.curseforge.com/how-to-create-the-best-project-page/ - summary, description, images
5. https://blog.curseforge.com/tips-for-new-creators-on-curseforge/ - updating, testing
6. https://support.curseforge.com/support/solutions/articles/9000197279 - moderation guidance (via search summary)
7. https://itch.io/docs/creators/quality-guidelines - cover, screenshots, tags, behaviors that hurt visibility
8. https://create.roblox.com/docs/production/promotion/game-icons - icon specs
9. https://create.roblox.com/docs/production/promotion/thumbnails - thumbnail specs, personalization (Roblox's own results)
10. https://create.roblox.com/docs/discovery-faq - ranking signals (via search summary)
11. https://howtomarketagame.com - Zukowski capsule art posts (via search summary; the dedicated capsule post URL returned 404)
