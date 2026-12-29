---
description: 'Open-source license cheat sheet for a solo dev (MIT, BSD, Apache, MPL, LGPL, GPL, AGPL, no license), what copyleft means for a mod, app, plugin or bot, how to pick a license for your own work, the Minecraft EULA and Usage Guidelines rules for mods (including not selling Java mods), and how to port someone else''s mod. Read before adding a dependency, publishing a repo, releasing a mod, or porting a mod.'
tags: [creator-law]
updated: 2026-12-03
---
# Software licenses and mod permissions

General information, not legal advice. For real money or a dispute, talk to a lawyer.

## When to check
- Adding any library, mod API, font, sample or asset to a project that will be shipped.
- Choosing a license for your own repo, mod, plugin or bot.
- Porting, forking, "rebuilding", or taking code or assets from another mod (NeoForge to Fabric, Forge to Fabric, old version to new).
- Planning to charge for a mod or put ads or donations on it.
- A repo says nothing about a license.

## How-to / examples

**The license is the copyright holder's permission slip.** No license means all rights reserved: you may read it, but not copy, modify or redistribute it. A public GitHub repo does not change that; GitHub's terms only let people view and fork on the site (choosealicense.com, "No permission").

**License map (choosealicense.com summaries; GNU license list for compatibility)**
| License | You may | You must | Fits |
|---|---|---|---|
| MIT / BSD (permissive) | use commercially, modify, redistribute, keep private | keep the copyright and license notice | libraries, mods, tools; the easiest to depend on |
| Apache 2.0 | same, plus patent grant | keep notices, state changes | Fabric Loader and Fabric API are Apache 2.0 (from memory, check the repo) |
| MPL 2.0 (file-level copyleft) | use commercially | share source of the MPL files you change; your other files can stay closed | libs you modify rarely |
| LGPL | link to it from a closed or differently licensed app | share changes to the LGPL library itself, allow replacing it | libraries like NeoForge (from memory, check) |
| GPL 3.0 (strong copyleft) | use commercially, modify, charge for copies | if you distribute a combined work, release all of it under GPL with source | a repo that wants all derivatives to stay open |
| AGPL 3.0 | same as GPL | also give source to users who only use it over a network | server-side bots, web services |
| CC0 / Unlicense | anything | nothing | assets and code you want to give away |

**What copyleft means in practice**
- The trigger is distribution. The GNU FAQ states the GPL does not make you release a modified version you only use yourself; handing the build to others (a jar on Modrinth, an installer, a plugin DLL) is what triggers it.
- Combined work: the GNU FAQ says whether a plugin and its host are one program depends on how they communicate; linking and sharing data structures in one process points toward one combined work, separate programs talking over simple calls point away. Mods that load into Minecraft's process and call its classes are in the "one process" camp; whether a GPL mod conflicts with Minecraft itself being proprietary is not settled by the sources checked (see Unsettled).
- Compatibility: Apache 2.0 can go into a GPLv3 work but not a GPLv2-only one; MIT and modified BSD fit into GPL works; MPL 2.0 has a built-in route into GPL; LGPLv2.1 fits both GPLv2 and v3, LGPLv3 fits GPLv3 only (GNU license list).
- You can charge for GPL software; you cannot stop recipients from sharing it under the same terms (GNU FAQ).
- AGPL matters for a Discord bot or web tool you host: if you modify an AGPL project and users interact with it over the network, you must offer them the source.

**Picking one for your own work**
- Closed product (paid plugin, game): All Rights Reserved plus an EULA; list third-party licenses in a NOTICE or credits file.
- Free mod you want others to learn from but not repack: LGPL or MPL for code, ARR or CC BY-NC for art, say so in the repo (code and art are often licensed separately).
- Free mod where anyone may do anything, including porting: MIT (and be at peace with a reupload on another site).
- Check licenses of every dependency before choosing; a GPL dependency can force the whole shipped work to GPL.

**Minecraft rules for Java mods**
- The EULA defines a mod as something original that does not contain a substantial part of Mojang's copyrightable code or content. Mojang has "the final say" on what counts.
- Distributing mods is okay; distributing modded versions of the game client or server is not (EULA).
- The EULA says mods you write from scratch are yours "as long as you don't sell them for money / try to make money from them". That rules out paid Java mods. Whether ad revenue from a download page or voluntary donations count as "trying to make money" is not spelled out; treat paid-for-the-mod and paywalled downloads as off limits, and ask Mojang or a lawyer before relying on donations or ad networks.
- Usage Guidelines add: no play-to-earn mods and no mods that check if a player owns an NFT or other off-game item to unlock features. Server monetization is allowed under conditions (same price for everyone, everyone gets the mods enabled on the server, you control the server).
- Do not call the product an official Minecraft thing; see [[trademarks-names-and-fan-content]] for naming and the required disclaimer.
- The Usage Guidelines can change or be withdrawn at any time, so recheck before a launch.

**Porting someone else's mod (NeoForge/Forge to Fabric, version to version)**
- A port is a derivative work of the original code and assets. You need the license to allow it, or the author's permission.
- Order of steps: (1) open the original repo's LICENSE (and assets license, if separate); (2) MIT/Apache/BSD: port freely, keep their copyright notice in your repo and mod page, say "port of X by Y"; (3) LGPL/GPL: your port must carry the same license and publish source; (4) All Rights Reserved or no license: ask first, in writing, and keep the reply; (5) no answer is not a yes.
- Mod pages that may help: Modrinth requires that reuploads have explicit permission from the original author and that you credit sources; a license-abiding fork that has diverged is exempt (Modrinth content rules). Use that as the platform floor, not the legal floor.
- Clean-room alternative: build the same idea (ideas are free) without opening their code and without their textures/models/sounds; it is a different, original mod. See [[neoforge-to-fabric-map]] for the API mapping if you are rewriting rather than copying.
- Keep proof: save a screenshot or message of the permission and the repo license text and commit hash you ported from.

**Other applied cases**
- JUCE plugin: JUCE is dual-licensed (AGPL/commercial, from memory, verify on juce.com before shipping). A closed paid plugin needs a JUCE commercial license; an AGPL plugin must publish its source.
- Discord bot: check each npm dependency license; permissive ones need only the notice. See [[discord-bot-policy-and-safety]] for Discord's own terms.
- A font or sample pack inside an app: it has its own license ([[client-work-ip-and-stock-licenses]]).

## Gotchas
- Decompiled code is still the original author's copyright. Reading Minecraft's decompiled source to learn is one thing; pasting its code into your mod is another (EULA "substantial part").
- Do not strip license headers or notices; permissive licenses require them.
- "Open source" assets are not automatic: many mods license code MIT but keep textures and models ARR. Read both.
- Copyleft is per work, but a mod plus its bundled libraries may be one distributed work; bundle (jar-in-jar) only licenses you can honor.
- A license cannot be silently changed for copies already given out; you can relicense your own future versions if you hold all the copyright (not if contributors kept theirs).
- Contributors: accepting outside pull requests means their contributions stay under their copyright and your repo's license; get a short contributor agreement or DCO before a relicense.
- Unsettled: GPL mods with proprietary Minecraft and mapping files. Sources checked do not resolve it; the Minecraft modding community mostly uses LGPL, MIT, or ARR. Mojang's mapping files have their own terms (not verified here).

## Related
- [[copyright-basics-and-fair-use]] — why no license means no permission
- [[trademarks-names-and-fan-content]] — names, disclaimer, and Mojang naming rules
- [[dmca-and-takedowns]] — what happens if a porter or you get a notice
- [[neoforge-to-fabric-map]] — API equivalents so a port can be rewritten, not copied
- [[godot-addons-worth-it]] — checking addon licenses before shipping

## Sources (checked 2026-12-03)
- choosealicense.com licenses list: https://choosealicense.com/licenses/ and No Permission: https://choosealicense.com/no-permission/
- GNU GPL FAQ: https://www.gnu.org/licenses/gpl-faq.html (first 100k characters read)
- GNU license list (compatibility): https://www.gnu.org/licenses/license-list.html
- Minecraft EULA: https://www.minecraft.net/en-us/eula (page text read in full)
- Minecraft Usage Guidelines: https://www.minecraft.net/en-us/usage-guidelines (page text read in full)
- Modrinth content rules: https://modrinth.com/legal/rules
- From general knowledge, not verified this session: Fabric/NeoForge/JUCE license names.
