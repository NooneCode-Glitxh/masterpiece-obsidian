---
description: 'Where to look for exact references by need (app UI, websites, game UI, motion, fonts, colors, icons), with what each is best for, free vs paid where verified, and a search tip. Read when you need real examples before designing.'
tags: [ui-ux]
updated: 2026-12-03
---
# Reference libraries

Use these to collect 3-5 concrete references before building, then name them with the reason ("Raycast: hotkey summon, keyboard-only"), not "make it like X". Never copy assets or layouts 1:1; steal structure and behavior. Pricing below was read from each site's page on 2026-12-03 unless marked "not checked".

## Recommendations
- Game UI work: start at Interface In Game or Game UI Database, filter by the screen you are building (main menu, inventory, shop, HUD), pick 3 games from the same genre plus 1 from a different genre for contrast. See [[game-ui-by-genre]], [[game-menus-and-hud]].
- Desktop/app UI: Mobbin (flows from real apps) and Page Flows (recorded flows) are for patterns; for density and feel on desktop, study the apps themselves (Raycast, Linear, Figma, VS Code). See [[software-by-type]].
- Websites: collect from 2 galleries with different taste (an awards one and a curated-minimal one), then check the real site with DevTools for type, spacing and motion. See [[websites-by-type]].
- Pick type and color last, in a live preview (Realtime Colors) with the real content, not on a swatch page.
- Save references as a short list in the project's notes: URL, what to take, what not to take.

## App UI (mobile and web apps)
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| Mobbin (mobbin.com) | screens and flows from shipped apps and sites, onboarding, paywalls, settings, empty states | Free tier: limited apps/sites, no flows/animations, no Search/Deep Search, 3 collections. Pro $10/mo billed yearly ($120/yr) or $15/mo quarterly adds flows, animations, Search, Deep Search, unlimited collections (pricing page, read) | search by the screen or state ("empty state", "paywall"), not by app; save into collections per project |
| Page Flows (pageflows.com) | recorded step-by-step user flows with annotations; iOS, Android, Web, Email | Paid: 3-day trial $2.95, then $13/mo billed quarterly ($39) or $8.25/mo yearly ($99) (read) | browse by flow category (onboarding, purchase, account) then filter by UX pattern; filter screens by color swatch |
| designmotionhq UX Pattern Library (designmotionhq.com/patterns) | 76 short breakdowns of UX patterns with the why in plain text: fundamentals (hierarchy, feedback, states, motion), system (color, type, spacing, shape) and components (inputs, overlays, navigation, data, surfaces, interactions), e.g. disabled buttons, autosave, destructive actions, animation timing, empty states, "de-AI landing hero" | Library free to read. The same site sells UX Engine, a Claude Code plugin ($79 one-time, 30-day refund; read 2026-12-03): not bought, buying is a gate-list step | open the pattern by component before building it; use each breakdown as a checklist, not a look to copy |
| Dribbble, Behance | polished concepts, visual direction | not checked | treat as mood, not usability proof: concept shots skip states and edge cases |
Flows beat single screens: look at what happens after the first screen (error, loading, empty).

## Websites
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| Godly (now redirects to recent.design) | current high-end design: web, interface, branding, motion, posters, launch videos | no pricing shown on the page (read); browsing appears open | use the category chips (Web, Interface, Motion); Godly's old URL redirects, so bookmark recent.design |
| Awwwards (awwwards.com/websites) | award-level sites; Site of the Day, Honorable Mention, Developer Award | browsing: page does not say; it sells a course pass at EUR 11.50/mo (read) | filter by Category, Technology (WebGL, React...), Color swatch, Font, Country; use Technology filter to find ones built with your stack. Awards favor flashy sites: check performance before copying (performance first) |
| siteinspire (siteinspire.com) | clean, typographic, minimal, portfolio, e-commerce sites; also a Fonts section | page does not state pricing; weekly newsletter (read) | Categories (Minimal, Typographic, Portfolio, E-Commerce) plus Styles/Types/Subjects/Platforms tabs; "best of this week/month/year" rankings |
| One Page Love (onepagelove.com) | single-page and landing sites, plus section examples (testimonials, pricing, FAQ) | browsing sites, sections, typefaces appears free; templates mostly paid ($25-49 examples) (read) | search by genre (Portfolio, Startup, Landing, Music, Game) or by section type when you only need one block |
| Land-book, Lapa Ninja | landing-page galleries | not checked (both returned 403 to the fetch tool) | try filtering by industry/style in the browser |
Local-business sites: search the business type plus "website" in Awwwards/siteinspire categories is thin; use One Page Love genres (Service, Restaurant-like categories) and real competitors' sites instead.

## Game UI
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| Interface In Game (interfaceingame.com) | screenshots and videos of game UI; interviews with game UI designers | page does not state pricing (read) | Screenshots by screen type: Menu (~6,356 images), In game (~5,375), Overlay, Inventory, Settings, Map, Store (counts as shown on the page when read). Games by genre (Action, FPS, RPG, Strategy) and theme (Horror, Sci-Fi, Pixel art) |
| Game UI Database (gameuidatabase.com) | large searchable screenshot library tagged by screen and element | not checked (403 to the fetch tool) | filter by screen type and tag in the browser; compare 3+ games of the same genre |
| Games themselves | feel (sound, timing, input latency) which screenshots cannot show | n/a | record a short video of the exact interaction you like and note ms timings by frame-stepping |
For a Buckshot Roulette style game: reference the game directly and note which pieces carry the look (limited palette, low-res 3D, diegetic UI on the table) rather than screenshotting menus. See [[style-catalog]] (PSX/low-poly).

## Motion
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| LottieFiles (lottiefiles.com) | ready-made vector animations (loading, success, error, confetti, 404), Lottie/dotLottie formats | library mixes free and premium; a Premium filter exists; 800,000+ animations claimed on page (read) | search bar (Ctrl/Cmd+K), filter Free; popular tags: loading, success, confetti, error, 404. Check each file's license. Lottie JSON in a WPF/game context needs a player: usually simpler to hand-animate |
| Rive Community (rive.app/community) | interactive state-machine animations, Marketplace has Featured/Latest tabs | page did not state license or pricing (read); check each file's terms | good for buttons/characters that react to input; runtime exists for web and games (not checked per engine) |
| Forever Components catalog | 844 animated UI pieces with live demos | local skill `ui-effects-catalog` | grep the catalog by keyword first |
Timing numbers to match them against: [[motion-and-timing]].

## Fonts
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| Typewolf (typewolf.com) | what fonts trending sites use; Site of the Day, font lists (sans, serif, mono, free fonts), pairing lists | most content free; a typography checklist course is listed at $399 (read) | use the "free fonts" list and the classification lists; look up a font by name to see sites using it |
| Fonts In Use (fontsinuse.com) | real-world usage of a typeface in posters, books, packaging, web, games | page does not state pricing | browse by typeface, format, or industry topic; Advanced Search combines terms; sort by popularity |
| Google Fonts | free fonts, variable fonts | free (well known; page did not load here) | use filters for category, variable axes, language; preview your actual UI text, not the default sample |
| Fontshare | free fonts | tagline says free; commercial-use terms not read | read the license text before shipping |
Pair at most two families: one display or UI face, one body or mono. See [[feel-vocabulary]] for what a typeface communicates.

## Colors
| Site | Best for | Free vs paid | Search tip |
|---|---|---|---|
| Realtime Colors (realtimecolors.com) | previewing palette + fonts on a realistic page, contrast check, exports CSS/Tailwind/SCSS, OKLCH values | page states it is 100% free (read) | set text + background first, then primary, secondary, accent; share link keeps the setup; export shadcn/Tailwind presets |
| Coolors (coolors.co) | quick palette generation and exploring | Free: palettes up to 5 colors, 10K+ palettes to explore; Pro: up to 10 colors, 10M+ palettes, palette contrast checks and advanced exports (read) | lock colors you like and regenerate the rest; check contrast separately |
| Huemint (huemint.com) | ML-generated palettes shown on brand, website, graphic mockups | page does not state pricing | pick the mockup type that matches your product |
Rule: pick palette on a real mockup and check text contrast (WCAG: 4.5:1 normal text, 3:1 large text of 18 pt / 14 pt bold; 3:1 for UI components) before approving.

## Icons
- game-icons.net: 4,180 free icons (count as shown when read), CC BY 3.0 (attribution required), SVG/PNG, customizable color; browse by 137 tags (e.g. weapon). Good for RPG/casino/game HUD. Add credits in the game.
- Iconify / Icones (icones.js.org): a front end to many icon sets with one search (page content did not load; set count and license filter not verified).
- Lucide, Phosphor, Tabler, Material Symbols for app UI: pick one family and keep stroke weight consistent (not re-read here).
- Rule of thumb: one icon set per product, one stroke weight, a 16/20/24 px grid. Mixing sets is a top "cheap" tell ([[feel-vocabulary]]).

## Best-in-class products to study, by job (TikTok lesson, 2026-12-03)
Study the one product known for that job, then take the idea, not the look (each app keeps its own identity; name the reason, e.g. "Duolingo: one question per screen, progress bar on top").
| Job | Study |
|---|---|
| Landing page layout | Stripe |
| Onboarding | Duolingo |
| App UI | Linear |
| Dashboards | Notion |
| Search and filters | Airbnb |
| Micro-interactions | Framer |
| Typography | Pentagram |
| Minimalism | Muji |
| Art direction | Aesop (heard as "ASAP" in the captions; Aesop is the likely brand, not confirmed) |
| Animation | Apple |

## Gotchas
- Galleries show winners, not the worst-case: empty, error, long-text and slow states are missing. Check [[scenarios-and-states]].
- Awards sites reward heavy WebGL and scroll effects; copy the structure, not the weight.
- Free tiers change; re-check before telling someone a tool is free.
- Screenshots hide motion and sound. For feel, run or record the real thing.
- Do not copy another product's brand elements: each product should have its own identity.

## Related
- [[design-art-resources]] — palette, font and art tool list
- [[distinctive-design]] — where references feed the anti-template process
- [[color-and-type]] — rules for judging the palettes and fonts found

## Sources
- Mobbin pricing: https://mobbin.com/pricing
- Page Flows: https://pageflows.com/
- Interface In Game: https://interfaceingame.com/
- Godly / recent.design: https://godly.website/ (redirect) and http://recent.design/?ref=godly
- Awwwards: https://www.awwwards.com/websites/
- siteinspire: https://www.siteinspire.com/
- One Page Love: https://onepagelove.com/
- Typewolf: https://www.typewolf.com/
- Fonts In Use: https://fontsinuse.com/
- Coolors pricing: https://coolors.co/pricing
- Realtime Colors: https://www.realtimecolors.com/
- Huemint: https://huemint.com/
- LottieFiles: https://lottiefiles.com/
- Rive Community: https://rive.app/community
- game-icons.net: https://game-icons.net/
- WCAG contrast minimum: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Failed to load or 403: gameuidatabase.com, land-book.com, lapa.ninja, Google Fonts Knowledge, Icones, Fontshare detail.
- TikTok by ryannaghib, "Copy these when designing your app", auto-captions read 2026-12-03.
- https://designmotionhq.com/patterns and https://designmotionhq.com/ (read 2026-12-03)
