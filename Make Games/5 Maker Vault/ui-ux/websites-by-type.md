---
description: 'Lookup of how a website should feel per type: local service business, restaurant, e-commerce, portfolio, musician, SaaS landing, game/mod page, community page, blog, dashboard, event. Goal, first-screen must-haves, tone, layout, motion budget, pitfalls, references. Read when starting or judging any site.'
tags: [ui-ux]
updated: 2026-12-03
---
# Websites by Type

Phone behaviour: [[mobile-web-patterns]]. Timing and feel budgets: [[responsiveness-and-latency]], [[motion-and-timing]]. Vocabulary for turning plain words into changes: [[feel-vocabulary]]. Style options: [[style-catalog]].

Already covered elsewhere, do not repeat: [[local-seo]], [[performance-and-a11y]], [[distinctive-design]].

## Recommendations
- Decide the site type first, then read its row. Every site still gets its own identity ([[distinctive-design]]); the type sets structure and priorities, not the look.
- The first screen answers three things without scrolling on a 390 x 844 phone: what is this, is it for me, what do I do next. Put the one primary action there.
- Motion budget by type (hard caps, tune down not up): local business and restaurant 0-1 ambient effect; e-commerce micro-feedback only; SaaS 1 hero moment; portfolio and game pages may spend the most; blog and dashboard near zero. Always honour `prefers-reduced-motion`.
- Real content beats stock. Business's own photos/logo/reviews first; one strong custom visual beats a gallery of filler.
- Performance is part of the feel: first screen interactive fast on a mid phone ([[mobile-web-patterns]] numbers).

## How-to / examples

### Quick lookup
| Type | Visitor wants | First screen must show | Tone | Motion | Biggest pitfall |
|---|---|---|---|---|---|
| Local service business | Can you fix/serve me, how fast, how much | Business name + service + area, phone tap, hours/"open now", proof | Trustworthy, direct, local | Minimal | Pretty site with no visible phone/quote button |
| Restaurant / cafe / bar | Menu, hours, where, vibe | Hours + address + menu link + reserve/order | Appetite, mood, place | Low, slow | Menu as PDF or image |
| Retail / e-commerce | Find the product, trust, buy | Product/category, price, search, cart | Clear, confident, tactile | Micro-feedback | Slow or modal-heavy checkout |
| Personal portfolio | Is this person good, what have they made | Name, one-line role, best work visible | Confident, signature | Highest budget | Experience hides the work |
| Musician / artist | Hear it now, buy/stream, shows | Play button or latest release + one link out | Mood of the music | Medium, audio-reactive ok | Autoplay with sound; many links, no hierarchy |
| Landing / product / SaaS | Does this solve my problem, what does it cost | Headline of outcome, proof of product, CTA | Crisp, credible | One hero moment | Vague headline, no product visible |
| Game / mod page | See it moving, download/wishlist | Trailer/GIF, platform, download or wishlist button | Match the game's own art | High but cheap | Wall of text; hidden download |
| Community / Discord page | Is it active, what is it for, join | Purpose line, member count/activity, Join button | Warm, inside-joke ok | Low-medium | Join link buried or expired |
| Blog / editorial | Read comfortably, find more | Title, byline/date, readable text | Quiet, typographic | Near zero | Cluttered chrome around the text |
| Web app / dashboard | Do the task fast | The data or the work surface | Utility, dense, calm | Feedback only | Marketing styling on a tool |
| Event | When, where, tickets | Name, date, place, ticket CTA | Anticipation | Medium, one set-piece | Date/location below the fold |

### Local service business (plumber, salon, auto shop)
- Goal: contact or book. Primary action = tap-to-call, second = quote/book form or directions.
- First screen: business name, what + where ("Emergency plumbing, Springfield"), phone as a tap button, hours or "open now", one proof line (years, rating, license).
- Feel: warm competence; real photos of the shop/team/work; plain words, no jargon.
- Layout: hero with action -> services as scannable cards with price-from where known -> reviews -> how it works in 3 steps -> area served -> contact + map. Sticky call bar on phone ([[mobile-web-patterns]]).
- Motion: none to subtle (hover lift, fade-in on scroll once). No sliders/carousels for services.
- Pitfalls: stock photos of unrelated people; no price signal; map/address/phone only in the footer; booking form with 8 fields; missing Google-business-matching name/address/phone ([[local-seo]]).
- References: Handy (handy.com): service list leads to a short booking flow with price shown early. (Judgment pick, not re-fetched.)

### Restaurant / cafe / bar
- Goal: decide to go, then get there or order. Visitors are on a phone, often outside, often deciding in under a minute.
- First screen: name, cuisine/vibe line, today's hours + open/closed, address tap-to-map, buttons: Menu, Reserve/Order.
- Feel: appetite and place; food photography with warm light; type that matches the room (neon for a bar, serif for fine dining, hand-lettering for a cafe).
- Layout: hero image -> menu as live HTML text (sectioned, prices, dietary tags) -> hours/location -> gallery -> story short -> contact.
- Motion: slow, warm: gentle image fade, steam/neon flicker as the one ambient touch.
- Pitfalls: menu as PDF/photo (unreadable, not searchable, not translatable); autoplay music; hours buried; reservation widget in a tiny iframe; heavy video hero killing LCP.
- References: Sweetgreen (order-first, menu is the product); Blue Bottle Coffee (restrained layout lets photography lead). Not re-fetched; check the live sites before quoting.

### Retail / e-commerce
- Goal: find, trust, check out with minimum taps.
- First screen: category or hero product with price, search, cart count, shipping/returns promise.
- Feel: tactile and clear; large product images, consistent crop ratio; price and CTA never ambiguous.
- Layout: category grid 2-up on phone -> product page: gallery swipe, price, size/variant pickers (44+ px), sticky Add to cart bottom bar, reviews, shipping info -> cart drawer -> one-page checkout with autofill ([[mobile-web-patterns]] forms).
- Motion: image zoom, add-to-cart confirmation, cart drawer slide 200-300 ms; nothing that delays the buy button.
- Pitfalls: forced account creation; popup on first load; variants as tiny swatches; hidden shipping cost until last step; infinite scroll with no footer/back position.
- References: Apple Store product pages (scroll-driven storytelling but clear price/CTA, strong for premium items); Aesop (editorial product pages, restrained). Judgment picks.

### Personal portfolio (developer/creative; for example with a Three.js scene as the hero)
- Goal: prove skill and taste in seconds, then make contact easy. Visitors are recruiters, clients, peers.
- First screen: name + one-line what you do + the signature piece. If a 3D scene is the hero, the name and one-line role must still read over/beside it, and a way to reach projects must be visible without learning the 3D controls.
- Feel: confident, personal, specific. The site is itself a work sample: craft in details (type, spacing, easing) matters more than feature count.
- Layout patterns: hero experience -> selected work (3-6 projects, each: image/GIF, one-line outcome, stack, link) -> short about -> contact. Offer a plain-HTML path to the same content (nav links) so the 3D scene is an enhancement.
- Motion: highest budget of any type, but spend on one idea. Three.js specifics: static poster as LCP, init the canvas after first paint, cap devicePixelRatio ~1.5-2 on phones, pause rendering off-screen/hidden tab, cheap fallback for low-power/reduced-motion, and don't capture scroll on mobile (users need to leave the scene). See [[performance-and-a11y]], [[mobile-web-patterns]].
- Pitfalls: loading screen over 3 s; the scene hides the project list; controls undiscoverable on touch; text unreadable over moving background; tiny contact link; ten projects of equal weight.
- References: bruno-simon.com (a whole portfolio as a drivable 3D scene; the cost is you must discover how to move); Josh Comeau's site (joshwcomeau.com: playful details, content still primary). Not re-fetched this session; use as direction, view them live before citing specifics.

### Musician / artist page
- Goal: listen now, then follow/buy/book. Fans arrive from a link on social, on a phone.
- First screen: artist name, newest release art, a play control (or one clear Listen button), links to streaming/shop. Show next show date if touring.
- Feel: take it from the music: dark and grainy for underground rap, bright for pop. Cover art drives the palette (sample 2-3 colours from it).
- Layout: release hero -> embedded player or links list -> shows -> shop/merch -> mailing list (email only, 1 field) -> socials. Links page (link-in-bio style) can be the whole site.
- Motion: audio-reactive or slow parallax on cover art is fine; keep the play button reachable at all times.
- Pitfalls: autoplay with sound (browsers block it and listeners hate it); 15 equal links; heavy embeds loading all at once (lazy-load or facade the embed); lyric/PDF-style images.
- A single usually doesn't need its own site (that is more for albums). For a release page, a countdown and a pre-save work well. Pre-save goes straight to the streaming service, with no "pick a service" step. Skip a section about how the song was made or where it was recorded. Shows are fine. Footer: release date, pre-save, back to top.
- References: Bandcamp artist pages (listen immediately, buy direct, minimal chrome around the music). Judgment pick.

### Landing page / product / SaaS
- Goal: understand the value in 5 seconds, then sign up or start free.
- First screen: outcome headline (what you get, not what the tool is), one sentence support, primary CTA, and the actual product visible (screenshot, short loop). Nav: logo, 3-4 links, sign-in, CTA.
- Feel: crisp and credible; fast. Dark is common in dev tools; whatever you pick, product UI shown in real colours.
- Layout: hero -> logos/proof -> 3 feature blocks each with product visual -> pricing (3 tiers max, highlight one) -> FAQ -> final CTA. Repeat the same CTA label.
- Motion: one hero moment (product reveal, gradient shift), scroll fades; no scroll-jacking that fights the thumb.
- A live demo you can type into, which shows what the app does with it, lands well, and so does a plain footer. Motion stays calm for a utility app; a flying-away animation does not fit here.
- Pitfalls: abstract stock hero art; "all-in-one platform" headlines; pricing hidden; carousel of testimonials; sign-up form with 6 fields; identical to every other gradient-blob SaaS ([[distinctive-design]]).
- References: Linear (linear.app: dense, fast, product UI as the visual, dark restrained palette); Stripe (stripe.com: code and product shown as part of the pitch); Vercel (vercel.com: high contrast, speed as the message). Judgment picks, verify live.

### Game or mod landing page
- Goal: see it, want it, get it (download/wishlist/join).
- First screen: key art or looping gameplay clip/GIF (muted, short), one-line pitch, platform + version, big Download/Wishlist/Play button, and link to Discord.
- Feel: match the game's own look: Buckshot-Roulette-style dread, cartoon Roblox brightness, etc. UI of the page borrows the game's fonts and palette.
- Layout: hero clip -> 3-4 feature bullets each with a GIF -> screenshot strip -> requirements/install steps -> changelog/versions -> credits + community link. For Minecraft mods: loader and MC version selector, file size, dependencies (Fabric API) near the button.
- Motion: high but cheap: autoplay muted loops sized small, parallax on key art, hover tilt on screenshots (disable on touch).
- Pitfalls: trailer only on YouTube with no download; text wall with no screenshots; ambiguous version support; download link behind redirects or ad walls; 20 MB GIF hero.
- References: Modrinth project pages (gallery, versions list, loaders and MC versions, download from the first screen: matches what mod users scan for); itch.io game pages (media first, buy/download button prominent, custom CSS per game). Judgment picks.

### Community / Discord server page
- Copy-address at the top and again at the bottom works well, as do short sections on what makes the server different (no whitelist, small player cap, land claims) and a short rules list. Use real Minecraft graphics.
- Goal: decide in seconds if it is alive and for them, then join.
- First screen: server name/logo, one-line purpose, live or recent member count/online count, Join button (invite link that does not expire), 2-3 real channel previews or message screenshots.
- Feel: warm, in-voice with the community; inside jokes allowed; rules visible but not first.
- Layout: hero -> what happens here (events, channels) -> rules/code of conduct -> roles/how to get involved -> join CTA repeated. Discord widget optional; it is heavy, lazy-load.
- Motion: low-medium; animated emoji/stickers fine.
- Pitfalls: expired or permanent-but-banned invite; no explanation of what the server is; member count that is wrong; a wall of rules before the join button.
- References: look at the Discord server-discovery listings for real examples of the one-line + tags pattern. Not verified here.

### Blog / editorial
- Goal: read without friction, find the next piece.
- First screen: title, byline/date/read time, first paragraph in comfortable type.
- Feel: quiet; typography is the design. Body 17-20 px, line length ~60-75 characters, line height 1.5-1.7, strong heading hierarchy, generous margins.
- Layout: single column article; table of contents for long posts; related posts at the end; index as plain list (date + title + one line), not a grid of cards unless images matter.
- Motion: none beyond focus/hover states; reading-progress bar optional.
- Pitfalls: sticky headers and cookie bars eating a phone screen; auto-playing video; infinite scroll with no footer; low-contrast grey text; images without alt/dimensions causing shifts.
- References: Josh Comeau's blog (interactive widgets embedded inside readable text); Paul Graham's essays (extreme text-only baseline: loads instantly, nothing competes with the words). Judgment picks.

### Web app / dashboard
- Goal: finish the task or read the numbers fast. Structure and density: see [[software-by-type]]; states and edge cases: [[scenarios-and-states]].
- First screen: the work surface or the key numbers, not a welcome splash; empty state with the one next action.
- Feel: calm, dense, predictable; consistent components; colour used for status only.
- Layout: persistent nav (sidebar on desktop, bottom bar or menu on phone); filters above data; tables become cards or horizontally-scrollable regions on a phone.
- Motion: feedback only (press, save confirmation, skeleton while loading); 100-200 ms; response to input immediate ([[responsiveness-and-latency]]).
- Pitfalls: marketing-page styling (big hero, gradients) on a tool; loading spinners over whole page instead of skeletons; unlabelled icon-only nav; charts with no empty/error state.
- References: Linear app (keyboard-first, instant); Plausible dashboard (one page, key numbers, no config wall). Judgment picks.

### Event page
- Goal: confirm date/place and get a ticket or RSVP.
- First screen: event name, date + time (with timezone if online), place (tap to map), ticket/RSVP button, one hero image/clip.
- Feel: anticipation; strong poster-like art; countdown optional.
- Layout: hero -> lineup/schedule (scannable list by time) -> venue + travel -> tickets/FAQ -> sponsors/contact. Add-to-calendar link.
- Motion: one set-piece (animated title, countdown); schedule uses sticky time headers.
- Pitfalls: date or location below the fold; PDF schedule; ticket link opening a different-looking checkout with no context; sold-out state that still shows an active Buy button; no timezone.
- References: Config (Figma) and Vercel Ship event sites: single-page, bold identity per year, schedule + register CTA above fold. Judgment picks, not verified.
- A big easy-to-read date, clear times, add to calendar, a "what you'll see" list and a "what to bring" list work well. Skip a directions section and a Drive button in the hero (people have maps) unless the place is hard to find. RSVP stays short: a party-size dropdown with a few ranges, no extra checkboxes.
- Use the game's own graphics (real blocks and Minecraft-style lettering for a Minecraft server). Parking help is practical for a venue; a podium of last week's top 3 (or top 3 overall) and a short sign-up with tag and main also work.

## Gotchas
- A reference named here is a direction, not a template; view it live and borrow the reason (e.g. "product visible in hero"), not the look.
- Types mix: a mod with a community needs the game/mod row plus a Join CTA; a restaurant with online ordering borrows the retail checkout rules.
- Portfolio and game pages tempt heavy 3D/video. Check the phone first screen before adding anything ([[mobile-web-patterns]]).
- The first screen test is on a phone with the browser bars showing (~ 390 x 700 visible), not a 1440 px desktop.

## Related
- [[reference-libraries]] — site references by type
- [[game-ui-by-genre]] — same lookup for games
- [[color-and-type]] — palette and type for each site tone
- [[lt-page-and-screen-layouts]] — section padding, widths and header heights per breakpoint

## Sources
- Structural claims (first-screen goals, motion budgets, layouts) are design judgment synthesized as design judgment, not quoted standards.
- Numbers on phones/perf/targets: see [[mobile-web-patterns]] sources (W3C WCAG 2.2, web.dev, NN/g, MDN).
- Reference sites (Linear, Stripe, Vercel, Bandcamp, Modrinth, itch.io, Bruno Simon, Josh Comeau, Paul Graham, Sweetgreen, Blue Bottle, Aesop, Apple Store, Handy, Plausible, Config): named from general knowledge; NOT re-fetched this session, so verify live before relying on specifics.
