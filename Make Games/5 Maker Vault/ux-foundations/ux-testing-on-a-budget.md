---
description: 'Cheap usability testing for a solo dev: 5-user tests and why, hallway tests, first-click tests, five-second tests, free session recording, what to ask, cookie-free analytics (Plausible, Umami, Cloudflare Web Analytics), and the reality of A/B tests on tiny sites. Read before declaring a UI done or a site finished.'
tags: [ux-foundations, testing, analytics]
updated: 2026-12-03
---
# UX testing on a budget

Judging by seeing and running the build is the baseline; this adds other people's eyes at $0.

## Recommendations
- Test the real build, not a mockup, and capture a screenshot of what was tested (done means it can be run right now).
- Do not re-test everything after each change; re-check what the change touched.

## How-to / examples

### The 5-user rule (NN/g) [src]
- Five users find about 85 percent of usability problems when a single user finds about 31 percent: problems found = N x (1 - (1 - L)^n) with L = 0.31.
- Better than one big test: several small ones, fix and retest between (example in the article: three studies of 5).
- Different user groups: 3 to 4 per group for two groups; 3 per group for more.
- Quantitative numbers need more people: about 20 for metrics, 15 or more for card sorting (qualitative), per NN/g follow-ups [src].
- Limits: 5 users finds problems, it does not measure how many people hit them.

### Test types you can run alone
| Test | How | Time |
|---|---|---|
| Hallway test | Ask a coworker or family member to do one task on your build; say nothing; watch | 10 min each |
| Task test | "Find the price for X and book an appointment." Think-aloud; you stay silent | 15 min |
| First-click test | Show a screenshot or live page, ask "where would you click to do X?" Note the first click | 2 min |
| Five-second test | Show the page for 5 seconds, hide it, ask "what is this site for? what do you remember?" | 2 min |
| Tree test | Text-only nav outline and a task (see [[ux-information-architecture-and-nav]]) | 5 min |
- First-click claim: users whose first click was right succeeded about 87 percent vs about 46 percent when wrong. This is often credited to Bailey and Wolfson; the NN/g attribution was not confirmed, and another source quotes 70 vs 24 percent, so treat as "first click matters a lot", no exact number [secondary].
- Five-second test: image shown for 5 seconds, then follow-up questions; vendors suggest setting a pass target in advance (Maze example: 80 percent) [secondary].
- Get people: coworkers, the business owner's customers, friends who are not developers. Avoid testing only with people who know what you intended.

### Running a session
1. Write 3 tasks from real goals, not feature names ("Get a quote for a drain clog", not "Use the contact form").
2. Say: "I am testing the site, not you. Think out loud. I will not help."
3. Watch where they hesitate, misread, or click wrong. Write what they did, not what you think.
4. Ask after: "What did you expect?" "What was confusing?" "What would you change first?"
5. Fix the top 3 problems, retest with 3 new people.
- Do not lead ("Was the blue button clear?"); do not explain while they struggle.

### Recording for free
- OBS Studio records screen plus mic (free). Windows has a built-in recorder (Win+G). Remote: share a screen on a free call and record with consent.
- Tell people you are recording and store files privately; keep names out of notes.
- Free heatmap and replay tools exist (Microsoft Clarity is one; terms and privacy not checked this session); a heatmap needs real traffic, so it rarely helps a 50-visits-a-week site.

### Cookie-free analytics (check before recommending one)
| Tool | Facts checked 2026-12-03 |
|---|---|
| Plausible | No cookies, no local storage; daily-rotating hashed ID, raw IP not stored; presented as needing no cookie banner; paid cloud, self-host possible (price not checked) [src vendor] |
| Umami | Open source, self-hostable, works without cookies or cross-site tracking [src vendor]; cloud free-tier details not shown on the page |
| Cloudflare Web Analytics | Free, no cookies or localStorage for usage metrics, does not identify visitors by IP or user agent [src vendor]; pairs with Cloudflare Pages hosting |
- Vendor claims about legality are theirs, not a lawyer's. Say "no cookies, so usually no banner" and point to the policy.
- What to watch on a small site: visits, top pages, where visitors come from, clicks on phone and booking buttons (an event), device split. That is enough.

### A/B tests on tiny sites
- Needs a lot of traffic to detect small gains; with a few hundred visits a month a test never reaches a clear result (reasoning, no source). Do before/after changes and look at the call and form count over 4 to 8 weeks instead, noting season effects.
- Qualitative tests beat A/B at this scale.

## Gotchas
- Testing with yourself: you know where everything is.
- Testing a fake click-through of a design and calling the build tested.
- Treating one person's taste as a finding; look for repeated trouble across users.
- Collecting personal data in recordings without saying so.
- Over-trusting vendor "no consent needed" language.

## Related
- [[ux-heuristics-and-laws]] — review before you test
- [[ux-information-architecture-and-nav]] — card sort and tree test
- [[ux-forms-and-validation]] — repeat errors as a signal
- [[trust-and-credibility-signals]] — what first impressions need
- [[ui-ux-lessons]] — reusable UI lessons

## Sources
- https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ — 85 percent, 31 percent, formula, groups, checked 2026-12-03
- https://plausible.io/data-policy — cookie-free claims, checked 2026-12-03
- https://docs.umami.is/docs/ — open source, self-host, cookie claims, checked 2026-12-03
- https://www.cloudflare.com/web-analytics/ — free, no client-side state, checked 2026-12-03
- Web search results (Maze, HubSpot, UXtweak, User Interviews) for first-click and five-second tests: secondary, checked 2026-12-03
