---
description: 'Community hooks (safety guards, notifications) and status line projects for Claude Code, with what each does. Read before adding a hook or status line.'
tags: [ai-workflow, community, hooks, statusline]
updated: 2026-12-03
---
# Hooks and status lines

## Recommendations
- A hook is a rule, CLAUDE.md is advice. Put hard rules in hooks (a recurring community line).
- A setup that runs with few or no permission prompts needs guard hooks even more.

## How-to / examples
Hooks
- Claude Code Safety Net — https://github.com/kenryu42/claude-code-safety-net — blocks destructive git and filesystem commands. Use when: unattended or away runs.
- Dippy — https://github.com/ldayton/Dippy — auto-approves safe bash via AST parsing, prompts on destructive ones. Use when: cutting prompts without allowing everything.
- Agent Guard — https://github.com/JeongJaeSoon/agent-guard — secret-leak guard with git hooks and CI. Use when: bot `.env` and API keys.
- Gryph — https://github.com/safedep/gryph — YAML policy via hooks, events to SQLite. Use when: wanting an audit log.
- Parry-guard — https://github.com/vaporif/parry-guard — prompt injection scanner in hooks; self-described early development.
- Hooks complete guide — https://hidekazu-konishi.com/entry/claude_code_hooks_complete_guide.html — every event, return channels, anti-patterns. Use when: debugging a hook (compare [[claude-code-practices]]).
- tmux-claude-status-tabs — https://github.com/LiveNL/tmux-claude-status-tabs — session state in tmux tabs. Only useful with tmux.
- Stop hook for context: ykdojo tips (https://github.com/ykdojo/claude-code-tips) describe a Stop hook that checks context use and suggests a fresh session above about 85 percent; needs auto-compact off.

Status lines
- ccstatusline — https://github.com/sirmalloc/ccstatusline — model, git branch, token use, configurable.
- Claude HUD — https://github.com/jarrodwatts/claude-hud — context, tools, agents, todos.
- CCometixLine — https://github.com/Haleclipse/CCometixLine — Rust binary, git and usage, TUI config.
- claude-statusbar — https://github.com/leeguooooo/claude-code-usage-bar — rate-limit projection, cost.
- ykdojo's sample script (Tip 0): model, directory, branch, token bar, last message.
Freshness for all: not checked. Pick the one that is a plain script before a compiled binary.

## Gotchas
- A hook runs with your full user rights on every tool call; read its script and any network calls first.
- Status lines run often; a slow one drags the UI. Test its time.
- Windows: many examples assume bash, jq or tmux. Check they run in Git Bash or PowerShell.
- Guard hooks can block a legitimate script flow; test hooks with a normal build.

## Related
- [[claude-code-practices]] — hook exit codes and limits
- [[cc-community-safety]] — treat hooks as code you run
- [[cc-community-lists]] — where to find more

## Sources
- https://github.com/hesreallyhim/awesome-claude-code (checked 2026-12-03)
- https://cdn.jsdelivr.net/gh/ykdojo/claude-code-tips@main/README.md (checked 2026-12-03)
