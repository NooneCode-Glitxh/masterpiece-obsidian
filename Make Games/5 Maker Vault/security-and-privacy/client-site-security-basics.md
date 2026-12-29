---
description: 'Security for static and small client websites: HTTPS/HSTS, the few headers worth setting, form spam, keeping sites simple (static over CMS), registrar and DNS lock, backups, and giving clients access without sharing your logins. Read when building, hosting, handing off or auditing a small client site.'
tags: [security-and-privacy]
updated: 2026-12-03
---
# Client and personal site security basics

Apply when: starting a client site, choosing static vs CMS, adding a contact form, setting up hosting/DNS/domain, delivering or taking over a site, or when a site shows a browser warning or gets defaced/spammed.

## How-to / examples

### Choose the smallest attack surface
- **Static HTML/CSS/JS on a CDN host** (Cloudflare Pages, Netlify, GitHub Pages) has no database, no login, no plugin to patch. Default to this for small business sites.
- A CMS (WordPress etc.) adds an admin login, plugins and themes that are the usual break-in route (OWASP: Security Misconfiguration and Software Supply Chain Failures are top-3 categories in 2025). If a client truly needs one: managed hosting that auto-updates core, as few plugins as possible, nothing abandoned, unique admin, 2FA, no "admin" username, automatic backups, and a monthly update owner written into the agreement.
- Dynamic bits (forms, bookings, payments): use a hosted service (form backend, Stripe/Square checkout links, Calendly-style booking) instead of writing server code. Payment details never touch your code.

### HTTPS and headers (OWASP HTTP Headers cheat sheet)
- HTTPS everywhere, redirect HTTP to HTTPS, no mixed content. Free certs via the host.
- Set these where the host allows (Cloudflare/Netlify `_headers`, etc.):
```
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), camera=(), microphone=()
Content-Security-Policy: default-src 'self'; frame-ancestors 'none'
```
  - Test CSP on a staging copy; a too-strict CSP breaks fonts, maps, analytics, embeds. Add the specific sources you actually use instead of loosening to `*`.
  - HSTS `preload` is hard to undo; OWASP warns a misconfiguration can lock out users, so start with a short `max-age` and without `preload`, and read hstspreload.org rules before submitting.
  - `frame-ancestors` supersedes `X-Frame-Options: DENY` (OWASP); set one or both to block clickjacking.
  - Do not set `X-XSS-Protection` (OWASP says omit or set 0), `Expect-CT` or HPKP; they are deprecated.
- Check the result with Mozilla Observatory (observatory.mozilla.org) or securityheaders.com. (Not fetched this session; both are well-known scanners, treat the grade as a hint, not a goal.)
- Keep third-party scripts to a minimum; each one (chat widgets, trackers, font loaders) runs with full page power. Self-host fonts and libraries where practical, and use Subresource Integrity (`integrity=` hash) on any CDN script you keep.

### Forms and spam
- Honeypot field (hidden input that bots fill) plus server-side check, then rate limit by IP at the host/CDN.
- Add a privacy-friendly CAPTCHA (Cloudflare Turnstile, hCaptcha) only if spam persists; adding it first costs real customers.
- Validate and length-limit on the server (client-side checks are cosmetic). Never build an email "To:" address or subject from form fields without stripping newlines (header injection).
- Send form mail to the client's own inbox through the form service; do not expose your inbox.
- Do not store customer data on the site if avoidable; if you must, say where it lives in the handoff doc.

### Domain, DNS, registrar
- The **domain is the identity**: whoever controls it controls email, site and password resets. The **client owns the registrant account** from day one, not the developer; the developer gets delegate/collaborator access if the registrar supports it.
- Registrar account: hardware key or authenticator 2FA, unique password, current contact email the client controls.
- Turn on **registrar/transfer lock** (EPP/"domain lock") so it cannot be transferred without the owner unlocking it, and use registry lock where offered. (Cloudflare's lock doc URL did not resolve this session; look at the registrar's own help page for the exact switch.)
- Enable auto-renew with a valid card and a renewal-reminder email to the client; expired domains get sniped.
- DNS: remove records for services no longer used (dangling CNAMEs to deleted hosting can be taken over by an attacker, "subdomain takeover"). Add SPF, DKIM and DMARC for the client's email domain so spoofed mail is rejected (rule of thumb from standard email-auth practice).
- Prefer a DNS host with 2FA and audit logs (Cloudflare).

### Giving clients access safely
- Never share your own logins or tokens. Create the client's own accounts and give them scoped roles (GitHub collaborator on one repo, host team member, CMS editor not admin).
- Use the client's own payment and analytics accounts; send access requests through their native "invite" flow.
- At handoff: transfer repo ownership or add them as owner, rotate any key you used during the build, remove your own access if the agreement says so, and give the client a one-page "where everything lives" list.
- Secrets: a client who wants to edit content gets a CMS or a Git-based editor, not a copy of the `.env` (see [[secrets-in-code-and-leak-response]]).

### Backups and recovery
- Git repo is the backup for static sites; push to the remote and keep one other copy (the client's repo or a zipped export). CMS sites: daily automated backups stored off the host, restore test once.
- Know the rollback: host "deploy previous version" button, or `git revert` + redeploy.
- If a site is defaced or shows a malware warning: take it offline (host pause), change all admin/host/registrar passwords, check DNS records, restore from clean backup, and update the plugin or dependency that was the entry point before going back up.

## Gotchas
- A green padlock only means the connection is encrypted. It says nothing about the site being safe or honest.
- Contact emails scraped from a page get spam; use a form or an obfuscated address for clients who get flooded.
- Public GitHub repos for client sites expose draft content, emails and sometimes keys; use private repos until launch, and grep for secrets first.
- Hosting-specific headers files differ (Netlify `_headers`, Cloudflare Pages `_headers`, Apache `.htaccess`); confirm the header actually appears in DevTools Network.
- Do not run a site builder plugin or "free nulled theme" from a shady source; nulled themes are a classic malware vector.

## Related
- [[account-security-and-2fa]] — locking the registrar, host and email accounts.
- [[performance-and-a11y]] — third-party script cost overlaps with the minimal-scripts rule.

## Sources
- OWASP HTTP Headers Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html, checked 2026-12-03.
- OWASP Top 10:2025, https://top10.owasp.org/2025, checked 2026-12-03.
- Mozilla Observatory, https://observatory.mozilla.org (named only; not fetched).
- Registrar lock behavior is general registrar practice; Cloudflare doc fetch returned 404 on 2026-12-03, so no vendor page cited.
