---
description: 'What people see, miss and get sick from: motion as the strongest attention grabber, peripheral vision, change blindness, inattentional blindness, vection and motion sickness in games and UI, flashing and reduced-motion rules. Read when adding animation, alerts, HUD changes, camera work, screen shake, or any attention-critical notification.'
tags: [perception]
updated: 2026-12-03
---
# Motion, attention and visual limits

Attention is narrow and motion hijacks it. People miss big, obvious changes when attention is elsewhere, and some motion makes them physically ill. Use this when deciding how loud, how animated and how placed anything important is. Durations and easing numbers are in [[motion-and-timing]].

## How-to / examples

### Motion is the strongest attention grabber (use it as a budget)
- Motion and flicker are among the preattentive features: a moving or flickering item among still ones pops regardless of how many distractors there are (Healey; see [[gestalt-and-visual-hierarchy]]).
- Peripheral vision is rod-dominated: poor for detail and color, good for detecting that something moved or flashed (standard result; Wikipedia's flicker-fusion article describes the rod/cone split). So an edge-of-screen alert should be a movement or brightness change, not small text.
- Budget: at most one thing per screen moves purposefully at any moment. Ambient motion (spinners, shimmer, background loops) steals attention from the actual task; keep it slow, low contrast, and off the area where reading happens.
- Auto-playing motion longer than 5 seconds needs a pause/stop/hide control (WCAG 2.2.2 Level A, [[motion-and-timing]]). A looping animation next to body text makes the text harder to read.
- Use a motion to say something: cause-effect, where did it go, what changed. Decoration-only motion is a cost.

### Change blindness: things change and nobody notices
- Change blindness is failing to notice differences between two displays; unlike inattentional blindness it relies on memory of the earlier view (Wikipedia). It happens when the change is hidden by a blink, saccade, scene cut, flash, page transition or a simultaneous distraction.
- Consequences for UI: if a value changes while the view is redrawing, loading, or while the user is looking at something else, they will miss it. A silent state change (a toggle flipping itself, a list reordering, an error text appearing off-focus) is easily missed.
- Fixes: animate the change in place so the change itself is a motion event (a short highlight fade, 300-600 ms, on the changed row; a number counting rather than swapping); keep elements in the same position when they update; use a toast or inline message near the focus point for outcomes the user must know; never move a control right before the click lands (layout shift).
- Games: HUD changes during combat flashes are missed. Pair a critical change (low health, new objective, enemy type) with two channels, motion plus sound, or position plus color (see [[multisensory-feedback-and-haptics]]).

### Inattentional blindness: attention is a spotlight
- In the Simons and Chabris (1999) gorilla study, about 50% of subjects in most groups did not report the gorilla while counting passes; 228 people took part, 194 who counted correctly were analyzed (Wikipedia summary of the study). Looking at a thing is not seeing it.
- The same article notes simulator work finding that head-up displays in aviation may contribute to runway incursions: the information is in the line of sight but not attended.
- Consequences: a task-focused user will not see a banner, a tip, a new button or a cookie notice placed away from where they work, however big it is. Important state must be at or near the focus point (the field being edited, the cursor, the crosshair area) or interrupt (modal, sound).
- Games: tutorials that show a prompt at a screen edge while the player fights are missed; put prompts near the action, time them when the player is idle, and repeat until performed. See [[game-onboarding-and-accessibility]].
- UI critical errors: inline at the field plus a summary; silence from a toast far from the cursor is a bug.
- Corollary for audits and playtests: "it was on screen" is not evidence a player saw it. Watch where the eyes/cursor are.

### Motion sickness, vection and self-motion in games and UI
- Vection: peripheral motion, without enough other cues, is interpreted as your own movement (Wikipedia). Large moving backgrounds at the edges of the view (parallax, scrolling, wide-FOV movement) can induce a feeling of moving.
- Sensory-conflict account: sickness arises when the visual, vestibular and proprioceptive channels disagree; games and VR create this when the eyes see motion the body does not feel (Wikipedia, Motion sickness). Cited contributors: lag (screen updates behind head motion), rotation, camera shake, zoom, and removed fixed reference points. A stable horizon or fixed reference (a crosshair, cockpit or nose) helps; the horizon reference result cited there concerned seasickness, so treat the game benefit as likely, not proven.
- Scale of the problem in one dataset: a 1995 US Army Research Institute report of 742 flight-simulator exposures found about half of pilots (334) reported aftereffects, 34% recovering within an hour, 6% lasting over four hours, 4% over six hours.
- Design rules (rule of thumb from game accessibility practice; not individually sourced here): offer an FOV slider, a head-bob/camera-shake toggle, a motion blur toggle, a fixed crosshair/reference option, snap vs smooth turning (VR), and control over camera acceleration; never lock camera sway on; avoid forced spinning and big auto camera moves; keep frame time steady (a stutter in a first-person view is a conflict source).
- UI/web: large parallax, zoom-in page transitions, auto-scrolling, spinning and background video loops are the usual vestibular triggers (MDN, via [[motion-and-timing]]). Replace, do not delete: swap for a fade.
- Check on the target device at normal viewing distance, not only on your own monitor, since the field of view the motion occupies drives how strong it is.

### Flashing and reduced motion (rules)
- Never flash more than 3 times in any one second (WCAG 2.3.1, Level A). Large saturated red flashes and high-contrast stripes or patterns are the dangerous classes. Games need a flash/strobe off setting in the accessibility menu.
- Honor `prefers-reduced-motion` (CSS), the OS "show animations" setting (Windows) and ship an in-app toggle (see [[motion-and-timing]]).
- Screen shake, hit-flash, damage vignette: ship them intensity-scaled with a slider and an off switch; users disagree wildly on "juice" tolerance.

### Applied examples
- **Desktop app:** a save/sync status change is a change-blindness risk. Animate the indicator once (icon swap with a short fade), put it in a consistent spot, and show a persistent state, not only a transient toast.
- **Website:** a sticky banner that animates in at the top while the user reads further down will be missed (inattentional blindness); place important info in the flow of the content they are reading, near the call to action.
- **Game HUD:** low-health feedback: screen-edge vignette pulse (peripheral motion) plus a heartbeat sound plus a number, each independently enough.
- **Audio plugin UI:** meter and gain-reduction movement is useful motion (it is the signal); decorative animation in a mixing UI competes with listening. Keep idle motion near zero.
- **Video / art:** a viewer's eye follows motion and faces; put the intended subject in motion or lit/high-contrast and keep competing motion out of the frame edges.

## Gotchas
- Seeing a thing on screen in a screenshot does not mean a user noticed it live; test with real people and eye/cursor tracking where it matters.
- The gorilla result is "about half missed it" under a demanding counting task; do not claim a percentage for your UI.
- Reduced-motion fallback is not "no feedback"; keep color and position cues.
- Motion sickness is individual; a single "comfort" test by the dev, who is adapted to the build, underestimates the problem.
- Attention-grabbing motion is also annoying when frequent; critical alerts lose their power if every notification animates.

## Related
- [[gestalt-and-visual-hierarchy]] — what pops preattentively
- [[motion-and-timing]] — durations, easing, reduced motion implementation
- [[game-onboarding-and-accessibility]] — accessibility options, tutorials
- [[game-menus-and-hud]] — where to put HUD info
- [[multisensory-feedback-and-haptics]] — redundant cues so a miss in one channel is caught by another

## Sources
- Wikipedia, Inattentional blindness (Simons and Chabris, HUD note): https://en.wikipedia.org/wiki/Inattentional_blindness (checked 2026-12-03)
- Wikipedia, Vection: https://en.wikipedia.org/wiki/Vection (checked 2026-12-03)
- Wikipedia, Motion sickness (sensory conflict, simulator data): https://en.wikipedia.org/wiki/Motion_sickness (checked 2026-12-03)
- Healey, Perception in Visualization: https://www.csc2.ncsu.edu/faculty/healey/PP/ (checked 2026-12-03)
- WCAG 2.3.1 and 2.2.2 as recorded in [[motion-and-timing]]
- Primary work named, not opened: Simons and Chabris 1999 (Perception, "Gorillas in our midst"); Rensink on change blindness
