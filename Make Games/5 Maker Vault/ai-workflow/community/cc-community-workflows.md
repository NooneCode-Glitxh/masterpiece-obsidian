---
description: 'Community tips on context, subagents, CLAUDE.md and cost that keep coming up, with how well each is sourced. Read before changing how sessions are run.'
tags: [ai-workflow, community, workflows]
updated: 2026-12-03
---
# Community workflow tips

## Recommendations
- Keep what matches your setup (subagent delegation, a lean CLAUDE.md, handoff notes). Treat numbers as anecdotes.

## How-to / examples
Reddit access: my fetch of a Reddit roundup (morphllm) was rate limited and I could not open r/ClaudeAI or r/ClaudeCode threads. Items below come from a search summary of guides and roundups, so they are secondhand. Hook and context items are backed by named repos.

- Context is the main limit. Short focused sessions beat marathons; start a new conversation per topic (ykdojo Tip 5).
- Compact by hand around the middle of the window instead of waiting for auto-compact (one guide says about 50 percent; anecdote).
- Handoff file: have Claude write HANDOFF.md (tried, worked, failed), then open a fresh session from it (ykdojo Tip 8).
- Subagents keep the main context clean: heavy search or analysis returns a summary only. One author claims 93 percent context saved; unverified.
- Keep CLAUDE.md lean. A common rule of thumb is under 200 lines. HumanLayer essay on instruction budgets and progressive disclosure: https://www.humanlayer.dev/blog/writing-a-good-claude-md
- Hooks for hard rules, CLAUDE.md for advice.
- Commit after each finished task so you can rewind.
- Split big analyses across parallel subagents and pick the model per agent (ykdojo Tip 36).
- Anthropic's own write-ups on orchestrator-worker patterns:
  - https://www.anthropic.com/research/building-effective-agents
  - https://www.anthropic.com/engineering/multi-agent-research-system
  - https://code.claude.com/docs/en/best-practices
- Cost control: check `/usage` for limits (Tip 1); route simple work to cheaper models (see [[claude-code-practices]]).

## Gotchas
- Blog roundups repeat each other; one source saying it is not proof.
- Percent thresholds (50, 85) are personal choices, not rules.
- Advice to cut the system prompt or run everything in the main session can fight an orchestrator-style setup.

## Related
- [[claude-code-practices]] — memory, skills, limits
- [[cc-community-hooks-and-statuslines]] — the context hook
- [[cc-community-lists]] — tip repos

## Sources
- https://cdn.jsdelivr.net/gh/ykdojo/claude-code-tips@main/README.md (checked 2026-12-03)
- https://www.morphllm.com/claude-code-reddit (HTTP 429, not read; search snippet only, 2026-12-03)
- https://www.humanlayer.dev/blog/writing-a-good-claude-md (listed by awesome-claude-code, page not opened)
- https://www.anthropic.com/research/building-effective-agents (listed, not opened)
