---
description: 'Claude Code rules from Anthropic docs with limits and numbers: CLAUDE.md size, memory, skills, subagents, hooks, context and cost. Read before editing CLAUDE.md, a skill, an agent file or a hook.'
tags: [ai-workflow]
updated: 2026-12-03
---
# Claude Code practices

## Recommendations
- Rule that must hold every time, no exceptions -> hook or deny rule, not CLAUDE.md. CLAUDE.md is a guideline Claude may judge inapplicable. Preference only -> leave it to Claude; delete hooks that only encode preferences. Keep the enforced set small (docs: if you reach forty hooks/deny rules, most are probably preferences).
- Give Claude a check it can run (test, typecheck, build, screenshot). "Done" claims without a check are the top failure.
- CLAUDE.md holds only what Claude cannot get from the code: exact build/test/lint commands, misleading places, decisions not in the repo, anything corrected twice. Do not describe architecture or file layout.
- Plain wording beats emphasis. IMPORTANT/ALL CAPS over-applies rules on current models; if a rule keeps being missed, the file is too long or the rule belongs in a hook.

## How-to / examples
Limits worth knowing (all from the docs below):

| Thing | Limit / behavior |
|---|---|
| CLAUDE.md | target under 200 lines per file; longer reduces adherence; a file over 4 MiB is skipped entirely (subdirectory CLAUDE.md and path-scoped rules have a smaller per-file limit) |
| Auto-memory MEMORY.md | first 200 lines or 25KB load at session start; details go in topic files |
| SKILL.md | keep under 500 lines; move reference to supporting files |
| Skill description + when_to_use | truncated at 1,536 chars in the listing; costs context every turn |
| Subagent descriptions | combined over 15,000 tokens triggers a startup warning |
| Skill after compaction | latest invocation re-attached, first 5,000 tokens each, 25,000-token shared budget |
| Prompt cache | ~1 hour on subscription, 5 min on API key; subagents 5 min |

Path-scoped rules: `.claude/rules/*.md` with a `paths:` frontmatter filter load only when matching files are touched.

Block-on-failure Stop hook (exit code 2 sends stderr back to Claude as the reason it cannot finish):
```json
{ "hooks": { "Stop": [ { "hooks": [ { "type": "command", "command": "pnpm tsc --noEmit 1>&2 || exit 2" } ] } ] } }
```
Format-after-edit: `PostToolUse` with `"matcher": "Edit|Write"`. Protect paths: `PreToolUse` hook that exits 2.

Hook exit codes: 0 = proceed (stdout JSON for structured control), 2 = block + stderr to Claude, any other code with no JSON = action proceeds (on most events). Pick exit-2 or JSON per hook, not both. Re-inject context after compaction with a `SessionStart` hook, matcher `compact`.

Subagent file (`.claude/agents/` project, `~/.claude/agents/` user; project wins over user). Only `name` and `description` required. Useful fields: `tools` (allowlist, enforced by the harness), `disallowedTools`, `model` (sonnet/opus/haiku/fable/full ID/inherit), `effort`, `maxTurns`, `isolation: worktree`, `skills` (preloaded), `memory`.
Model resolution order: per-invocation param, then definition `model`, then `CLAUDE_CODE_SUBAGENT_MODEL`, then parent model.

Skills: `disable-model-invocation: true` for side-effect workflows (deploy, commit); description is then not in context. `user-invocable: false` for background knowledge. `context: fork` runs a skill in a subagent.

Context habits: `/clear` between unrelated tasks; `/compact <focus>` with what to keep; `Esc` the moment Claude drifts; after two failed corrections `/clear` and write one better prompt. `/rewind` (Esc twice) rolls back code and/or conversation.

## Gotchas
- Subagents start fresh: no conversation, no invoked skills, no read files. They get their system prompt, the delegation message, CLAUDE.md (unless `omitClaudeMd`; built-in Explore, Plan and web-fetch skip it) and a git status snapshot. Restate critical rules in the delegation message.
- Background subagents get a reduced tool set; do not rely on exotic tools. `AskUserQuestion` is never available to subagents.
- Nesting is allowed up to 3 layers by default (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`; 1 disables). At least 20 concurrent by default.
- `prompt` and `agent` hooks ask a model, so they are not deterministic; use `command`/`http`/`mcp_tool` hooks for enforcement.
- PostToolUse on `Edit|Write` does not see files changed through shell commands; use a Stop hook that scans the tree once per turn if every change must be seen.
- Empty matcher on `PermissionRequest` auto-approves everything; keep matchers narrow.
- A Stop hook that blocks eight times in a row with no tool call between is overridden and the turn ends; raise with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`.
- Plugin subagents ignore `hooks`, `mcpServers`, `permissionMode`.
- Windows: a committed symlink needs Developer Mode/admin and checks out as plain text without `core.symlinks`; use an `@AGENTS.md` import instead of a CLAUDE.md symlink.
- Hook scripts on Windows: normalize backslashes in `file_path` before pattern matching (the docs' own example does this).
- Delegating the same task to a subagent does not improve the answer. A fresh reviewer helps because it has not seen your reasoning. Subagents cost extra tokens and a fresh one must re-gather context, so can be slower than doing it inline.
- Old advice the docs now call obsolete: "manage context aggressively" (1M windows + auto-compact), "think hard" phrases (use effort), "keep going / don't be lazy" lines, describing architecture in CLAUDE.md.

## Recommendations
- Global rule files load every session. Check their sizes against the 200-line target before adding more; move area-specific rules into `paths:`-scoped rules.
- Model choice per task: the docs' guidance is that haiku fits simple subagent jobs (collect importers, check links), and reviewers get read-only `tools`.

## Related
- [[ai-workflow-resources]] — which doc page each limit and number comes from
- [[windows-gotchas]] — shell and path traps when hooks and scripts run on Windows

## Sources
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/hooks-guide
