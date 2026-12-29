---
description: 'What an app or site needs before real users sign up so it does not get sued or pulled: privacy policy, terms, EULA, under-13 rule, easy cancel, licensed photos/fonts, a name nobody owns, plus the launch basics (2FA, analytics, email, admin panel, security pass). General information, not legal advice. Read before launching any app, site with sign-ups, or paid subscription.'
tags: [creator-law, apps, launch, privacy, checklist]
updated: 2026-12-03
---
# App launch legal checklist

## Recommendations
- Check every app with sign-ups or payments against this list before launch. It is based on two short videos ("How you could get sued when vibe coding an app", "Don't forget these when vibe coding an app").

## How-to / examples
### Ways an app gets you sued (from the video, with fixes)
- **Collects emails with no privacy policy.** App stores require a privacy policy link, and California's privacy-policy law (CalOPPA) covers any site or app collecting personal info from California users. Write one that matches what the app really collects.
- **No terms of service.** Not legally required, but they are what lets you ban abusers, limit liability and set refund rules.
- **Trademarked or copyrighted photos.** Use your own, the client's, or properly licensed stock: [[client-work-ip-and-stock-licenses]].
- **A font not free for business use.** Prefer OFL fonts: [[color-and-type]].
- **A name someone already trademarked.** Search before naming: [[trademarks-names-and-fan-content]].
- **Lets kids under 13 sign up.** US COPPA requires verifiable parental consent before collecting their data. Simplest route: an age check and no accounts under 13.
- **A subscription that is hard to cancel.** US federal rules on online subscriptions and several state auto-renewal laws (California's among them) expect cancelling online to be about as easy as signing up. Put a clear cancel button in the app or account page. (Exact federal rule status not checked 2026-12-03.)

### Launch list (from the second video)
| Item | What it is |
|---|---|
| EULA | License terms for the installed app; Apple supplies a standard one if you don't |
| TOS | Terms of service (above) |
| Privacy policy | Above |
| 2FA | Two-step login option for accounts |
| PostHog | Product analytics (what users click, where they drop off); disclose it in the privacy policy |
| Resend | Email-sending service for sign-up, reset and receipt emails |
| Admin | An admin page to look up users, refund, ban and fix data without touching the database by hand |
| Security | A pass against [[threat-modeling-lite-for-solo-devs]] (attacks and cost abuse) and [[secrets-in-code-and-leak-response]] |

## Gotchas
- A policy copied from another app that does not match what yours collects is worse than a short honest one.
- Analytics and email tools are third parties that receive user data; list them in the privacy policy.

## Related
- [[trademarks-names-and-fan-content]] — name search
- [[client-work-ip-and-stock-licenses]] — photos, fonts, client assets
- [[threat-modeling-lite-for-solo-devs]] — the security item
- [[scenarios-and-states]] — the test lists for real-life use

## Sources
- TikToks by ryannaghib, "How you could get sued when vibe coding an app" and "Don't forget these when vibe coding an app", auto-captions read 2026-12-03.
- Legal points are general knowledge, not checked against the statutes on 2026-12-03; verify before relying on them.
