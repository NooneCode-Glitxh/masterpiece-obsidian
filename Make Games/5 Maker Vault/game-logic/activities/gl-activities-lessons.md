---
description: 'What goes wrong inside the games-within-the-game (card tables, duels, rounds), and defaults that avoid it: AI slower than human pattern recognition, rules that end a hand at once, tables with no exit, rounds that end by any path, whole-game simulations, card piles, feedback on every action.'
tags: [lessons, game-logic, activities, minigames, card-games, playtest]
updated: 2026-12-03
---
# Activities lessons

What goes wrong inside the games-within-the-game, and defaults that avoid it.

## Check every time
- **A reflex opponent is slower than human pattern recognition, not just reaction time, and every rule the player can lose to is visible.** Symptom: a slap-style card game is nearly impossible because the AI instantly takes the pile. Cause: the AI reacted after a flat short delay, against a human's longer time to recognise a pattern; the pile showed only its top card while the rules depend on more; some rules were ones the player could not see and could only lose to. Fix: a reaction floor on every AI slap, read time scaled by pattern difficulty, matching cards highlighted, enough of the pile shown, a generous slap window, and the margin reported to the player. Check: a rules probe asserts harder patterns read slower and no AI slap lands inside the tell window.
- **Follow the real game's rules for ending a hand; settle the moment the outcome is decided.** Symptom: on a player natural the dealer still drew cards, blocking input for many seconds. Fix: the draw function returns false on a natural on either side or a bust. Check: a probe stacks the deck for naturals; reverting the line fails it.
- **Every state of a table has a way out, even with the exit key removed.** With a leave button removed, a bankroll under the minimum at settle time becomes a locked room. Fix: going broke ends the session through the one session-end branch. Check: a probe per table that goes broke mid-hand.
- **A round ends the moment its win condition is true, by any path.** A tag round with no survivors ran its full timer because the check lived in only one callback (see [[roblox-lessons]]). A party game must never stall: a disconnect auto-skips the turn. Check: a run where the condition becomes true through an unusual path (roster of 1, disconnect).
- **Test whole games, not single turns.** In a board-game party game an exact-landing rule meant nobody bought the key reward in a full game; only a full multi-round simulation showed it (see [[gl-economy-lessons]]). Check: headless full-game sims to game over with invariants (coins never negative, one winner, turn order).
- **Every group of cards on a table is a registered pile.** In a slap card game, each time the pile grew past the fan size its first card was dealt again from the deck, with the dealer's deal reaction. Fix: a pile call slides a card silently between piles. Check: a test that the pile growing past the fan slides its first card to the bottom.
- **Who owns which cards is obvious at a glance.** Fix: each side's cards face their owner on that side, plus a small preview strip. A card told to flip mid-flight must redirect, not queue a second flight (that froze it in the air).
- **Table readouts and sounds wait for the card to land.** Symptom: sound effects go off when nothing is on the table, and the UI does not line up with in-game timing. Fix: one frame clock for deals and flips, sounds in the landing callback, totals and verbs wait until the stage stops; presses while cards fly get a denied cue.
- **Every action in a duel gives feedback the player can read.** Symptom: the opponents look cool but it does not feel like a game; the dealer is a statue. Fix: hit-stop, a short shake only on a lost hand or knockout, flying chips, health draining, a sound on every action, an intro, a knockout beat, opponent reactions. Check: a feel probe fails with the feel function removed.
- **Gameplay beat timers pause with the game.** A knockout beat ran out behind the pause menu and the reward screen came up behind it (details in [[gl-system-and-core-lessons]]).

## Recommendations
- Apply rule changes to every table, so all games stay consistent.
- Simple mechanics that are easy to understand and replayable beat complicated ones; do not over-complicate or over-simplify.
- Offer new systems as a numbered list of ideas first, then implement what gets picked.
- Blackjack: drop DOUBLE and LEAVE if sessions play a set number of rounds; a two-card 21 made with bonuses can count as a natural and pay 3:2.
- Slap games: count the dealer's play when the hand lets go, and land the dealer's slap on the pile.
- Poker: let the dealer play brave and bluff sometimes; a dealer that folds too often is boring.
- Stress systems: a win resets the losing streak, never the number; stress has no ceiling; resistance works on the way in, not as a threshold.
- Floors: no going home between floors; optional rule modifiers are opt-in, not punished by default on a first run.
- Keep the carried bag small: a heal item plus a few special items, and no two of the same gear.

## Related
- [[gl-activities-design]] — minigame and loop design this note adds failures to
- [[gl-activities-by-engine]] — engine recipes for minigames
- [[gl-npc-lessons]] — dealers as characters: hands, reactions, pace
- [[gl-economy-lessons]] — stakes, payouts and balance behind the tables
- [[genre-casino-gambling-themed]] — casino genre rules
- [[genre-deckbuilder-card-roguelike]] — the Balatro reference
- [[game-feel]] — hit-stop, shake and feedback vocabulary
