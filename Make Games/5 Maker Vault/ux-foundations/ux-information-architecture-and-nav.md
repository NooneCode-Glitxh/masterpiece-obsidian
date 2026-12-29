---
description: 'How to organize and label a site or app: card sorting (open, closed, sample sizes), tree testing, sitemaps, nav patterns by site type, settings page structure, search vs browse, breadcrumbs. Read before building a nav, a sitemap for a small-business site, or a settings window.'
tags: [ux-foundations, navigation, ia]
updated: 2026-12-03
---
# Information architecture and navigation

IA is deciding what goes where and what it is called. Do it on paper before design. Site-type specifics live in [[websites-by-type]]; app-type specifics in [[software-by-type]]. This note is the method.

## How-to / examples

### Method in 5 steps
1. List every piece of content or feature (cards). For a plumber: services, prices, service area, reviews, photos, hours, phone, booking, FAQ.
2. Group by the customer's task, not the owner's org chart.
3. Label with words customers say ("Drain cleaning", not "Our Solutions").
4. Draw the sitemap: home, then 5 to 7 top items, then children. Keep depth to 2 levels for a small business site.
5. Check it: card sort to make it, tree test to prove it.

### Card sorting (NN/g) [src]
| Type | What | Note |
|---|---|---|
| Open | People make their own groups and names | Most common; use to build the structure |
| Closed | You give the groups; people sort into them | NN/g prefers tree testing for checking nav |
| Hybrid | Some groups given, some free | NN/g generally advises against (bias) |
- Sample size: at least 15 people for a qualitative sort, 30 to 50 for quantitative [src NN/g]. For a small site this is overkill; ask 3 to 5 customers of the business to sort 15 to 20 index cards (free) and look for repeats.
- Tree test: give a text-only outline and a task ("Where do you find the price for a water heater swap?"), count who finds it and how many wrong turns. Free tools exist; not checked which are best.

### Nav patterns by type
| Where | Pattern | Note |
|---|---|---|
| Small business site (3 to 7 pages) | Top bar, 5 to 6 links, one button for the main action ("Call" or "Book") | Phone number visible on phone without opening a menu |
| Phone | Hamburger is fine if the call button stays outside it | Details in [[mobile-web-patterns]] |
| Portfolio / game page | Single page with anchor links | Keep real URLs for pages people share |
| Larger site or store | Top categories plus mega menu or sidebar filters | Not needed for a small site |
| Desktop app with 5 or fewer areas | Left rail or top tabs, current one marked | Icon plus label; icons alone force guessing |
| Game menu | Main menu list, controller and keyboard both work | [[game-menus-and-hud]] |
- Mark the current page (weight, underline, aria-current="page"). Do not rely on color alone.
- Order by importance, then put the call to action at one end (serial position, see [[ux-heuristics-and-laws]]).
- Footer repeats the nav plus address, hours, phone. It is where people look after the nav fails.

### Settings structure
- Group by what the user is trying to do (Audio, Display, Controls, Accounts), not by code module.
- Put the 5 to 10 settings most people change on the first page; push the rest into "Advanced".
- Search box at the top once there are about 30 or more settings.
- Apply changes live and show Reset to default per group where it is cheap; see [[scenarios-and-states]] for save and confirm patterns.
- Never hide a setting only on a different tab of the same name as another ("Display" in two places).

### Search vs browse
- Browse works when the whole set is under about 50 items and the user does not know the exact word. Search works for large or exact-name sets. Both is better for a big catalog.
- Local business sites rarely need search; a clear nav and a phone number beat it.
- Search results: keep the query in the box, show "no results" with a way forward (see [[scenarios-and-states]]).

### Breadcrumbs
- Use them when depth is 3 or more levels (shop, docs). Skip on a 5-page site.
- Show the path, last item not a link, each earlier item a link. Put at the top above the heading.

## Gotchas
- Clever labels ("Our Story", "Solutions") lose to plain ones ("About", "Services"). Match what people would type into Google; see [[local-seo]].
- Two nav items for the same thing, or one label for two things.
- Hiding the main action inside a menu on phone.
- Deep menus built for the owner's categories. Run a 5-minute card sort with a real customer.
- "3 clicks rule" is a myth; clear signposts matter more than click count (same logic as [[attention-and-cognitive-load-limits]]).

## Related
- [[websites-by-type]] — what each site type must show first
- [[software-by-type]] — app layouts by type
- [[mobile-web-patterns]] — phone nav and tap targets
- [[ux-testing-on-a-budget]] — first-click and tree-style checks
- [[ux-writing-and-microcopy]] — naming nav labels

## Sources
- https://www.nngroup.com/articles/card-sorting-definition/ — open, closed, hybrid; sample sizes 15 and 30-50, checked 2026-12-03
- Nav-by-type table and settings advice are judgment from the notes above, not a single source
