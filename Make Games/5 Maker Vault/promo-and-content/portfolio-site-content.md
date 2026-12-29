---
description: 'What to put on a developer portfolio site so it sells: client-site case studies (problem, change, result) with honest labels, project pages for mods, games and music, a single contact path, and proof rules for reviews and numbers (FTC and Google). Read before adding or rewriting any content on a portfolio site.'
tags: [promo-and-content]
updated: 2026-12-03
---
# Portfolio site content

Layout and first-screen rules are in [[websites-by-type]] (Personal portfolio). Performance and phone checks: [[performance-and-a11y]], [[mobile-web-patterns]]. This note is about the content that goes inside. Labels: **(rule)** law or platform policy, **(guide)** a how-to article, **(inference)** mine.

## Recommendations
- Proof only when real: no invented numbers, no made-up reviews, no "results" you did not measure.
- Sample sites built for pitches should stay private; show one publicly only after the owner agrees.
- Default (inference): each page leads with what the visitor gets, then who made it, then how to reach you.

## How-to / examples
**Pages to have** (inference; fits the selected-work pattern in [[websites-by-type]])
1. Home: name, one line of what you do and for whom, the signature piece, and two paths: "See work" and "Hire me".
2. Work index: 3-6 projects, each with an image or GIF, a one-line outcome, the stack, and a link. Not ten equal tiles.
3. One page per project (templates below).
4. Services: the offer, a flat price, what is included.
5. About: a short human paragraph. No personal details beyond what you choose to publish.
6. Contact.

**Client-site case study: problem, change, result** (structure from web-design case-study guides: Webflow, Contra, UX Planet; all say problem, approach, result)
```
[Business type, area]  - [Live client | Concept redesign, not hired]
Problem: [what a customer hit, checked on their old site, in plain words]
Change: [3-4 decisions and why: phone number, menu order, page speed]
Result: [only what is real]
Before / After: two phone screenshots, two desktop screenshots
Tools: [stack in one line]  Live link or preview link
```
- Result options, in order of strength: (a) a number the client shared and let you publish; (b) a number you measured yourself on both versions and can reproduce (PageSpeed/Lighthouse score, page weight, click-to-call visible without scroll: state the date and tool); (c) the client's own quote with permission; (d) nothing, say "launched [month]". Never write "increased calls by X%" unless the client gave it.
- Mark the label honestly: "Concept redesign" for unsold samples, "Live client" for paid jobs. Showing a speculative sample as client work would be misleading (inference).
- Get the owner's yes before showing their name, logo or photos publicly (inference; a private preview sent to the owner does not cover a public portfolio).
- The "why" matters: guides say a portfolio shows judgment, not just visuals. Include one decision that was a trade-off (a compromise, a thing left out).
- Mobile first: a local-business redesign case study should lead with the phone screenshot ([[local-seo]]).

**Mod project page**
```
Name  |  one-line what it adds
Hero GIF (loop, under 10 s)   [Download on Modrinth] [CurseForge] [Source]
What it adds (3-5 bullets)    Supports: MC 1.21.1, Fabric, client/server
Screenshots (3)               Changelog link   Discord link
```
- Link to the real download page; do not host the jar yourself (inference). Reuse the description and GIF from [[mod-and-game-pages]].

**Game project page**
- Playable link or embed first (web/itch/Roblox link), then a GIF, 3 screenshots, one paragraph of what you do in the game, controls, platform, status (prototype/released). For a Roblox game, link the experience and state it is a live game ([[monetization-and-retention]] for what it should do in the first 5 minutes).

**Music page**
- Embedded player or links to Spotify/Apple (the streaming service player embed), cover art at display size, release date, one-paragraph story, credits (produced/mixed by), contact for features. No handles on cover art ([[release-checklist]]); links go in text.

**Contact path**
- One obvious way: a mailto link or a short form with email only. Put it in the nav and at the end of every project page. Say who it is for and when you answer. A tiny contact link is a pitfall already noted in [[websites-by-type]].

**Proof and reviews** (rules)
- FTC Consumer Reviews and Testimonials rule (16 CFR Part 465, effective 21 Oct 2024): it is illegal to create, buy, sell or spread fake or false reviews and testimonials, including AI-generated ones; also to buy or sell fake followers and views, to hide honest negatives, to present a site you control as independent, or to post insider reviews without disclosing the connection. Penalties can reach knowing violators. A testimonial on your site must be from a real customer, quoted accurately, and any connection disclosed.
- Google: asking for reviews is allowed; incentives (discounts, free goods or services) for posting, changing or removing a review are prohibited, and so is review gating (asking only happy customers). Ask neutrally ("share your honest experience"); the link is in the Business Profile under Read reviews > Get more reviews. This is advice for clients, and applies if you build a review prompt into their sites.
- If a client posts a Google review about your work, link to it instead of retyping it (inference).
- Numbers on the site (downloads, players, streams) only if you can show where they come from; say the date.

## Gotchas
- The 3D scene must not hide the project list; offer plain links ([[websites-by-type]]).
- Fake or placeholder projects look worse than three real ones.
- "Results" invented from a sample that the business never bought are a legal and trust risk.
- Do not publish a client's photos, logo or reviews without agreement, even if they were used in a private sample.
- Keep the page fast: images sized for phones, GIFs as short MP4 loops ([[performance-and-a11y]]).

## Related
- [[websites-by-type]] — portfolio layout and first-screen rules
- [[distinctive-design]] — the site must look like its own thing
- [[trust-and-credibility-signals]] — what makes strangers trust the site
- [[brand-and-pitch-story]] — problem-change-result case study framing
- [[portfolio-and-dev-jobs]] — what hiring managers look for

## Sources
Checked 2026-12-03.
1. https://www.federalregister.gov/documents/2024/08/22/2024-18519/trade-regulation-rule-on-the-use-of-consumer-reviews-and-testimonials - FTC final rule (89 FR 68034); summarized via search results of law-firm summaries
2. https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials - FTC press release
3. https://support.google.com/business/answer/3474122 - Google review policy (incentives, via search summary)
4. https://support.google.com/business/answer/7035772 - tips to get more reviews, review link
5. https://webflow.com/blog/write-the-perfect-case-study , https://contra.com/p/EBmM7lmq-case-studies-that-matter-digging-deeper-into-webflow-expert-portfolios , https://uxplanet.org/4-tips-for-structuring-case-studies-in-your-design-portfolio-f7436fd460ec - case-study structure (guides, via search summary)
