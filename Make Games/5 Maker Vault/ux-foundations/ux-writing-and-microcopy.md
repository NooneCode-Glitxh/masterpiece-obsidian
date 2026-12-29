---
description: 'Words inside UI: button labels, error messages that help, empty states, confirmations, tone, plain language, and number/date formats, with NN/g, Google and Microsoft style guide rules. Read when writing any label, message, tooltip or form text for an app, game menu or site.'
tags: [ux-foundations, writing, microcopy]
updated: 2026-12-03
---
# UX writing and microcopy

This note is about UI strings; run a final prose pass on any longer copy.

## Recommendations
- Keep jargon off the UI surface; write in the words a player or customer says.
- UI string literals stay ASCII-only unless the build forces UTF-8. Use "..." as three dots only where the platform needs it, and no emoji.

## How-to / examples

### Buttons and links
- Label = verb plus object: "Book a repair", "Save preset", "Delete world". NN/g: labels should say what will happen [src].
- "Get Started" and "Learn More" are vague; NN/g says generic calls to action can stall users and to write more specific ones [src].
- Link text should make sense alone, since screen readers list links ("Read the Fabric install guide", not "click here").
- Pair a destructive action with its real name and a safe Cancel; confirm dialogs list the exact object (see [[scenarios-and-states]]).
- Google style: use "select" and "clear" for checkboxes (not "check/uncheck"); do not use UI names as verbs; avoid "above/below" in help text [src].

### Error messages (NN/g: easy to notice, easy to understand, fields easy to find, fix instructions stay visible) [src]
Three parts: what happened, why if known, what to do.
| Bad | Better |
|---|---|
| Error 0x80070005 | Could not save to C:\Games. Windows blocked it. Pick another folder or run as administrator. |
| Invalid input | Enter a phone number like 555-0123 |
| Something went wrong | Could not send. Check your connection and try again. Your message is still here. |
- Never blame the user ("You entered a wrong value"). Say what is needed.
- Keep what they typed. Put the message next to the field (details in [[ux-forms-and-validation]]).
- Put the technical detail behind "Copy details" for bug reports; do not lead with it.

### Empty states, loading, success
- Empty: say what goes here and give one action ("No presets yet. Save your first one."). Pattern table in [[scenarios-and-states]].
- Loading: say what is loading ("Loading mods (12 of 40)"). Spinner alone is weak past about a second; see [[responsiveness-and-latency]].
- Success: short and specific, say what happens next ("Booked. We call you by 5 pm.").

### Plain language and tone
- Plain language is text that can be understood the first time it is read; it helps experts too [src NN/g]. Short words, active voice, front-load the point.
- Microsoft style guide: put first things first, short headings, short sentences, paragraphs of 3 to 7 lines, same sentence shape for similar items [src].
- Tone: pick one voice per product and keep it. A game can be playful; an error dialog in a banking-like app should not.  Small-business sites match the business's own voice.
- Sentence case for UI labels is the Google and Microsoft default; match one case across the product.

### Numbers, dates, units
- Write numbers with separators ("1,250"), units with a space and consistent ("512 MB", "60 fps"). Align numbers in tables right (see [[ux-data-heavy-ui]]).
- Dates: write "Dec 3, 2026" in text for US users; use ISO 2026-12-03 for logs and file names. Never "03/12/26" (ambiguous).
- Times: say the time zone for appointments ("9:00 AM MST"); some regions do not observe daylight saving, so state the zone explicitly.
- Prices: "$180", whole dollars when whole; state what is included.
- Relative time ("2 min ago") for recent items, absolute on hover.

### Voice quick rules
1. One idea per sentence.
2. Cut "please", "simply", "just", "successfully".
3. Say "you" and "we", not "the user".
4. Keep the same word for the same thing (Project vs Workspace, pick one).

## Gotchas
- Truncated labels in a translated or narrow layout; leave 30 percent extra room if translating.
- All caps buttons reduce reading speed and shout; sentence case reads calmer.
- Placeholder text used as the label (see [[ux-forms-and-validation]]).
- Error text only in red, with no words or icon (see [[color-perception-and-contrast]]).

## Related
- [[scenarios-and-states]] — state-by-state patterns
- [[ux-forms-and-validation]] — field-level messages
- [[ux-heuristics-and-laws]] — heuristics 2 and 9
- [[feel-vocabulary]] — plain words for how things read
- [[responsiveness-and-latency]] — what to say while waiting
- [[game-onboarding-and-accessibility]] — tutorial and subtitle text

## Sources
- https://www.nngroup.com/articles/ux-writing-study-guide/ — plain language, buttons, link labels, error-message links, checked 2026-12-03
- https://developers.google.com/style/ui-elements — UI element wording rules, checked 2026-12-03
- https://learn.microsoft.com/en-us/style-guide/scannable-content/ — first things first, short paragraphs, checked 2026-12-03
- The error-message before/after table is original examples, not quotes
