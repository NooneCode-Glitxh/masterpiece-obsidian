---
description: 'Nielsen''s 10 usability heuristics with app, game and site examples, plus further UX laws: Fitts, Jakob, peak-end, serial position, Doherty. Read when reviewing any screen or asking "why does this feel off".'
tags: [ux-foundations, heuristics]
updated: 2026-12-03
---
# UX heuristics and laws

Use the heuristics as a review checklist after a screen exists. Use the laws to explain a specific complaint. Laws covered in other notes are linked, not repeated.

## How-to / examples

### Nielsen's 10 heuristics (NN/g, published 1994, last reviewed 2024) [src]
| # | Heuristic | Example check |
|---|---|---|
| 1 | Visibility of system status | Launcher shows download progress and which game instance is running; audio plugin shows bypass state; booking form shows "Sending" then "Sent" |
| 2 | Match with the real world | Say "Book a repair", not "Submit request"; game stats in player words, not code names |
| 3 | User control and freedom | Undo on delete (toast with Undo), Esc closes any panel, Back works in a single-page site |
| 4 | Consistency and standards | Same button for the same action everywhere; Windows apps keep Ctrl+S, Ctrl+Z; logo top-left links home |
| 5 | Error prevention | Disable "Launch" until a profile is picked and say why; type-the-name confirm for wiping an instance |
| 6 | Recognition over recall | Show recent files and the current preset name; do not make users remember a hotkey they only used once |
| 7 | Flexibility and efficiency | Hotkeys and a command palette for power users, plain buttons for new users |
| 8 | Aesthetic and minimalist design | Cut rarely used info from the main view; one primary action per screen |
| 9 | Recover from errors | Plain words, name the problem, offer the fix (see [[ux-writing-and-microcopy]]) |
| 10 | Help and documentation | Help next to the control (tooltip, "?" link), not a PDF |

How to run a quick heuristic review: open the screen, walk one real task, write each violation with the heuristic number, then rank by how often users hit it times how badly it blocks them. A solo pass catches fewer problems than several reviewers; say so when you report it.

### Further laws
| Law | Plain meaning | Use |
|---|---|---|
| Fitts's law | Time to hit a target grows with distance and shrinks with size [src lawsofux.com] | Primary button large and near the thumb or cursor; screen edges and corners are easy to hit with a mouse because the cursor stops there (Windows taskbar, a docked toolbar); keep destructive buttons small and far from the common one |
| Jakob's law | Users spend most of their time on other sites, so they expect yours to work like those [src] | Cart top right, search as a magnifier, logo goes home. Spend novelty on the look, not on the controls |
| Peak-end rule | People judge an experience mostly by its peak and its end [src] | Make the last screen good: a clear "Booked, we call you by 5 pm", a satisfying victory screen, a clean uninstall |
| Serial position | First and last items in a list are remembered best [src] | Put the key nav items first and last (Home first, Contact last as a button); put the best sample track at the start or end of a set |
| Doherty threshold | Interaction under 400 ms keeps people productive [src] | Already in [[responsiveness-and-latency]] (100 ms is the target, 400 ms the limit) |

Covered elsewhere, read there: Hick and Miller and choice overload in [[attention-and-cognitive-load-limits]] (Miller's 7 is a myth for working memory; plan with about 4 chunks); grouping, proximity, hierarchy in [[gestalt-and-visual-hierarchy]]; timing thresholds in [[time-perception-and-sync-thresholds]].

### Fitts in numbers (what to build)
- Target size minimums: 24x24 CSS px is the WCAG 2.2 AA floor, 44x44 is the phone recommendation; see [[ux-accessibility-beyond-contrast]].
- Padding counts as hit area: make the whole row or card clickable, not just the text.
- Keep controls that are used together near each other; moving the mouse across a 4K screen between "Save" and "Cancel" is a Fitts cost.

### Five laws as before/after fixes (TikTok lesson, 2026-12-03)
| Law | Bad | Fixed |
|---|---|---|
| Hick | "Years of experience?" with 6 radio options (0-1, 1-2, 2-3, 3-4, 4-5, 5+) | 4 wider ranges (0-1, 1-3, 3-5, 5+) |
| Fitts | Small "Submit" button in the top corner | Full-width Submit at the bottom, where the hand already is |
| Jakob | Bottom nav with odd icons | The standard icons (home, search, saved, profile) with labels |
| Proximity | List rows with equal gaps, so the avatar and text lines do not read as one item | Tight gap inside each row, bigger gap between rows |
| Miller | One long form of identical fields | The same fields split into titled groups (Group 1, Group 2) |

## Gotchas
- Laws are summaries of lab findings, not rules. Hick's law does not mean "max 7 menu items" (see the gotcha in [[attention-and-cognitive-load-limits]]).
- Heuristics find problems; they do not prove a fix works. Pair with [[ux-testing-on-a-budget]].
- Jakob's law is not "copy everything". It says do not break conventions without a reason users will feel.
- lawsofux.com gives one-line definitions with no study numbers; do not invent numbers for Fitts, peak-end or serial position.

## Related
- [[scenarios-and-states]] — loading, empty, error, confirm states that heuristics 1, 3, 5, 9 point at
- [[software-by-type]] — conventions per app type (heuristic 4)
- [[websites-by-type]] — conventions per site type
- [[attention-and-cognitive-load-limits]] — Hick, Miller, Cowan
- [[gestalt-and-visual-hierarchy]] — grouping and hierarchy
- [[responsiveness-and-latency]] — Doherty and feel budgets
- [[ux-writing-and-microcopy]] — heuristics 2 and 9 in words
- [[ux-testing-on-a-budget]] — proving a fix

## Sources
- https://www.nngroup.com/articles/ten-usability-heuristics/ — the 10 heuristics, published 1994, reviewed 2024, checked 2026-12-03
- https://lawsofux.com/ — one-line definitions of Fitts, Jakob, Doherty, peak-end, serial position, Miller, Hick, checked 2026-12-03
- TikTok photo post by wadhah_the_uxer, "5 UX/UI Laws every designer should know", slides read 2026-12-03 (it promotes a paid ebook; not bought).
