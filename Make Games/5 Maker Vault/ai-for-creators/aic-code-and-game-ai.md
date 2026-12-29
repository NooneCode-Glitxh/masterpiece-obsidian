---
description: 'Coding assistants other than Claude Code, the AI helpers inside Unity, Roblox Studio and Godot, and putting an LLM inside a game as an NPC (cost, latency, safety, Steam live-generated rules). Read before adding a second coding tool, using an engine''s built-in AI, or shipping LLM dialogue.'
tags: [ai-for-creators, code, game-ai]
updated: 2026-12-03
---
# Code and in-game AI

Claude Code is covered in [[claude-code-practices]]. This note covers the rest.

## How-to / examples
### Other coding assistants, short
- Cursor, GitHub Copilot, Codex-style agents, Gemini CLI: all do edit-in-editor or agent loops. Which is "best" in late 2026 was not researched; claims online are mostly marketing.
- Why stay on one harness: skills, memory files and MCP servers for Blender, Roblox and FL Studio carry over between sessions ([[cc-community-mcp-servers]]).
- When a second tool earns its place: autocomplete inside an editor while typing, or a free tier for a throwaway script. Keep it away from repos with secrets.
- Unity can connect an existing Cursor or Claude Code subscription through its AI gateway without spending Unity credits [secondary, mid-2026].

### In-engine helpers
| Engine | Tool | Notes |
|---|---|---|
| Unity 6 | Unity AI assistant (agentic) | Pro, Enterprise, Industry include it; Personal gets a trial that converts to $10/mo [secondary]. Monthly AI credits differ by page (1,000 vs 2,000 for Personal): not confirmed. Unity MCP server is free [secondary]. See [[unity-licensing-and-fees]] |
| Roblox Studio | Assistant, Cube mesh generation, material and mesh generators (Studio MCP has generate_mesh, generate_material) | Cube open-sourced 2025; 4D generation announced Feb 2026 [src]. Assistant details not confirmed this round. Rules: AI use must be disclosed in the content questionnaire ([[aic-rules-and-disclosure]]) |
| Godot | No built-in AI; Godot Foundation has no plan to add it [secondary] | Third-party editor plugins exist; not evaluated. Godot's 2026 rule bans most AI-written code in contributions to the engine itself [secondary, July 2026]. It does not restrict your own games |

### LLMs inside a game (NPC dialogue)
- Latency: cloud calls are slow for chat-speed talk. One developer targets under 500 ms total using streaming, small models for minor NPCs and caching [community]. A 3B model at 280 ms on an RTX 4070 server was claimed, unverified [secondary].
- Cost: cloud per-token cost scales with players and cannot be capped for a free or paid-once game. Local small models cost the player GPU/VRAM, not the developer. Discord bot cost notes: [[persona-bot-model-costs-and-ollama]].
- Safety: players will try to break it. Use a system prompt with a fixed persona, a word and topic filter, max reply length, and a canned fallback line if output fails the filter.
- Steam: live-generated content needs a description of guardrails in the Content Survey; live-generated adult sexual content is not allowed [src].
- Roblox: AI chat-style interactions must be disclosed, extended ones need a Restricted rating, and players must be told it is AI ([[ai-generated-content-rights]]).
- Design rule: NPC talk must never gate progress. Keep quests deterministic; let AI only color flavor lines.
- Offline first: a game that runs without a network when the model is missing is more stable than one that depends on a hosted API.
- Shipped commercial examples of live-LLM NPCs: not found this round.

## Gotchas
- Prompt injection also works on NPCs. Never give an NPC prompt access to save data or commands.
- Hosted APIs change or retire models; a shipped game pinned to one will break.
- Data: sending player chat to a third-party API raises privacy duties ([[discord-bot-policy-and-safety]] has the bot-side version).
- Do not claim "AI-free" on a page if any AI-written code or art shipped.

## Related
- [[claude-code-practices]] — main workflow
- [[cc-community-mcp-servers]] — Unity, Godot, Roblox MCP options
- [[unity-licensing-and-fees]] — Unity plans
- [[godot4-patterns]] — where an NPC system would live
- [[persona-bot-model-costs-and-ollama]] — cost of LLM chat
- [[aic-rules-and-disclosure]] — Steam and Roblox AI rules

## Sources
- https://partner.steamgames.com/doc/gettingstarted/contentsurvey — live-generated guardrails, checked 2026-12-03
- https://godotengine.org/article/contribution-policy-2026/ — Godot AI contribution policy, search result, text not read
- https://unity.com/features/ai — Unity AI, search result; figures disagree
- https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model — Cube, snippet only
- https://arxiv.org/html/2511.10277v1 — small-model NPC dialogue on consumer hardware, abstract only
