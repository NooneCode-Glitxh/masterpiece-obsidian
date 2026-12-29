---
type: idea
words: 430
sources: 13
source: "https://en.wikipedia.org/w/index.php?oldid=1375165951"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-09-16
made: build.py
aliases:
  - "Meta Horizon Store"
---

# Meta Horizon Store

The **Meta Horizon Store**, known from 2013 to 2015 as **Oculus Share**, 2015 to 2022 as **Oculus Store** and from 2022 to 2024 as the **Meta Quest Store**, is the main video game and app store digital distribution service and storefront developed by Meta Platforms for the Meta Quest and its successors, as well as for Meta Horizon OS-based devices.

## History

The beta version of the Oculus Share website was first announced on August 19, 2013, to allow users to self-publish, discover, download, and play games and experiences. In 2015, following Oculus VR's acquisition by Facebook, Oculus Share was shut down and revamped as the Oculus Store for the consumer-facing Oculus Rift, including pre-approvals, sales taxes and comfort ratings. In addition, the company announced an investment of $10 million into indie game developers to distribute their games in the store.

In 2021, Facebook introduced "App Lab", a new section within the storefront allowing developers to upload and distribute apps without going through the formal review process. App Lab is designed primarily to support [[Early access|early access]] models, and can support public and invite-based distribution.

As a result of Facebook's corporate rebranding as Meta Platforms, CTO Andrew Bosworth announced that the Oculus brand would be phased out in 2022; all Facebook hardware products will be marketed under the Meta name, and Oculus Store would be renamed Quest Store. Likewise, immersive social platforms associated with Oculus will be brought under the Horizon brand (such as [[Horizon Worlds]]).

On April 22, 2024, the company announced that the Meta Quest Store was renamed as the Meta Horizon Store. In the same announcement, software platform would be rebranded as Meta Horizon OS and opened to third-party headset manufacturers (starting with Microsoft, Asus and Lenovo), the Meta Quest mobile companion app renamed as the Horizon mobile app, and a new spatial app framework was announced to assist mobile developers in porting their software to, or programming original apps for, Horizon OS. In addition, the company announced that App Lab would be phased out in two phases, first placing App Lab access inside of a tab in the Horizon Store instead of a separate URL, and later phasing out all references to App Lab and merging App Lab content into the Horizon Store while no longer rejecting submissions to the Store on the basis of taste or quality.

### Controversies

In 2022, the Federal Trade Commission and the attorneys general of New York, Tennessee, and North Carolina began investigations into Meta's VR-related business practices, including third-party app distribution on the Oculus Store, over allegations of anti-competitive behaviors.

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- Announcing Oculus Share (Beta)!, www.meta.com: <https://www.meta.com/blog/quest/announcing-oculus-share-beta/>
- Oculus App Store Will Require Pre-Approvals, Comfort Ratings, Tax, TechCrunch: <https://techcrunch.com/2015/06/12/oculus-app-store/>
- Oculus App Lab offers a new way to try early access VR apps without sideloading, The Verge: <https://www.theverge.com/2021/2/2/22262794/oculus-update-app-lab-vr-early-access-sideloading>
- Facebooks Oculus Quest will soon be called the Meta Quest, The Verge: <https://www.theverge.com/2021/10/28/22751220/facebook-portal-oculus-quest-meta-horizon-renaming>
- Company formerly known as Facebook unceremoniously kills off Oculus brand, TechCrunch: <https://techcrunch.com/2021/10/28/facebook-errr-meta-unceremoniously-kills-off-oculus-brand/>
- Meta Quest 2 Is Already Replacing Oculus Quest 2 Branding: <https://uploadvr.com/meta-quest-2-branding-beings>
- Metas Oculus Quest rebrand is off to a disastrous start, Creative Bloq: <https://www.creativebloq.com/news/oculus-rebrand-meta>
- Oculus Quest 2 just officially renamed Meta Quest — and its not going well, Toms Guide: <https://www.tomsguide.com/news/oculus-quest-2-just-officially-renamed-meta-quest-and-its-not-going-well>
- Your Request Couldnt be Processed, Meta for Developers: <https://developers.facebook.com/m/spatial-app-framework/>
- Meta Is Getting Rid Of App Lab And Opening Up The Store, UploadVR: <https://www.uploadvr.com/meta-getting-rid-of-quest-app-lab/>
- Quests App Lab Is No More As Meta Horizon Store Launches, UploadVR: <https://www.uploadvr.com/quest-app-lab-merged-into-meta-horizon-store/>
- The FTC is reportedly investigating Meta’s VR division for antitrust violations, The Verge: <https://www.theverge.com/2022/1/14/22884198/ftc-state-ag-investigating-meta-facebook-vr-oculus-antitrust>

---
Text from Wikipedia, "Meta Horizon Store", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1375165951), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
