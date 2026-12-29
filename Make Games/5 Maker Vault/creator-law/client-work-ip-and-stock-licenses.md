---
description: 'Who owns what when a freelancer builds for a client: default ownership for a freelancer, why assignment on payment beats work-for-hire, what the Copyright Office says about work made for hire, handing over code, fonts (OFL), photos, stock and client-supplied logos. Read before writing or changing a contract, delivering a site, or putting any third-party asset into client work.'
tags: [creator-law]
updated: 2026-12-03
---
# Client work IP and stock licenses

General information, not legal advice. A client who insists on unusual IP terms, or any dispute over ownership, goes to a lawyer.

## When to check
- Writing or editing the client agreement; a client asks "do I own the code/design?".
- Delivering a project, or a client asks for source files, the design files, or exclusivity.
- Adding a font, photo, icon set, template, plugin or library to client work.
- Using a client's logo, menu, photos or reviews; or reusing sample work for another client.
- Anything built with an employer's time, equipment or training (check your employment terms first).

## How-to / examples

**Default: the creator owns it until it is assigned**
- Copyright starts with the person who creates the work ([[copyright-basics-and-fair-use]]). A client who pays a freelancer does not automatically own the copyright unless the law or a contract says so.
- Work made for hire (Copyright Office Circular 30) has two routes: an employee's work within the scope of employment, or a commissioned work that falls into one of nine listed categories (contribution to a collective work, part of a motion picture or other audiovisual work, translation, supplementary work, compilation, instructional text, test, answer material, atlas) AND has an express written agreement signed by both saying it is work made for hire. If it fails any requirement it is not work made for hire.
- A freelancer is generally not an employee (the Supreme Court uses agency-law factors: who controls how, tools, pay method, own business). A website or app does not obviously fit the nine categories; some parts (like a game cutscene) may fit "audiovisual work". That is an analysis, not a settled answer; get a lawyer if a client insists on the label.
- Why assignment is often preferable: under work made for hire the client becomes the legal author and the creator gets no termination rights. An assignment moves ownership of the rights the creator holds on payment while the creator stays the author. A client agreement should say that explicitly. Assignments must be in writing and signed (17 USC 204; from general knowledge, check).
- Until full payment: the client has no ownership and no right to use the work (say so in the agreement). Deliver after payment clears.

**What the assignment should and should not cover**
| Item | Treatment |
|---|---|
| Final site pages, design, custom code you wrote | Assigned to client on full payment |
| Your reusable pieces (build scripts, component library, snippets) | You keep them; give the client a license to use them inside the delivered site |
| Third-party fonts, libraries, templates, stock | Stay under their own licenses; list them in the handoff doc |
| AI-generated art | Assign what rights you hold; no warranty of authorship ([[ai-generated-content-rights]]) |
| Process files, sketches, rejected drafts | You keep unless agreed |
| Right to show it in your portfolio | Keep this right in the contract (a short line); clients rarely object |
- Non-exclusive licenses are fine for reusable parts; exclusivity costs more.
- If a client wants "all rights, including future uses, forever, for the flat price", that is a bigger give-away than a one-time site; raise the price or narrow the scope.

**Fonts**
- SIL Open Font License (Google Fonts and many others): free to use commercially, embed in websites, apps, games and documents; bundle in sold software; cannot sell the font by itself; modified fonts must not reuse the Reserved Font Name; keep the copyright and license text if you bundle the files (OFL FAQ).
- Commercial fonts (Adobe Fonts, Monotype, foundry): licenses are usually per user, per site or by pageviews, and often are not transferable. For a client site: buy the license in the client's name, or use an OFL font.
- Check the license before putting any font in a client's site, game or logo. Logos set in a commercial font need a license that covers logo use.

**Photos and stock**
- Unsplash/Pexels/Pixabay style licenses allow commercial use but have their own terms (check each; not verified this session). Stock marketplaces license per image and often bar using the picture as a logo or in merch.
- A stock license is granted to the buyer; passing it to a client may need the client to buy their own seat. Put "stock images are licensed to the client under the stock provider's terms; Client buys the license" in the quote, or buy it in the client's name.
- Never use screenshots or photos from Google Images or social media; "found online" has no license.
- People in photos: a model release matters for commercial use of a recognizable person; stock sites usually handle it, random photos do not.
- Icons: check the license (some require attribution). See [[icon-systems]].

**Client-supplied material**
- The contract should have the client confirm they own or have permission for every logo, photo, review and menu text they provide, and that they take responsibility for claims about it.
- Ask for the original logo file instead of tracing or recreating it; recreating a logo is still copying.
- Customer reviews and photos from Google, Yelp or Facebook belong to the reviewers/platforms; get the client to confirm they have the right to repost, or link out instead of copying.
- Sample sites for pitches: use the business's own logo only as an unlisted mock-up and take it down if they say no ([[trademarks-names-and-fan-content]]).

**If the client later disputes ownership or stops paying**
- Keep: signed agreement, invoices, delivery date, a copy of the assigned files, and the third-party license list.
- A client who has not paid does not own the work (per the agreement); do not hand over source before payment and do not delete their domain-owned content in retaliation. Use the written process, then a lawyer or small claims. Small-claims limits and process vary by state and were not researched here.

## Gotchas
- "Work for hire" in a client's template is not harmless for a freelancer: the 17 USC 203 termination right does not apply to work made for hire (Circular 30), so once signed the creator cannot take the rights back.
- Do not promise "100 percent original" or "I drew every image" unless you can back it (AI art, templates, fonts).
- A white-label approach (the client calls it theirs) is fine if the contract assigns it and the credit line is optional.
- Copyleft code in a client site (GPL theme or plugin) can pass obligations to the client ([[software-licenses-and-mod-permissions]]).
- Handing over the hosting, domain and keys: use the client's accounts so that ownership and control match.
- Do not reuse one client's custom design or text for another client. Reusing your own generic code is fine.

## Related
- [[copyright-basics-and-fair-use]] — default ownership and registration
- [[ai-generated-content-rights]] — AI art in client work

## Sources (checked 2026-12-03)
- Copyright Office, Circular 30 Works Made for Hire: https://www.copyright.gov/circs/circ30.pdf (read in full via text extraction)
- OFL FAQ (SIL): https://openfontlicense.org/ofl-faq/
- General knowledge, not re-fetched: 17 USC 203 and 204, stock license typical terms, Unsplash/Pexels terms.
