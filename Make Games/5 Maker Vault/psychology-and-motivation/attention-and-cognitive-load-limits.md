---
description: 'Human limits that shape every screen, tutorial and email: working memory (Miller 7 vs Cowan 4), Hick''s law, choice overload (contested), chunking, progressive disclosure. Read when designing a menu, onboarding, settings page, pricing table or cold email, or when something "feels like too much".'
tags: [psychology-and-motivation]
updated: 2026-12-03
---
# Attention and cognitive load

People hold little in mind and decide slowly with many options. Design so the next step is obvious and the screen holds few things.

## How-to / examples

### Working memory
- Miller (1956) "7 plus or minus 2" is the famous number but described chunks, and later work shows it overstates capacity. Cowan (2001) argued for about 4 chunks (plus or minus 1) when rehearsal and grouping are controlled. Use 4 as the planning number for things held at once.
- Chunk: phone numbers, grouped stats, 3-4 items per menu group, 3 steps per tutorial pane.
- Do not make people remember across screens: keep earlier choices visible (summary beside the form, recipe still on screen).
- Game HUD: show 3-4 things that matter right now; hide the rest until needed (see [[game-menus-and-hud]]).

### Hick's law
- Decision time grows roughly with log2(n + 1) options (Hick 1952, Hyman 1953), for equally likely, unfamiliar choices. Cutting 8 buttons to 4 saves about one "doubling" of choices, not half the time.
- Does not apply to familiar, learned layouts (menu bars, keyboard shortcuts), or to well-ordered/searchable lists. Nav with 7 clear categories beats 3 vague ones.
- Rule: one primary action per screen, styled as primary; secondary actions visibly quieter.

### Choice overload (contested)
- Iyengar and Lepper (2000) jam study: 24 jams drew more stops but only about 3 percent bought vs about 30 percent with 6 (famous numbers, from memory).
- Scheibehenne, Greifeneder and Todd (2010) meta-analysis of 63 conditions (N 5,036): mean effect virtually zero with large variability. Chernev, Böckenholt and Goodman (2015) argued overload shows up under conditions: large, complex sets; unclear preferences; hard tasks; no dominant option. Net: not universal, so do not cite "more choice kills sales" as a law.
- Practical: reduce choice when the user is unsure what they want (new visitor, first run); allow more when they know (power users, filters).
- Good-better-best tiers (3) with one recommended is the safe pricing layout (see [[behavioral-pricing-and-anchoring]]).

### Cognitive load theory (Sweller)
- Intrinsic load = task difficulty; extraneous load = your design's fault. Remove extraneous: clutter, decorative text, mixed fonts, duplicate controls.
- Worked examples help novices more than open exploration. Tutorials show one completed example, then let them try.
- Progressive disclosure: basic first, "Advanced" folded. Defaults must be good.

### Applied
- **Onboarding**: one new concept per moment; teach by doing in context (see [[game-onboarding-and-accessibility]]).
- **Forms**: ask only what you need, one column, labels visible, group in chunks.
- **Cold email**: one idea, one ask, around 100 words; front-load the thing they care about because they read the first line in a preview.
- **Websites**: one headline, one call button per section (see [[websites-by-type]]).
- **Settings app / mod config**: sections of 5-7 settings, search, presets for beginners.
- **Casino game**: show the bet, the odds and the result; hide tuning detail behind a panel.

## Gotchas
- 7 plus or minus 2 and Hick's law get misapplied to "never more than 3 clicks" or "no more than 7 menu items". Neither is a rule; clear grouping matters more.
- Cognitive load is higher on phones in glare, for kids and under stress (shift workers reading an email on the go).
- Removing choice can reduce autonomy (see [[player-motivation-sdt-and-play-styles]]); keep an escape hatch.
- Attention drops with interruptions: popups, auto-play and chat pings cost more than their length suggests.

## Related
- [[game-menus-and-hud]] — HUD information limits
- [[game-onboarding-and-accessibility]] — tutorials without text walls
- [[scenarios-and-states]] — first run and empty states
- [[responsiveness-and-latency]] — time-side limits (0.1 / 1 / 10 s)
- [[persuasion-principles-ethical-use]] — one clear ask in outreach

## Sources
- Choice overload meta-analysis: https://econpapers.repec.org/RePEc:oup:jconrs:v:37:y:2010:i:3:p:409-425 and reply https://abcwest.cogs.indiana.edu/pmwiki/pdf/scheibehenne.reply.2011.pdf (search results 2026-12-03)
- Chernev et al. 2015, Journal of Consumer Psychology: moderators from memory, not re-fetched
- Cowan 2001, Behavioral and Brain Sciences 24:87; Miller 1956; Hick 1952; Hyman 1953; Sweller 1988: from memory
