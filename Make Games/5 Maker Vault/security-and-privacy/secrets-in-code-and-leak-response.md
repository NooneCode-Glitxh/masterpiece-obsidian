---
description: 'Keeping API keys, bot tokens and .env values out of code and git, GitHub push protection and secret scanning, scoped tokens, and the exact steps after a secret leaks (revoke first, then clean). Read before committing any config, setting up a bot or CI, or when a key may have been exposed.'
tags: [security-and-privacy]
updated: 2026-12-03
---
# Secrets in code and leak response

Apply when: a project touches an API key, Discord bot token, Roblox/Open Cloud key, signing cert, database URL, webhook URL, or any `.env`; when creating a repo; when you see a secret-looking string in a diff, log or screenshot.

## How-to / examples

### Rules for every project
1. Secrets live **outside the repo**: `.env` (gitignored), OS keychain/Windows Credential Manager, or the host's secret store. Never in source, config JSON that is committed, README examples, issue text, or screenshots.
2. Commit a `.env.example` with fake placeholders (`DISCORD_TOKEN=put-token-here`) so the shape is documented.
3. Add to `.gitignore` **before the first commit**:
```
.env
.env.*
!.env.example
*.pfx
*.p12
*.key
*.pem
secrets/
```
4. Least privilege: one token per purpose, with the smallest scope. OWASP's Secrets Management cheat sheet: scope each workload to only the secrets and operations it needs, and rotate by risk, immediately on suspected compromise.
5. Prefer short-lived credentials. In CI, use the built-in `GITHUB_TOKEN` or OIDC federation rather than a stored long-lived cloud key (OWASP, same sheet).
6. GitHub personal access tokens: use **fine-grained** tokens (one owner, chosen repos, minimum permissions) with an expiry; classic tokens reach every repo the account can. Where possible use GitHub CLI/Git Credential Manager so no token sits in a file (GitHub Docs).
7. A client-side app (desktop app, mod, Roblox client, website JS) **cannot hold a secret**. Anything shipped to the user can be extracted. If a feature needs a key, put it behind your own small server and call that, with rate limits. See [[threat-modeling-lite-for-solo-devs]].

### Node / Discord bot pattern
```js
// config.js
import 'dotenv/config';
const token = process.env.DISCORD_TOKEN;
if (!token) throw new Error('DISCORD_TOKEN missing; copy .env.example to .env');
```
- Log only that a token is present, never its value. Strip tokens from error output and crash reports (see [[crash-reports-and-local-logs]] for what gets collected).
- Never paste a `.env` or a log containing one into chat, a bug report, or a Discord help channel.

### Stop leaks before they land
- GitHub **push protection** blocks pushes containing detected secrets (partner patterns, generic patterns like private keys, custom patterns). User push protection is on by default on GitHub.com for pushes to public repos; the repo-level version needs GitHub Secret Protection and is off by default. A bypass needs a reason ("used in tests", "false positive", "I'll fix it later") and the last one leaves an open alert (GitHub Docs).
- Secret scanning alerts for partners are on by default for all public repos and public npm packages, so a leaked key in a public repo may get auto-flagged to the provider within minutes. Treat that as a warning that scrapers are faster still.
- Local belt-and-braces (rule of thumb): a pre-commit scanner such as gitleaks or trufflehog in a hook; run it once over the full history of old repos before making them public.
- Review `git diff --staged` before commit when the change touches config, auth, or deploy files. Claude: do this by default on those paths.

### If a secret leaked (order matters)
1. **Revoke/rotate first**, within minutes. Discord: Developer Portal, Bot, Reset Token. GitHub: delete the token in Developer settings. Cloud/API keys: regenerate in the provider console. GitHub's own guidance: revoke or rotate before any cleanup, because removing the commit does not make a copy safe.
2. Update the new secret where the app reads it (host env, `.env`), restart, and confirm the app works.
3. Check usage logs of the old key for activity you did not make (bills, API calls, messages sent, repos cloned). If any, treat it as an incident: tell affected clients.
4. Then clean the history **only if needed**. For revoked credentials GitHub says you generally do not need to rewrite history; it matters mainly for data that cannot be revoked (personal data, private IP).
5. If cleaning: `git revert` does not help (the old commit stays). Use `git filter-repo` (v2.47+ has `--sensitive-data-removal`), then `git push --force --mirror origin`; PR refs under `refs/pull/` are read-only and will fail. Expect broken hashes, lost signatures, and old clones that can re-push the secret. Old commits may remain reachable via forks, cached views and PRs; GitHub Support only helps for data that cannot be mitigated by rotating. Do not paste the secret into the support ticket (GitHub Docs).
6. Add the missing guard (.gitignore line, push protection, hook) so the same slip cannot recur, and write a one-line entry in the project's notes.

## Gotchas
- A deleted file or amended commit is still in the history, reflog, forks and any clone someone made. Assume leaked = compromised for good.
- Environment variables can leak through process listings, logs and crash dumps (OWASP); a runtime secret manager is better when the host offers one.
- Docker: never bake secrets into images via `ENV`/`ARG` (OWASP).
- Screenshots and screen recordings leak tokens: stream/record with the dev portal and `.env` windows closed.
- A Discord webhook URL is a secret too; anyone with it can post as the webhook.
- Test keys are fine in tests; live keys never. Name them differently so a mix-up is visible.
- Generated-by-AI code often has a placeholder key pasted from an example; grep new files for `sk-`, `ghp_`, `github_pat_`, `AKIA`, `Bearer ` before commit.
- **A `.env` file does not hide a key in a browser or phone app** (TikTok lesson, 2026-12-03). If the app calls OpenAI/Anthropic/etc. from the browser, the key ships with it: DevTools > Network shows it in the request, and a phone app's key can be pulled out of the app file. Others then run their stuff on your key and you get the bill. Fix: the app calls your server, only the server holds the key, plus a per-user limit so it cannot be drained. Build tools put prefixed values (`VITE_`, `NEXT_PUBLIC_`) into the shipped code on purpose, so a key under those names is public.
- Private repos are not a vault: contractors, forks, CI logs, and a future public flip all expose them.

## Related
- [[account-security-and-2fa]] — the accounts that issue and revoke tokens must themselves be locked down.
- [[app-updater-and-supply-chain-security]] — CI secrets and dependency malware that steals them.
- [[discord-bot-policy-and-safety]] — Discord-side rules for tokens and intents.
- [[crash-reports-and-local-logs]] — keep secrets out of what the app logs and uploads.
- [[discord-bot-hosting-options]] — where the bot token lives on each host

## Sources
- GitHub Docs, About push protection, https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection, checked 2026-12-03.
- GitHub Docs, Removing sensitive data from a repository, https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository, checked 2026-12-03.
- GitHub Docs, Best practices for preventing data leaks, https://docs.github.com/en/code-security/getting-started/best-practices-for-preventing-data-leaks-in-your-organization, checked 2026-12-03.
- GitHub Docs, Managing your personal access tokens, https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens, checked 2026-12-03.
- OWASP Secrets Management Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, checked 2026-12-03.
- TikTok by ryannaghib, "Your env file isn't what you think it is", auto-captions read 2026-12-03.
