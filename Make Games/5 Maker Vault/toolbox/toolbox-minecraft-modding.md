---
description: 'GitHub repos for Fabric 1.21.1 Minecraft modding: Fabric API, loom, example mod, Mixin and MixinExtras, Sodium/Lithium/Iris sources, Blockbench, misode data generators, EMI/JEI/REI, Patchouli, Cardinal Components, with license and freshness. Read when starting a mod feature or hunting for a library.'
tags: [toolbox, minecraft, fabric]
updated: 2026-12-03
---
# Toolbox: Minecraft modding

Stars and last push from the GitHub API on 2026-12-03. Nothing was run. Check that a library has a 1.21.1 Fabric build before depending on it; the repo being active does not mean that branch is.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [FabricMC/fabric-api](https://github.com/FabricMC/fabric-api) | The API most mods build on; source is the best docs | Apache-2.0 | 3229 / 2026-12-03 | Looking up how an event or registry works |
| [FabricMC/fabric-example-mod](https://github.com/FabricMC/fabric-example-mod) | Official starter project | CC0-1.0 | 2415 / 2026-11-28 | New mod skeleton |
| [FabricMC/fabric-loom](https://github.com/FabricMC/fabric-loom) | The Gradle plugin | MIT | 375 / 2026-12-02 | Build errors, mapping setup |
| [FabricMC/yarn](https://github.com/FabricMC/yarn) | Mapping names | CC0-1.0 | 1228 / 2026-05-27 | Finding the Yarn name of a vanilla method |
| [FabricMC/fabric-language-kotlin](https://github.com/FabricMC/fabric-language-kotlin) | Kotlin support | Apache-2.0 | 365 / 2026-12-02 | Only if you write Kotlin |
| [LlamaLad7/MixinExtras](https://github.com/LlamaLad7/MixinExtras) | Safer, more composable Mixin injectors (WrapOperation etc.) | MIT | 455 / 2026-08-28 | Two mods hook the same spot, or a plain Redirect keeps conflicting |
| [SpongePowered/Mixin](https://github.com/SpongePowered/Mixin) | The Mixin library; read its wiki | MIT | 1742 / last push 2024-08-05 | Understanding injection points |
| [CaffeineMC/sodium](https://github.com/CaffeineMC/sodium) | Renderer mod; read to learn what breaks render hooks | custom (not checked) | 5875 / 2026-12-03 | Render compat work |
| [CaffeineMC/lithium](https://github.com/CaffeineMC/lithium) | Game logic optimizations; examples of safe vanilla patching | LGPL-3.0 | 2199 / 2026-12-03 | Studying performance-minded mixins |
| [IrisShaders/Iris](https://github.com/IrisShaders/Iris) | Shader loader | LGPL-3.0 | 3909 / 2026-12-01 | Shader compat |
| [JannisX11/blockbench](https://github.com/JannisX11/blockbench) | Free model and texture editor, exports Java block/item models | GPL-3.0 | 6286 / 2026-12-01 | Models, animations, UVs |
| [misode/misode.github.io](https://github.com/misode/misode.github.io) | Generators for loot tables, worldgen, recipes, predicates | MIT | 939 / 2026-11-16 | Writing data JSON without typos |
| [misode/mcmeta](https://github.com/misode/mcmeta) | Per-version dump of vanilla data, assets and registries | no license stated | 655 / 2026-12-03 | Finding the exact vanilla JSON for a version |
| [Mojang/DataFixerUpper](https://github.com/Mojang/DataFixerUpper) | Codecs and data fixers | MIT | 1324 / 2026-10-09 | Understanding Codec |
| [emilyploszaj/emi](https://github.com/emilyploszaj/emi) | Recipe viewer with a clean API | MIT | 415 / 2026-11-22 | Adding recipe display for a mod |
| [mezz/JustEnoughItems](https://github.com/mezz/JustEnoughItems) | JEI | MIT | 1061 / 2026-11-29 | Same, for packs that use JEI |
| [VazkiiMods/Patchouli](https://github.com/VazkiiMods/Patchouli) | In-game guide book from JSON | custom (not checked) | 396 / 2026-11-17 | A mod guide book |
| [Ladysnake/Cardinal-Components-API](https://github.com/Ladysnake/Cardinal-Components-API) | Attach data to entities, worlds, chunks | MIT | 214 / 2026-11-17 | Persistent custom data (alongside vanilla data components) |
| [TerraformersMC/ModMenu](https://github.com/TerraformersMC/ModMenu) | Mod list and config screens | MIT | 687 / 2026-12-01 | Config entry point |
| [architectury/architectury-api](https://github.com/architectury/architectury-api) | Multiloader abstraction | LGPL-3.0 | 452 / 2026-11-24 | Only for Fabric plus NeoForge builds |
| [MCDReforged/MCDReforged](https://github.com/MCDReforged/MCDReforged) | Python server wrapper with plugins | LGPL-3.0 | 1103 / 2026-11-21 | Server-side tooling without Java |
| [PaperMC/Paper](https://github.com/PaperMC/Paper) | Server for plugins | custom (not checked) | 12848 / 2026-12-03 | Testing in a plugin server |

## Gotchas
- LGPL and GPL mods: depending on them is fine; copying their code into your jar pulls their license in.
- Do not copy decompiled Mojang code into your repo.
- Pinned versions: a mod that supports 1.21.4 may have no 1.21.1 branch.
- Jars from random sites carry malware; get libraries from Modrinth or the project's own releases, and compare the file hash if published.

## Related
- [[fabric-1-21-1-essentials]] — the setup these tools plug into
- [[mixins-guide]] — injector choice
- [[render-compat-sodium-iris]] — Sodium and Iris notes
- [[data-components-and-items]] — items on 1.21
- [[networking-payloads]] — packets
- [[neoforge-to-fabric-map]] — porting
- [[software-licenses-and-mod-permissions]] — license limits

## Sources
- https://github.com/FabricMC/fabric-api
- https://github.com/misode/misode.github.io
- https://github.com/LlamaLad7/MixinExtras
- GitHub API per repo, read 2026-12-03
