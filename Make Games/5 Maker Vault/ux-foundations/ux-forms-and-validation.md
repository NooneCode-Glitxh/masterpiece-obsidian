---
description: 'Form design rules: field count and order, labels vs placeholders, when to validate, input types and autocomplete tokens, error recovery, and contact/booking forms for local business sites, with NN/g and Baymard numbers. Read before building any form, signup, settings input or quote request.'
tags: [ux-foundations, forms]
updated: 2026-12-03
---
# Forms and validation

A form is where a visitor turns into a customer, so every field is a cost. For a local business site the form is usually "name, phone, what you need".

## Recommendations
- Keep choices short. An RSVP "How many people are coming?" dropdown that lists every number is too long; use a few ranges instead ("1 person, 2 to 3 people, 4 to 7 people, 8 to 10 people").
- Leave out optional extras nobody needs. An extra checkbox like "I'm bringing a telescope to share" is easy to drop.
- Phone number visible and tappable next to every form on local business sites; many customers would rather call.
- Keep the form on the page that asks for it; no separate "Contact" maze.

## How-to / examples

### Field count and order
- Ask only for what you need to act. Baymard 2024 checkout study: the average checkout has 11.3 fields, while most sites need only about 8; 17 percent of users abandoned because checkout was too long or complex [src].
- One "Full name" field beat split names: 42 percent of test participants typed a full name into the first-name field at least once, vs 4 percent hesitating with a single field [src Baymard]. Same logic for "Address line 2": hide it behind a link.
- Contact form baseline for a service business: Name, Phone (or email, say which is better), What do you need (textarea), optional preferred time. Four fields.
- Order: easy and certain first (name), personal and optional last. Single column; one question per row. Group related fields (see [[gestalt-and-visual-hierarchy]]).
- Booking form: pick service, pick date/time, then contact. Show what happens next ("We confirm by text within 1 hour" only if true).
- Conversion data for forms specifically (percent change from cutting fields) was not checked; do not quote a number without a source.

### Labels, hints, placeholders
- Label above the field, always visible. Placeholder is a hint example only ("555-0123"), never the label: it disappears on typing and has weak contrast (WCAG 1.4.3 applies to placeholder text, see [[performance-and-a11y]]).
- Mark optional fields "(optional)" rather than stars on required ones when most are required.
- Put format hints before the input, not in an error afterward.
- Use a real `<label for>` tied to the input so the label is clickable and read by screen readers.

### Input types and autocomplete
```html
<input name="name"  autocomplete="name">
<input name="email" type="email" autocomplete="email" inputmode="email">
<input name="tel"   type="tel"   autocomplete="tel">
<input name="zip"   autocomplete="postal-code" inputmode="numeric">
```
- `type` picks the phone keyboard: email, tel, url, number (avoid number for zip/phone, it adds spinners and drops leading zeros; use `inputmode="numeric"`).
- Valid autocomplete tokens: name, email, tel, street-address, address-level2 (city), address-level1 (state), postal-code, username, current-password, new-password, one-time-code, cc-number [src MDN].
- Valid tokens meet WCAG 1.3.5 (identify input purpose, AA). Do not set `autocomplete="off"` broadly or invent values [src MDN].
- Do not block paste or disable the password manager.

### When to validate (NN/g, 10 guidelines) [src]
1. Validate inline when possible, after the user leaves the field, not while they are typing.
2. Show success only for complex fields (username available, password strength), not every required field.
3. Error message next to the field. A summary at the top is not enough alone.
4. Red for errors, plus an icon and text (colorblind users; see [[color-perception-and-contrast]]). Not tooltip- or hover-only.
5. Use modals sparingly for form errors.
6. Same error 3 or more times in a session: give extra help (support link) and treat it as a design flaw.
- On submit with errors: move focus to the first invalid field (or an error summary) and keep all typed values.
- Keep the submit button enabled; disabled buttons give no explanation. Show the problem instead.

### Error recovery
- Say what is needed in the field's words ("Enter a phone number like 555-0123"), see [[ux-writing-and-microcopy]].
- Accept messy input and clean it up in code: spaces, dashes, parentheses in phone numbers; trim spaces; case-insensitive email.
- After a failed send, keep the draft. After success, replace the form with a clear confirmation and next step.
- Spam: use a honeypot field or a free service (Cloudflare Turnstile, not checked this session) before a CAPTCHA that blocks real customers.

### Static-site form options (not checked this session)
- Formspree, Netlify Forms, Cloudflare Pages + Worker, or a `mailto:` fallback. Check each free tier before recommending it.

## Gotchas
- Placeholder as label, red-only errors, validation on every keystroke ("invalid email" after typing "a").
- Splitting phone into 3 boxes; making users match a format you could parse for them.
- Date pickers that fight typing; use `type="date"` or plain text with a hint.
- Required checkbox for marketing consent mixed into the contact form.
- Sending form data over anything but HTTPS; keep contact details out of public repos.

## Related
- [[ux-writing-and-microcopy]] — message wording
- [[scenarios-and-states]] — validation, success, error state table
- [[ux-accessibility-beyond-contrast]] — labels, focus, error association
- [[trust-and-credibility-signals]] — why a short, honest form converts
- [[attention-and-cognitive-load-limits]] — why fewer fields help

## Sources
- https://www.nngroup.com/articles/errors-forms-design-guidelines/ — 10 error and validation guidelines, checked 2026-12-03
- https://baymard.com/blog/checkout-flow-average-form-fields — 11.3 avg fields, 17% abandonment, single name field, checked 2026-12-03
- https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete — autocomplete tokens and WCAG 1.3.5, checked 2026-12-03
