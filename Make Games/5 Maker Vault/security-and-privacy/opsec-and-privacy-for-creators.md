---
description: 'OPSEC and privacy for a creator who builds in public: what not to post (employer, location, schedule), geotags and image metadata, doxxing prevention, separating creator identity, data brokers, and how to answer a hostile fan or leak. Read before any public post, profile, devlog, store page or streaming setup.'
tags: [security-and-privacy]
updated: 2026-12-03
---
# OPSEC and privacy for creators

Apply when: writing a bio, devlog, release note, store page, Discord server, YouTube/Twitch/Roblox profile, or any public post; publishing screenshots, videos or photos; registering a domain or company; getting a threat or doxx attempt. Anyone with a day job, a sensitive employer or just a home address worth protecting has a public footprint that can reveal more than intended. If an employer or organization has its own social media policy, that policy beats this note.

## How-to / examples

### Baseline guidance (widely repeated in social-media privacy guidance)
- Disable geotagging and location-based social networking features on every platform.
- Use strong privacy settings and two-step verification.
- Review photos and videos for sensitive details before posting.
- Do not post an employer's internal details, schedules, travel dates or locations, or unreleased information.
- Talk to family and friends so they know what not to post about you.

### Rules for creator accounts (my application; adjust to your situation)
1. **Do not name** your employer's internal details, team, work schedule, travel dates, trips, or coworkers. Several small facts together (workplace, schedule, role, routine, car) form a targeting package, so keep combinations out of public bios and pages.
2. **No live location.** Do not stream or post in real time from a place that identifies your routine. Delay clips by days, blur backgrounds.
3. **Business work:** a client's site may list the client's business address publicly (that is the client's), but your home address must not appear on any invoice, domain record, Terms page or business filing.
4. **Hours and presence**: do not announce "I'm out until X" or "alone at home". Post release dates, not schedules.
5. **Screens and desktops**: crop out taskbar, Discord friend list, email subjects, usernames, paths like `C:\Users\<real name>\...`, and notification toasts. In screenshots of code, check for tokens and API keys (see [[secrets-in-code-and-leak-response]]).
6. **Employer devices and information stay off personal projects.** Never use work hardware, time, network or non-public information for creator work, and check your contract for rules on outside work.

### Image, video and file metadata
- Photos from phones can carry EXIF: GPS coordinates, device model, timestamp. Many big platforms strip it on upload, but not all hosts, forums, Discord attachments sent as "file", cloud links or direct uploads to a personal site do (rule of thumb; verify per platform by uploading a test photo and downloading it back).
- Strip before sharing: turn off location tagging in the camera app, then run the file through `exiftool -all= file.jpg` (keep a backup) or Windows "Properties > Details > Remove Properties and Personal Information".
- PDFs and Office files carry author and path metadata (`File > Info > Inspect Document`). Exported videos can carry encoder metadata and a creation time; re-export through a clean preset when it matters.
- Game builds and mod jars can embed your Windows username in debug paths (PDB paths, build logs). Build in a neutral account or with path-stripping settings and check with `strings`/a hex viewer before releasing.
- Reflections: windows, car plates, mail, badges, maps on a wall, and video-chat backgrounds give away more than the subject.

### Separate the creator identity
- Use a **creator handle** unlinked from your legal name in every account name, repo owner, commit email, domain WHOIS and store listing. GitHub: set a "no-reply" commit email (Settings > Emails > Keep my email private) and turn on "Block command line pushes that expose my email".
- Domain WHOIS: enable the registrar's privacy/redaction service (most registrars redact by default for individuals; confirm on the domain's page).
- Separate emails by role: a personal/banking email nobody sees, one for accounts, one public contact for business. Use email aliases (simple forwarding addresses) per site so a breach or spam tells you where it leaked.
- Do not reuse the creator handle on personal or work accounts; usernames are the easiest way for strangers to link identities.
- Payment and payout: use a business-style payee name where the platform allows, and do not put a home address on public storefronts; use a PO box/virtual mailbox if one is required.
- Keep a short written rule for what you will and will not show on camera or mic (voice, family, home, car).

### Doxxing and harassment prevention
- Search yourself periodically (name, handle, email, phone) in a private window to see what is public. Remove entries from data-broker/people-search sites through their opt-out pages; expect to repeat every few months because listings reappear (rule of thumb).
- Lock down friend lists, past tags and old posts; delete old accounts that name a workplace or hometown.
- Turn on 2FA with hardware keys everywhere ([[account-security-and-2fa]]) and add a carrier PIN so the number is not hijacked.
- Discord server and Roblox/Minecraft communities: do not give any moderator or collaborator access to personal contact info; use a role email. Remove user IDs and IPs from logs you share publicly.
- Do not click links from angry or unknown players and do not join voice calls from unknown invites on your main PC; direct calls and some links can expose your IP address. A VPN helps with that but does not fix account-level doxxing.

### If you are targeted
1. Do not engage or retaliate. Screenshot and save evidence (URLs, timestamps) to a folder.
2. Report on the platform and block; change passwords/sessions on accounts that might be reached.
3. If personal or employer information is exposed, tell your employer's security contact promptly; many have a process for threats and exposure. If there is an immediate threat, call 911 or local law enforcement.
4. Take down the source of the leak (a photo with GPS, a repo with a real name) and ask platforms to remove copies.

## Gotchas
- Context combos reveal more than single facts: workplace + schedule + role + routine + car + photo background.
- Friends' and family's accounts leak you; ask them first.
- Past posts and Wayback/Archive copies remain after edits; assume permanence and write accordingly.
- "Private" accounts are only as private as their followers. Vet requests.
- Do not discuss internal job tasks on public hiring or portfolio pages; say only what your employer approves.

## Related
- [[account-security-and-2fa]] — hardware keys and SIM-swap defense that stop most targeting.

## Sources
- GitHub email privacy setting: general GitHub account feature, not re-fetched this session.
- General social-media privacy guidance (geotagging, review before posting, family awareness), summarized.
