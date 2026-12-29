---
description: 'How DMCA takedowns work in the US (safe harbor, notice, counter-notice, 10-14 business day restore, misrepresentation), how to send one when someone steals your mod, beat or art, how to answer one when you are hit, platform behavior (YouTube strikes vs Content ID, Modrinth, Roblox), the Copyright Claims Board small-claims option, and when to call a lawyer. Read the moment a takedown arrives or you find a reupload.'
tags: [creator-law]
updated: 2026-12-03
---
# DMCA and takedowns

General information, not legal advice. For real money or a dispute, talk to a lawyer.

## When to check
- A platform sends "your content was removed" or "a copyright claim was filed".
- You find your mod, plugin, beat, art or site copied or re-uploaded on another site.
- You are about to send a "take this down" message, or someone threatens you with one.
- You host anything users can upload to (a Discord bot that stores files, a client site with uploads).

## How-to / examples

**How the system works (Copyright Office, DMCA and Section 512 pages)**
- Section 512 gives online service providers (YouTube, Modrinth, GitHub, hosts) protection from money liability for users' infringement if they remove infringing content quickly after a proper notice and follow the rules. The provider must name an agent for notices and register it with the Copyright Office.
- That is why platforms act first and ask later: removal is the safe move for them.
- A takedown notice is not a lawsuit.

**If someone stole your work: send a notice**
1. Capture proof: screenshots with URLs and dates, file hashes of the stolen copy, your original files with timestamps (repo history, FL project files, layered PSD), license text.
2. Check you are not wrong: does your own license allow the use (MIT port with notice, CC BY with credit)? A takedown on a legal use is a false claim (see below).
3. Find the platform's copyright form or designated agent (look for "DMCA" or "copyright" in the footer; GitHub, YouTube, Modrinth and Roblox each have a form).
4. The notice must contain: signature; identification of your work; identification and location of the infringing material; your contact info; a good-faith statement; a statement, under penalty of perjury, that the information is accurate and you are the owner or authorized (Copyright Office 512 page).
5. Keep copies and the case number. Expect the uploader to be told.
6. Optional first step: a polite message to the uploader asking for credit or removal, when it is clearly a fan not a thief; but do not wait on it if a sale or launch is at risk.

**If you are hit with a takedown or claim**
1. Read exactly what was claimed and by whom; is it a Content ID claim (automatic) or a removal request (legal)? On YouTube a Content ID claim usually does not create a strike; a removal request does.
2. Decide honestly: do I have a license, did I create it, is it a legitimate fair use ([[copyright-basics-and-fair-use]])?
3. Not sure: take the item down or replace the audio. Cheap and safe. On YouTube, a scheduled removal can be fixed within 7 days by deleting the content to avoid the strike; after the strike is applied, deleting the video does not remove the strike.
4. Sure: file a counter-notice. It must have your signature, the removed material and where it was, a statement under penalty of perjury that removal was a mistake or misidentification, your name, address and phone number, and consent to federal court jurisdiction and service of process (Copyright Office 512 page). The provider forwards it to the claimant.
5. If the claimant does not tell the provider it has filed a court action, the provider may restore the content after 10 to 14 business days. If they do file, the content stays down.
6. Note: the counter-notice gives them your address. A real fight can mean a federal lawsuit; weigh it ([[copyright-basics-and-fair-use]] on statutory damages).
7. Do not retaliate with a counter-takedown against them without a real claim.

**False claims**
- Knowingly making a material misrepresentation in a notice or counter-notice can make the person liable for damages, costs and attorney's fees (Copyright Office 512 page; statute is 17 USC 512(f)). Take-downs "to hurt a competitor" or on MIT-licensed uses are the usual mistakes.

**Copyright Claims Board (CCB), the small-claims option**
- A three-member tribunal inside the Copyright Office for claims up to $30,000 total; statutory damages are capped at $15,000 per work. No lawyer required. Needs a registration or filed application before or with the claim; refusal means dismissal without prejudice. Respondents can opt out, and then the claimant must go to federal court (CCB FAQ). Filing fee exists; amount not listed on the FAQ page I read.
- The CCB also hears misrepresentation claims arising from takedown and counter-notice abuse.
- Registration timing matters: register early ([[copyright-basics-and-fair-use]]).

**Platform specifics**
- YouTube: three copyright strikes in 90 days makes the account subject to termination; a strike expires after 90 days only if you complete Copyright School and has fewer than three; options: wait and school, a retraction by the claimant, or a valid counter notification. A bad-faith Content ID dispute can invite a removal request (YouTube Help, strikes page).
- Modrinth: reuploading needs the original author's explicit permission; infringing content is not allowed, and the site has its own Copyright Policy/DMCA page (rules page; policy page not opened). Report a re-upload there first.
- Roblox: has its own DMCA guidelines for creators (page not opened this session); music not owned or licensed gets flagged and replaced.
- GitHub, Cloudflare, domain hosts: each has a copyright form; for a pirate site, the host's abuse contact is often faster than the site owner.
- For an unmaintained re-upload of an MIT/Apache mod with notice: probably legal; do not send a notice.

**If your own site gets user uploads**
- Safe harbor depends on registering a designated DMCA agent and having a repeat-infringer policy; the Copyright Office describes the agent registration requirement. A Discord bot hosted by Discord is covered by Discord's own process; a site you run yourself is your responsibility ([[discord-bot-policy-and-safety]]).

**When to get real help**
- Anyone sends a demand letter or a lawsuit; a claim over a launch or a sale of money; a client is hit; the claimant wants a payment.

## Gotchas
- Missing the dates: platforms give short deadlines. A counter-notice before the effective strike is often not possible on YouTube; wait until the strike is applied (YouTube Help).
- Deleting the evidence after a notice can look worse; keep copies of what you removed.
- A Content ID claim is not a DMCA notice, and a DMCA notice is not proof of infringement.
- A claim from an automated bot may be wrong; but it still has to be resolved on the platform's terms.
- Do not post "DMCA free" or "no copyright intended"; these have no effect.
- Takedowns do not stop mirrors; asking Google to delist pages or sending notices to hosts takes follow-up.
- Outside the US (a lot of mod piracy sites), US notices often work but not always.

## Related
- [[copyright-basics-and-fair-use]] — fair use and registration timing
- [[software-licenses-and-mod-permissions]] — whether the copy is allowed by the license
- [[music-samples-and-beat-rights]] — Content ID and sample claims
- [[mod-and-game-pages]] — how reuploads show up on listings
- [[discord-bot-policy-and-safety]] — Discord's own rules for bots and content

## Sources (checked 2026-12-03)
- Copyright Office, DMCA: https://www.copyright.gov/dmca/ and Section 512 notice and counter-notice: https://www.copyright.gov/512/
- Copyright Claims Board FAQ: https://ccb.gov/faq/ ; Office page: https://www.copyright.gov/about/small-claims/
- YouTube Help: https://support.google.com/youtube/answer/2814000 (strikes), https://support.google.com/youtube/answer/7002106 (claims), https://support.google.com/youtube/answer/2797370 (Content ID)
- Modrinth content rules: https://modrinth.com/legal/rules
- General knowledge, not re-fetched: the exact statute number 512(f), repeat-infringer policy requirement.
