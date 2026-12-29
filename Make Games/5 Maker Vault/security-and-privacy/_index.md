---
description: 'Index of the security-and-privacy category: practical defensive security for a solo developer and creator (accounts, secrets, threat modeling, updaters and dependencies, client sites, OPSEC for creators). Pick notes by their one-line description.'
tags: [security-and-privacy, index]
updated: 2026-12-03
---
# Security and privacy

Defensive only. Load the matching note whenever a task touches logins, keys, user input, updates, dependencies, client sites or anything you post publicly.

| Note | What's in it |
|---|---|
| [[account-security-and-2fa]] | Password manager, passkeys, 2FA ranked (hardware key > passkey > TOTP > SMS), recovery codes, SIM-swap defense, which accounts to lock first (email, GitHub, registrar, Discord, payments), hijack response order. Read when setting up or auditing any login. |
| [[secrets-in-code-and-leak-response]] | Keeping API keys, bot tokens and .env out of git, .gitignore patterns, GitHub push protection and secret scanning, scoped tokens, and the revoke-first steps after a leak. Read before committing config or when a key may be exposed. |
| [[threat-modeling-lite-for-solo-devs]] | 10-minute threat model, trust boundaries, STRIDE in plain words, never trust the client for games, mods and bots, OWASP Top 10:2025 as a checklist. Read at the start of any feature that takes outside input. |
| [[app-updater-and-supply-chain-security]] | Signed updates, HTTPS, downgrade checks, lockfiles, npm/NuGet/Gradle risks, CI hygiene, plus lessons from fractureiser (2023) and the Shai-Hulud npm worm (2025). Read before adding a dependency, writing an updater or publishing a mod. |
| [[client-site-security-basics]] | Static over CMS, HTTPS and the few headers worth setting, form spam, registrar and DNS lock, giving clients access safely, backups and defacement response. Read when building, hosting or handing off a site. |
| [[opsec-and-privacy-for-creators]] | OPSEC for creators: what not to post, geotags and EXIF, separating creator identity, doxxing prevention, what to do if targeted. Read before any public post, profile or screenshot. |
