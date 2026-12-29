---
description: 'Securing the update channel and the dependency chain: signed updates, HTTPS only, lockfiles, npm/NuGet/Gradle risks, typosquatting, install scripts, CI hygiene, plus lessons from fractureiser (Minecraft, 2023) and the Shai-Hulud npm worm (2025). Read before adding a dependency, building an updater, publishing a mod, or setting up CI.'
tags: [security-and-privacy]
updated: 2026-12-03
---
# App, updater and supply-chain security

Apply when: adding any package, writing or changing an auto-updater or installer, publishing a mod/jar/exe, wiring GitHub Actions, or installing a mod/tool someone else made. Two sides: what you ship to others, and what you pull into your own PC.

## How-to / examples

### Your updater is the highest-value target
If an attacker can push a file through your updater, they run code on every user's PC. Treat updater and installer code as high-risk work. Minimum bar:
1. **HTTPS only**, with certificate validation left on. Never `ServicePointManager`/`rejectUnauthorized` workarounds to "fix" an error.
2. **Verify before running**: signature check of the update package against a public key baked into the app (not fetched from the same server), plus a SHA-256 check against a manifest. A hash served from the same place as the file only catches corruption, not a hacked server.
3. **Authenticode-sign** the exe/installer (see [[code-signing-and-smartscreen]]); keep the signing key off the build machine's repo, in a hardware token or a cloud signing service, never in git (see [[secrets-in-code-and-leak-response]]).
4. **Update manifest rules**: version must be higher than installed (stop downgrade attacks to a vulnerable build), file names/paths from the manifest are validated (no `..`, no absolute paths), size limit, download to a temp dir, verify, then swap atomically with a rollback copy (see [[desktop-auto-updates]]).
5. **Least privilege**: updater runs as the user, not admin, unless the install location needs it. Never run the downloaded file with elevated rights without the signature passing.
6. **Kill switch**: be able to publish a "stop, bad version" flag the app checks, and know how to revoke a release fast.
7. Publish checksums and the signing identity on the project page so users can verify.

### Pulling dependencies safely (npm, NuGet, Gradle, pip)
- **Fewer dependencies** is the best control. Each package is code you run with your full account rights; one bad one steals browser data and tokens. Do not add a library for a 10-line function.
- **Commit the lockfile** (`package-lock.json`, `packages.lock.json`, Gradle dependency locking) and install from it: `npm ci` fails if the lockfile and `package.json` disagree and never rewrites the lockfile (npm docs). Update deliberately, review the diff.
- **Install scripts run code at install time.** `npm config set ignore-scripts true` (or `npm ci --ignore-scripts`) skips pre/post-install hooks; turn them on only for packages that need a build step.
- **Typosquatting/lookalikes**: check the exact name, publisher, weekly downloads, repo link and age before `install`. Be wary of packages created last week, names one letter off a famous one, and "mod helper" packages.
- **Pin versions** for anything shipped; prefer exact versions or a narrow range over `latest`/`*`.
- **Dependabot alerts** (GitHub) flag known-vulnerable dependencies when the advisory database or dependency graph changes; turn alerts on for every repo. Per GitHub's page, assigning alerts needs a Code Security/Advanced Security license; the page did not state the cost of alerts themselves, so check Settings > Code security for what your account shows.
- Prefer maintained, popular, single-purpose packages from known authors; skim the install-time scripts and recent release notes of anything new.
- For .NET: restore from the official NuGet feed only, no extra feeds without a reason; for Gradle/Fabric mods: only the official Maven repos (Fabric, Maven Central) plus ones you name.

### CI and GitHub Actions
- Pin third-party actions to a full commit SHA, not a tag (tags can be moved).
- Give the workflow the smallest `permissions:` block (`contents: read` by default).
- Never print secrets; do not run untrusted PR code with secrets available (the `pull_request_target` footgun).
- Store release-signing secrets only in Actions environment secrets with required reviewers, or better, avoid long-lived keys with OIDC (OWASP).
- Turn on branch protection for `main`, secret scanning and push protection, and require 2FA on the account (see [[account-security-and-2fa]]).

### Installing other people's mods and tools
- Download only from the official page (Modrinth, CurseForge project, GitHub release) and compare the file hash/name to the page. A mod needs no network, file-system or "run this exe" behavior beyond its job; unexpected behavior is a red flag.
- Test unknown mods in a throwaway profile or VM, not the main account that holds Discord, browser logins and the Minecraft/Microsoft login.
- Do not run executables from Discord DMs, "test my game" links, or cracked-software sites (the usual route for token stealers).

## Lessons from fractureiser (June 2023)
- Malicious code was embedded in mods and modpacks on CurseForge and BukkitDev. The mitigation team's page says it targeted Windows and Linux and the event was over by the time of its follow-up (meeting 2023-06-08), with a copycat "still possible".
- Technical write-up: a tiny Stage 0 hidden in a mod's main class static initializer pulled remote code through a URLClassLoader; later stages set persistence (Run key/Startup folder or scheduled task on Windows, systemd units on Linux), stole Microsoft/Minecraft launcher tokens, Windows Credential Manager entries, Discord tokens and account details, browser cookies and saved logins, crypto wallets and clipboard data, and re-infected other jars it found on disk.
- Injection route: malicious jars were added to modpacks without their authors knowing, and the malicious updates were archived right after upload so they were visible only through the API; accounts were single-use with autogenerated names.
- Takeaways:
  - **Authors**: a mod you publish is a target for being repacked or trojaned; sign/hash releases, keep your own accounts on hardware 2FA, and watch for unknown uploads under your name.
  - **Users**: any jar is code with your full user rights. The first line of defense is where it came from and how new the account is.
  - **If infected**: assume tokens and passwords are stolen. From a clean device change passwords, revoke Discord/Microsoft sessions, reinstall Windows or restore a known-good image rather than "cleaning", then rotate any bot tokens and API keys that were on that PC.
  - **Design**: malware that edits other jars is why you should keep project build outputs and your mod workspace on a machine you keep clean and rarely touch with third-party tools.

## Lessons from the Shai-Hulud npm worm (Sept 2025)
- CISA's alert dated 2025-09-23 reports a widespread compromise of npm packages (over 500 per the alert and press coverage) where malware scanned the environment for credentials. CISA's advice: review all npm dependencies including transitive ones against lockfiles, rotate credentials, use phishing-resistant MFA. A second wave was reported by NCSC New Zealand on 2025-11-25.
- Takeaway: a stolen npm/GitHub token from one maintainer becomes malware in every downstream install. Reasons to keep lockfiles, `npm ci`, ignore-scripts, and short-lived tokens with 2FA.

## Gotchas
- A passing antivirus scan means little for a freshly built, obfuscated stealer.
- "Signed" proves who signed, not that the code is safe. Protect the key.
- Auto-merging dependency bumps removes your review step; merge security updates after a quick look at the changelog.
- Do not disable SmartScreen/Defender on the dev PC to "make the build run"; add a narrow exclusion for the build folder instead (and only if truly needed).
- Anti-cheat or "protection" tricks like obfuscation do not stop trojaning; they just make analysis harder.

## Related
- [[desktop-auto-updates]] — update flow design; add the signature/downgrade checks above.
- [[code-signing-and-smartscreen]] — Authenticode signing and reputation.
- [[secrets-in-code-and-leak-response]] — protect signing keys and tokens used by CI.
- [[account-security-and-2fa]] — hardware keys for GitHub and registry accounts.
- [[threat-modeling-lite-for-solo-devs]] — the update channel as a trust boundary.

## Sources
- fractureiser project page and tech write-up, https://github.com/trigram-mrp/fractureiser and https://github.com/trigram-mrp/fractureiser/blob/main/docs/tech.md, checked 2026-12-03.
- CISA, Widespread Supply Chain Compromise Impacting npm Ecosystem, 2025-09-23, https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem (details via search summary; page itself not fetched), checked 2026-12-03.
- NCSC NZ follow-up alert, https://www.ncsc.govt.nz/alerts/supply-chain-compromise-impacting-npm-ecosystem/ (search summary), checked 2026-12-03.
- npm Docs, npm ci, https://docs.npmjs.com/cli/v10/commands/npm-ci, checked 2026-12-03.
- GitHub Docs, About Dependabot alerts, https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts, checked 2026-12-03.
- OWASP Secrets Management Cheat Sheet (CI/OIDC), https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, checked 2026-12-03.
