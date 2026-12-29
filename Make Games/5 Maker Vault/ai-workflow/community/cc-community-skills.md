---
description: 'Skill, plugin and subagent repos from the community worth reading, grouped by what they do. Read before writing a new skill or agent.'
tags: [ai-workflow, community, skills]
updated: 2026-12-03
---
# Community skills and agent packs

## Recommendations
- If you already have your own skills and agents, use these as reading material for structure and ideas, and copy only the parts that fit.

## How-to / examples
Format and reference
- anthropics/skills — https://github.com/anthropics/skills — official SKILL.md format (only `name` and `description` required), template folder, spec, document skills. Add as a marketplace with `/plugin marketplace add anthropics/skills`. Apache 2.0 for many skills; check each folder. Use when: writing or auditing a skill.
- Agent Skills spec — http://agentskills.io — the open standard behind the format. Use when: checking a field rule.

Workflow and orchestration packs (names from awesome-claude-code, contents not opened by me)
- Superpowers — https://github.com/obra/superpowers — planning, review, testing, debugging practices as skills. Use when: comparing with your own planning and debugging practices.
- Compound Engineering Plugin — https://github.com/EveryInc/compound-engineering-plugin — turns past mistakes into lessons. Use when: tuning how past mistakes feed back into later work.
- Claude Code Workflows — https://github.com/OneRedOak/claude-code-workflows — PR review, OWASP security review and design-review as commands and subagents. Use when: building a review agent.
- Claude Code Infrastructure Showcase — https://github.com/diet103/claude-code-infrastructure-showcase — hooks that pick the right skill for the context. Use when: a skill is missed twice and its description cannot be fixed.
- Claude Squad — https://github.com/smtg-ai/claude-squad — runs several agents in separate workspaces in the terminal. Use when: running parallel sessions by hand.

Subagent collections
- VoltAgent awesome-claude-code-subagents — https://github.com/VoltAgent/awesome-claude-code-subagents — 161+ agents; each sets `model` (opus/sonnet/haiku or `inherit`) and a least-privilege tool list (reviewers read-only). Project agents override global ones of the same name. Use when: checking tool lists for a new agent.

Design and domain
- UI Craft — https://github.com/educlopez/ui-craft — design-engineering skill with scored critiques and accessibility review. Use when: improving a design-review pass.
- Trail of Bits skills — https://github.com/trailofbits/skills — code auditing with CodeQL and Semgrep. Use when: a security review is needed.
- Caveman — https://github.com/JuliusBrussee/caveman — cuts tokens with terse output. Not checked.

Game dev
- No dedicated Godot/Unity/Roblox skill repo was confirmed in this scan. For engines use MCP servers instead (see [[cc-community-mcp-servers]]).

## Gotchas
- Skill descriptions decide when a skill fires, so a pack with many skills inflates the skill list budget.
- Most packs are written for generic web work; game, JUCE and Minecraft rules need your own text.
- Anthropic's repo says its skills are examples for demonstration; test before relying.

## Related
- [[cc-community-lists]] — where these were found
- [[cc-community-safety]] — read the repo before install
- [[claude-code-practices]] — skill limits and gotchas

## Sources
- https://github.com/anthropics/skills (checked 2026-12-03)
- https://github.com/hesreallyhim/awesome-claude-code (checked 2026-12-03)
- https://github.com/VoltAgent/awesome-claude-code-subagents (checked 2026-12-03)
