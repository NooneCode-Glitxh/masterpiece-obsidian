---
description: 'Current Unity Personal/Pro limits, prices, runtime-fee status, Unity Version Control and Asset Store licensing, date-checked 2026-12-03. Read before committing a Unity project to a revenue plan or buying seats.'
tags: [unity, licensing]
updated: 2026-12-03
---
# Unity licensing and fees

Checked 2026-12-03 against unity.com. Unity pages differ by region and cache, so re-check before paying. Tags: **[doc]** read on an official page this pass, **[conflict]** sources disagreed, **[unverified]** not confirmed.

## Recommendations
- Use **Unity Personal** until revenue plus funding passes the cap; there is no reason to buy Pro for a solo project under it. [doc]
- Re-check the cap and the "last 12 months" wording the month a game starts earning (Steam payouts count as revenue).
- Never plan a business model around Unity pricing staying fixed; Unity changed it in 2023, 2024 and 2026.

## How-to / examples
| Item | Status (2026-12-03) |
|---|---|
| Unity Personal | Free for individuals and orgs with up to $200,000 USD revenue **and** funding in the last 12 months. Threshold took effect with Unity 6 (Oct 17, 2024). [doc] |
| Personal seats | Unlimited (was 3). [doc, search summary of the pricing page] |
| Splash screen | Optional with Unity 6 on Personal. [doc] |
| Unity Pro | Required above $200,000 revenue and funding. $2,310 per seat per year prepaid, or $210 per seat per month. Pro and Enterprise rose 5% from Jan 12, 2026 (at renewal), so these are the post-increase numbers. [doc] |
| Unity Enterprise | Required above $25 million revenue and funding. [doc] |
| Runtime Fee | **Canceled** Sept 12, 2024, never implemented, does not apply to Unity 6 or any version. Editor terms were updated to remove the language. [doc] |
| Unity Version Control (UVCS) | Newer terms from March 1, 2026: 25 GB free storage per org per month, 100 GB free egress, storage above that $0.14/GB/month, unlimited DevOps seats. Older terms: 3 free users, 5 GB. [conflict: one Unity page still says max 3 users on the free tier] |
| Asset Store packages | Licensed per seat, one-off or subscription per package; check each listing. [unverified, general knowledge] |

**Services cost** (Relay, Lobby, Photon) sits in [[unity-multiplayer-options]]. Steam's own fee is in [[unity-build-and-ship]].

## Gotchas
- "Revenue and funding" is combined: a grant or loan counts toward the cap even if the game earns nothing.
- Pricing pages show different numbers by region/language and some cached copies show pre-2026 numbers. Use the English unity.com page and note the date.
- The runtime fee is gone but old blog posts and videos about it still rank in search. Treat anything before Sept 2024 on this topic as obsolete.
- A Unity version going out of support does not stop it working, it stops patches. Unity 6.0 LTS support ends October 2026; 6.3 LTS runs to December 2027. [doc]
- Third-party prices (DOTween Pro, Odin) move often; see [[unity-asset-store-and-tools]] and check at checkout.

## Related
- [[unity-6-project-setup]] — which version and render pipeline to start on
- [[unity-multiplayer-options]] — service costs that scale with players
- [[unity-build-and-ship]] — Steam fee and shipping
- [[godot-to-unity-map]] — Godot has no fee at all (MIT); the cost side of the port decision

## Sources
- https://unity.com/products/pricing-updates (fetched 2026-12-03: $200K cap, Pro price, 5% rise, runtime fee canceled Sept 12 2024, splash optional)
- https://unity.com/en/products/pricing-updates and search summaries for seats, Enterprise $25M, UVCS March 2026 terms
- https://support.unity.com/hc/en-us/articles/34748492914964-Understanding-Unity-DevOps-charges (via search summary: 25 GB free, $0.14/GB; not fetched)
- https://unity.com/releases/unity-6/support (6.0 to Oct 2026, 6.3 to Dec 2027)
