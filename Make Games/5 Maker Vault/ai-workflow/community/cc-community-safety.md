---
description: 'Supply-chain and prompt-injection risk of third-party skills, hooks, MCP servers and plugins, with a pre-install checklist. Read before installing anything from GitHub.'
tags: [ai-workflow, community, security]
updated: 2026-12-03
---
# Safety of community add-ons

## Recommendations
- Treat a skill, hook, plugin or MCP server like an npm package that can run as you. Read it first.
- If you run with few permission prompts, the install step is the real gate.

## How-to / examples
Checklist before installing
1. Open the repo: owner, last commit, issues, licence.
2. Read SKILL.md and every script. Search for `curl`, `wget`, `base64`, `Invoke-Expression`, `iex`, downloads of zips or exes, network calls to unknown hosts.
3. Refuse anything that tells you to download and run a binary, or fetches code at runtime (`curl | bash`).
4. Pin it: copy the files into a project or a fixed commit, not a moving `main` or auto-updating marketplace.
5. Check what it reads: memory files, `.env`, tokens. Keep secrets out of reach.
6. Try it in a throwaway project first.
7. For MCP: run it localhost-only, least rights, one at a time.

What the research says (vendor and preprint figures, not independently verified)
- Snyk ToxicSkills, 2026-02-05: 3,984 skills scanned from ClawHub and skills.sh; 13.4 percent had a critical issue; 76 malicious payloads confirmed by human review. Snyk sells a scanner. https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
- Common tricks: external binary downloads (often password-protected zips), base64 exfiltration, runtime remote scripts, edits to agent memory files, prompt injection (91 percent of confirmed malicious skills per Snyk).
- An arXiv study reports 26.1 percent of skills with a vulnerability: https://arxiv.org/html/2601.10338
- Publishing bar is low: a SKILL.md and a week-old GitHub account.

Tools seen (not run by me)
- NVIDIA SkillSpector — https://github.com/NVIDIA/SkillSpector — scanner for agent skills.
- Snyk `mcp-scan` — named in the Snyk post.
- Parry-guard, Gryph, Safety Net — see [[cc-community-hooks-and-statuslines]].

## Gotchas
- Prompt injection hides in plain English, so code scanners miss it.
- A good repo today can change after an update; pinning matters.
- Lists say nothing is audited (VoltAgent README) and one awesome-claude-code entry warns its scripts contact Baidu and Yandex.
- Your own limits (spending money, live data, sending messages) still apply to any third-party skill.

## Related
- [[cc-community-lists]] — where the add-ons come from
- [[cc-community-mcp-servers]] — per-server risks
- [[cc-community-hooks-and-statuslines]] — guard hooks
- [[claude-code-practices]] — permissions and hooks

## Sources
- https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/ (checked 2026-12-03)
- https://arxiv.org/html/2601.10338 (search result, checked 2026-12-03)
- https://github.com/VoltAgent/awesome-claude-code-subagents (checked 2026-12-03)
- https://github.com/hesreallyhim/awesome-claude-code (checked 2026-12-03)
