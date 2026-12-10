# S-148: the crystal limit (1,000)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at c5b1b93. Nothing was pushed to the Studio.

## Why
Mr. Scott's decision (Dec 10). In c5b1b93 a student can pause before Wave 1 and read without limit: paused reading pays crystals, fills locks (+100 each) and charges hero powers, and only one wave can be earned ahead. The limit stops a stockpile.

## Rules (Mr. Scott)
1. At 1,000 crystals or more the whole Rune Forge closes, mic and tap both, and reopens as soon as the student drops below 1,000.
2. In the Forge's place a large message, tappable to hear: "Crystals full! Build or upgrade to earn more." (AI Studio builds the card.)
3. Rewards always pay in full: a lock bonus at 950 lands at 1,050. No clamping.
4. If nothing is left to buy (every spot built and fully upgraded), the Forge stays open and words pay no crystals, so locks can still fill and the Final Wave can still come.
5. The same paused or unpaused.
Known and accepted for now: a paused student can still read to 1,000, spend, and repeat.

## Claude's details
- A word already being read when the limit is crossed (for example a kill lands during a mic read) finishes and pays in full (rule 3).
- "Nothing left to buy": every defender on the field is at Level 3 with a specialty (or both specialties locked), and no defender of this level can be placed (its field limit is reached, or no free spot: an empty pad on pad levels, a valid spot on a 20-unit grid on open-ground levels). The engine keeps the answer until a defender is built, upgraded or sold.
- With nothing left to buy, the Mega Forge still fires its blast (not crystals); only the crystal pay is 0. A small line under the Forge says so (AI Studio places it): "Nothing left to buy. Words still fill your locks."
- Battle orders are not part of the Forge and are not changed (3 a battle, between waves).
- The Balance Lab follows the limit too (sim.ts edits), so the Lab and the game agree.

## Files
- `crystalLimit.ts`: new, copy whole to `src/lib/crystalLimit.ts`.
- `App.tsx.edits.txt`: 5 edits (import, a ref, the pay gate, the state on every render, the Forge's disabled switch).
- `CanvasBattleEngine.ts.edits.txt`: 1 edit (`hasAnythingToBuy`, cached).
- `sim.ts.edits.txt`: 4 edits (the Lab closes the Forge at the limit).

## Tests (scratch copy of c5b1b93)
- Every FIND found once; lint and build pass.
- 9 of 9 unit checks on `crystalLimit.ts`.
- `tools/studio-tests/s148_limit.py`: 24 of 24 at 1366 x 768 and 24 of 24 at 1093 x 614, on W2-L5 (pads, starts at 440) and W3-L5 (open ground): Forge works under 1,000; SAY IT, the tap choices and Forge are off at 1,000 and at 1,050, paused or not; on again at 999 and 990; a word finishing while full pays 18 in full; with nothing to buy the Forge stays on and a word pays 0; under the limit a word pays as before; the buy check takes 2 to 10 ms once, then nothing (cached); console clean. On the synced build run it with `SYNCED=1` to check the card as well.
- Balance Lab, every built level and difficulty (`tools/power-plan/step7/peak.mts`, `peak_all.sh`, one Lab seed, 200 random plans plus the good and best plans, `results_peak_target.txt`):
  - Normal, Hard and Expert: no plan reaches 1,000 on any level. Highest: 863 (W1-L4 Hard, one random plan); levels that start at 440: 732 (W1-L5 Hard), 713 (W2-L5 Easy); levels that start at 520: 765 (W3-L4 Easy).
  - Easy: the robot's best plan passes 1,000 on W1-L1 (1,439), W1-L2 (1,271), W1-L3 (1,203) and W3-L4 (1,185); one random plan in 200 on W1-L2 (1,026) and W1-L3 (1,051). These are plans strong enough to win while barely spending, and the crystals come late, from kills and wave bonuses. With the limit on, no plan was ever stopped from reading, and the four cells' Lab numbers are identical (random-plan wins, good and best plan wins and Anchor).
  - Stormspire Keep at its draft health: highest 646.
- The Lab's reading model reads a wave's words in one block before it buys, so its peaks are a worst case; a student who spends as they go holds less.

## Not tested
- A real student on a Chromebook, the mic, the look of the card (AI Studio's).
