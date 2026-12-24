# S-433: a Battle Order or scout report waits for the word in the Forge

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 80d5231 with S-431 and S-432.

## Why
Mr. Scott missed "inspection" once, said it again, and a Battle Order covered the Forge while it was still answering. He heard the help for a word he could no longer see. The card has opened the moment a wave ends since S-146, with no look at the Forge.

## What it changes
- `RuneForgePanel.tsx`: a new optional prop, `onWordBusy`. The Forge reports busy while the mic is open, while a Sound check is up, and while the word on screen has been missed and is not forged yet.
- `App.tsx`: the effect that opens a Battle Order or a scout report waits while the Forge is busy, and runs again when it is free.
- When that word is the last one of the gap, forging it starts the wave, as it always has. The order is then owed and opens at the next gap (the S-146 rule).
- Nothing else changes: which card comes, its pay, its words, the Rift Seal.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `App.tsx.edits.txt` | src/App.tsx, 4 blocks |

Do not copy `S-433.patch` or `s433.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files (`tools/studio-tests/w7l4/s433_patch.py`).
- `s433.test.mts`: 3 of 3 (the wiring).
- Browser (`s432_433_e2e.py`): a gap that comes while a word has one miss shows no card and keeps the word and its lit tile; after the word is forged the card opens; with no try under way the card opens at once. All pass at three sizes.
- Older tests on the same build: `w7l4_play.py` 39 of 39, `w7l4_words_play.py` 33 of 33 (it now finishes its missed word before it looks for the order), `s234_orders.py` (Cinder Gate) 9 of 9.
- Not tested: a real mic, a Chromebook, audio by ear.
