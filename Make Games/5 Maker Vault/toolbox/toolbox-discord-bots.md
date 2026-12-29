---
description: 'discord.js ecosystem repos for bots: discord.js, api-types, Sapphire, discordx, Necord, music libraries, sharding, queues and rate limiting, logging, SQLite and key-value storage, process managers, Ollama and Anthropic SDKs, with license, stars and archived marks. Read when picking a library or framework for a Discord bot.'
tags: [toolbox, discord, bots, nodejs]
updated: 2026-12-03
---
# Toolbox: Discord bots

Read from the GitHub API on 2026-12-03 [src]. Nothing was installed or run. How to use discord.js itself is in [[discordjs-v14-essentials-and-interactions]].

## Recommendations
- For small persona bots (Ollama or Anthropic API), plain discord.js plus a handful of small libraries beats a framework. A framework earns its place only for many slash commands.
- Fewest dependencies: Node 22+ built-ins cover fetch, test runner and `--env-file`, so dotenv is optional.

## How-to / examples
### Core
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [discordjs/discord.js](https://github.com/discordjs/discord.js) | The library (latest release 14.28.1, 2026-11-03) | Apache-2.0 | 26840 / 2026-12-03 | Pin the minor |
| [discordjs/discord-api-types](https://github.com/discordjs/discord-api-types) | API typings, versioned by API version | MIT | 627 / 2026-11-30 | For TypeScript |
| [discordjs/guide](https://github.com/discordjs/guide) | Old guide repo. **Archived** | MIT | 1584 / 2025-10-05 | Read the live guide site, not this repo |
| [discord/discord-api-docs](https://github.com/discord/discord-api-docs) | Official developer docs source | CC-BY-SA-4.0 | 6541 / 2026-12-02 | First stop for limits and policy changes |
| [discord/discord-interactions-js](https://github.com/discord/discord-interactions-js) | Helpers for HTTP interactions | MIT | 522 / 2025-10-28 | Only for webhook-style bots |
| [AnIdiotsGuide/discordjs-bot-guide](https://github.com/AnIdiotsGuide/discordjs-bot-guide) | Old beginner guide. **Archived** | none | 1242 / 2024-07-25 | Outdated; skip |

### Frameworks
| Repo | What | License | Stars / push |
|---|---|---|---|
| [sapphiredev/framework](https://github.com/sapphiredev/framework) | Command framework on discord.js (v5.5.1, 2026-08-22) | MIT | 757 / 2026-12-03 |
| [discordx-ts/discordx](https://github.com/discordx-ts/discordx) | Decorator-style TypeScript framework (found by search) | Apache-2.0 | 737 / 2026-07-29 |
| [necordjs/necord](https://github.com/necordjs/necord) | NestJS module for bots | MIT | 501 / 2026-12-02 |

### Music, sharding
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [skick1234/DisTube](https://github.com/skick1234/DisTube) | Music bot library | MIT | 480 / 2026-11-09 | YouTube terms risk; see [[discord-bot-policy-and-safety]] |
| [Androz2091/discord-player](https://github.com/Androz2091/discord-player) | Music framework with filters | MIT | 637 / 2026-11-25 | Found by search |
| [meister03/discord-hybrid-sharding](https://github.com/meister03/discord-hybrid-sharding) | Cluster sharding | NOASSERTION | 232 / 2025-09-21 | Only past ~2500 servers; small bots do not need it |

### Rate limits, queues, storage, ops
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [sindresorhus/p-queue](https://github.com/sindresorhus/p-queue) | Promise queue with concurrency and rate limit | MIT | 4309 / 2026-10-16 | Good for one-reply-at-a-time model calls |
| [SGrondin/bottleneck](https://github.com/SGrondin/bottleneck) | Rate limiter | MIT | 2010 / **2024-01-23** | No push in nearly 3 years; prefer p-queue |
| [pinojs/pino](https://github.com/pinojs/pino) | JSON logger | MIT | 18327 / 2026-11-27 | |
| [winstonjs/winston](https://github.com/winstonjs/winston) | Logger | MIT | 24528 / 2026-07-20 | Slower pace than pino |
| [WiseLibs/better-sqlite3](https://github.com/WiseLibs/better-sqlite3) | Sync SQLite for Node | MIT | 7561 / 2026-11-14 | Persona memory, cooldowns; one file, no server |
| [jaredwray/keyv](https://github.com/jaredwray/keyv) | Key-value store, many backends | NOASSERTION | 3218 / 2026-12-03 | License field unclear; check LICENSE file |
| [colinhacks/zod](https://github.com/colinhacks/zod) | Schema validation | MIT | 44600 / 2026-12-02 | Validate model output and config |
| [Unitech/pm2](https://github.com/Unitech/pm2) | Process manager, restarts on crash | NOASSERTION | 43345 / 2026-12-02 | Hosting options in [[discord-bot-hosting-options]] |
| [coollabsio/coolify](https://github.com/coollabsio/coolify) | Self-hosted deploy panel | Apache-2.0 | 67604 / 2026-12-03 | Only if you rent a VPS |
| [motdotla/dotenv](https://github.com/motdotla/dotenv) | .env loader | BSD-2-Clause | 20576 / 2026-11-09 | Never commit the .env |

### Model SDKs
| Repo | What | License | Stars / push |
|---|---|---|---|
| [ollama/ollama-js](https://github.com/ollama/ollama-js) | Ollama client | MIT | 4424 / 2026-11-17 |
| [anthropics/anthropic-sdk-typescript](https://github.com/anthropics/anthropic-sdk-typescript) | Anthropic client | Apache-2.0 | 2206 / 2026-12-01 |

## Gotchas
- Not found as asked: `discordjs/RFCs` returned 404. No discord.js mocking or test library with real traction turned up in a GitHub search (zero hits). Practical test route: keep handlers as plain functions and pass fake message objects.
- Music libraries that stream from YouTube break on site changes and can violate terms. Check policy before shipping.
- Rate limiting for Discord itself is handled inside discord.js's REST layer; add a queue only for your model calls. Details: [[discord-rate-limits-and-reliability]].

## Related
- [[discordjs-v14-essentials-and-interactions]] — how to use the library
- [[discord-rate-limits-and-reliability]] — limits and reconnects
- [[discord-bot-hosting-options]] — where to run it
- [[persona-bot-model-costs-and-ollama]] — model settings
- [[toolbox-local-ai]] — running Ollama on the AMD card

## Sources
- GitHub API repository and releases endpoints — all numbers, checked 2026-12-03
- GitHub repository search for discord-player, discordx, test mocks — gaps filled, checked 2026-12-03
