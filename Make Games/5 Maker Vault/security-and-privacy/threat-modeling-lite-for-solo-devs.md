---
description: 'A 10-minute threat model in plain words: assets, who attacks, trust boundaries, STRIDE as six questions, and "never trust the client" applied to games, mods, bots and apps. Read at the start of any feature that takes input from users, the network, files, or other players.'
tags: [security-and-privacy]
updated: 2026-12-03
---
# Threat modeling lite

Apply when: designing a new feature or project, adding a network call, accepting user input (chat commands, uploads, mod packets, remote events, form fields), or reviewing code for "what could go wrong". Goal is a short written list, not a document.

## How-to / examples

### The 10-minute pass (write the answers in the project's notes)
1. **What am I protecting?** List assets: player data/saves, currency and purchases, bot tokens, user accounts, your accounts and signing keys, client site content, the PC of every user who runs your app.
2. **Who would attack and why?** Realistic small-project attackers: bored exploiters and cheaters, spammers and raiders, credential-stuffing bots, mod/crack uploaders, scrapers, a griefer with a grudge, and malware authors who want your distribution channel (the updater). Not a nation-state; skip those.
3. **Draw the trust boundaries.** Every place data crosses from less trusted to more trusted is a boundary: client to server, user text to bot command, downloaded file to updater, website form to email, mod jar to game, plugin to host process. Code on the "outside" of a boundary is hostile.
4. **Ask STRIDE per boundary** (Microsoft's framework, in plain words):
   - **S**poofing: can someone pretend to be another user, the server, or the update source?
   - **T**ampering: can data be changed in transit or on disk (save file, config, update package, network packet)?
   - **R**epudiation: can someone do harm and there is no log to show who? (moderation actions, purchases)
   - **I**nformation disclosure: can they read what they should not (tokens in logs, other users' data, source maps, error pages)?
   - **D**enial of service: can one actor spam the bot, flood a remote, upload a huge file, or crash the server for everyone?
   - **E**levation of privilege: can a normal user reach admin commands, another player's data, or run code on the host?
5. **Pick the top 3** by (how easy x how bad). Fix those; write down the rest as accepted risk.

### Never trust the client (the rule behind most small-project holes)
- Anything running on the user's machine (a game client, a mod, a desktop app, browser JS) can be read and modified. Roblox's docs state it directly: exploiters control their local state and network traffic and can fire remotes with arbitrary arguments at any rate; the server must be the source of truth. Details in [[networking-and-security]].
- Server checks: **who** is asking (authenticated), **may they** (authorization per action, not just per login), **is the input sane** (type, range, length, rate), **does state allow it** (cooldown, cost, ownership).
- Never take price, damage, position-claims, "I won", or user IDs from the client. Take intent ("buy item X") and compute the rest on the server.
- Rate-limit everything a client can trigger. Roblox: assume a remote could be called 1000+ times a second.
- Client-side anti-cheat and obfuscation only slow people down. Use them to raise cost, never as the lock.

### Bot-specific (Discord)
- Treat every message, username, nickname, embed and attachment as untrusted text. Never pass it to `eval`, a shell, a file path, or a SQL string. Escape mentions (`allowedMentions`) so users cannot make the bot ping @everyone.
- Gate admin commands by Discord permission checks **on the server side of the bot** (role/ID allowlist), not by hiding the command.
- If the bot calls an LLM, user text is also untrusted instructions: prompt injection can make the model say or do things. Give the model no tools or secrets it should not expose; keep tokens out of its context. See [[persona-bot-prompting-and-cadence]].

### Mods and plugins
- A mod or plugin runs with the full rights of the player's account. Ship only code you would run yourself, pin dependency versions, and publish checksums. Distribution channel safety is in [[app-updater-and-supply-chain-security]].
- Server-side mods: validate any packet from a client mod (OWASP A01 Broken Access Control is the top 2025 category). See [[networking-payloads]] for the Fabric packet side.

### Apps with files
- Anything parsed from disk or network (saves, JSON, images, zips) can be malformed on purpose. Check size limits, reject unknown versions, never extract archives without checking paths for `..` (zip-slip), and keep a backup before overwriting (see [[safe-persistence]]).

### OWASP Top 10:2025 as a checklist (names only; read the project page for detail)
A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions. For a small project the ones that bite most: A01 (missing server-side checks), A02 (default configs, open ports, debug on), A03 (dependencies), A07 (weak login).

### Cost abuse: ways one user can run up your bill (TikTok lesson, 2026-12-03)
Anything that costs money per call (AI, maps, storage, bandwidth) can be abused on purpose. Check each one, with the usual fix:
- Switching the AI to the most expensive model: the server picks the model; never take it from the client.
- Reloading the map a million times: cache tiles, rate-limit per user, lock the API key to your domain or app.
- Asking the chatbot to "say hi forever": cap output tokens and turns per message.
- Holding refresh on a homepage that loads every post: paginate and cache.
- "Keep searching until 100% sure": cap agent loops, tool calls and time per request.
- Hotlinking your images on a big site: hotlink protection or signed URLs; watch bandwidth.
- Talking to the AI voice for eight hours: session length and daily minute limits.
- Typing an address one letter at a time into paid autocomplete: debounce, minimum characters, session tokens.
- Hooking your chatbot to a 50,000-person Discord: per-user and per-key limits, not just per-request.
- Uploading one photo the app resizes forever: max file size and dimensions, resize once and store the result.
Backstop for all of them: per-user quotas plus a hard spending cap and billing alerts at the provider.

### What an attacker tries next on an AI-built app (TikTok lesson, 2026-12-03)
The 13 attempts are from the video's on-screen list; the check for each is ours. Test your own app for each:
1. Random emails at login: different errors for "no account" vs "wrong password" tell them which emails exist. Use one message for both.
2. Typing `/api/users` in the browser: every API route needs a login and an owner check, and lists must not dump all users.
3. Flipping `premium` to true: plan, role and price live on the server, never in a client flag.
4. Refund but keep premium: handle refund and cancel webhooks from the payment provider and remove access.
5. Password-reset link sent to their email: the reset goes only to the email on file, never to one from the request.
6. Staying logged in: logout and password change must end every session and token.
7. Asking your AI for other people's uploads: the AI's tools only see the asking user's data (prompt injection can't widen it).
8. Reading deleted messages: deleted data really disappears from API responses.
9. Home address in photos: strip EXIF/GPS from uploaded images.
10. Fake emails from you: set SPF, DKIM and DMARC on your domain, and don't let a form send email to any address.
11. Copying your whole code from the browser: no source maps in production, no secrets or admin logic in client code.
12. Database password in an error page: show generic errors to users; details only in server logs.
13. Downloading every photo: storage is private, links are signed and expire, file names are not guessable.

## Gotchas
- Do not ship "security by hiding the endpoint". An unlinked admin URL gets found by scanners.
- Do not roll your own crypto or login. Use the platform's auth (Discord OAuth, Roblox identity, a hosted provider) and a standard password hashing library (argon2/bcrypt) if passwords are ever stored.
- Log enough to answer "who did what" (actor ID, action, time) but not secrets or full message content; OWASP lists missing logging as its own failure class.
- Do not turn a threat model into a month of work. If the fix is bigger than the harm, write "accepted" and move on.
- Test the attack, not just the feature: send the bad value, call the remote 500 times, drop in a malformed file.

## Related
- [[networking-and-security]] — Roblox server-authority rules in practice.
- [[small-multiplayer-netcode]] — authoritative server design for small games.
- [[secrets-in-code-and-leak-response]] — what to do about the asset class "keys and tokens".
- [[app-updater-and-supply-chain-security]] — the update channel as an attack path.
- [[discord-bot-policy-and-safety]] — Discord rules that overlap with abuse handling.

## Sources
- Roblox Creator Docs, Security tactics, https://create.roblox.com/docs/scripting/security/security-tactics, checked 2026-12-03.
- OWASP Top 10:2025, https://top10.owasp.org/2025, checked 2026-12-03 (category names read; no release date shown on the page).
- STRIDE: Microsoft Threat Modeling, widely documented framework (not re-fetched this session; plain-word glosses are mine).
- OWASP Secrets Management Cheat Sheet (logging, least privilege), https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, checked 2026-12-03.
- TikTok by ryannaghib, "10 ways your vibe coded app costs you THOUSANDS", auto-captions read 2026-12-03.
- TikTok by ryannaghib, "What a HACKER tries NEXT on your vibe coded app", watched frame by frame 2026-12-03 (no captions).
