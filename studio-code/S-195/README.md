# S-195: Easy lock rule and Forge word focus

Written and tested by Claude on Studio commit 95f5103 (S-193 and S-194 synced), December 13, 2026.
Decision record: docs/DESIGN.md 5.1 ("Lock rule and level length on Easy and Normal").

## What changes for students

| Difficulty | Lock rule | Words from open locks | Missed word comes back |
|---|---|---|---|
| Easy | 5 right in the last 7 first tries (about 70%) | 85%, from the first word, leaning to the lock with the most recent misses | yes, 3 words later (at most twice per word per battle) |
| Normal | the level's own rule (unchanged) | 75%, from the first word, leaning to misses | yes, same as Easy |
| Hard, Expert | unchanged | unchanged (75%, only after a lock has closed) | unchanged (old practice queue) |

- Locks still count only reads that are right on the first try with no help. A comeback read counts like any read.
- Easy never asks for more than the level's own rule (all 20 levels today ask more, so all use 5 of 7 on Easy).
- No cutoff and no timer: a student with a lock still open keeps playing (Mr. Scott, Dec 13).
- The progress record and the teacher view keep the 90% mastery numbers (`computeThenAndNow` is not touched).
- The lock counters on the battle screen read x/5 on Easy (they read the rule from the same place).
- The Lab robot uses the same rules (src/lib/lockRule.ts is shared), so the robot version moves to v3.0.

## Files

| File | What |
|---|---|
| `lockRule.ts` | New file, copy whole to `src/lib/lockRule.ts` |
| `App.tsx.edits.txt` | 10 edits: the lock rule comes from `lockRuleFor(level, difficulty)` in the four places that read `mastery`, and the Forge gets `lockMisses` |
| `RuneForgePanel.tsx.edits.txt` | 10 edits: comeback queue, focus from `focusCandidates` |
| `sim.ts.edits.txt` | 8 edits: the Lab mirrors the same picking, comeback and lock rule |
| `labTypes.ts.edits.txt` | 1 edit: robot v3.0 |
| `S-195.patch` | The same change as one git patch (for Claude's checks) |
| `s195.test.mts` | Claude's unit test (129 checks); `LENGTH=1` adds the word count table |

## Tests (Studio 95f5103 plus S-195)

- `npm run lint`, `npm run build`: pass. The edits rebuild the tested files byte for byte.
- `s195.test.mts`: 129 of 129. Lock rule on every level and difficulty; Hard and Expert pick exactly the same words with the same random calls as before on all 20 levels; Easy and Normal focus from the first word at the set share and lean to the lock with misses; the comeback queue returns a word after 3 others and stops after two returns.
- `s189.test.mts` (S-189): 63 of 63.
- Browser (`tools/studio-tests/s195_play.py`, Furnace Core, Tap only, 1366 x 768 and 1093 x 614): 12 of 12. Easy lock counters read x/5, Normal x/6; a missed word came back as the 4th word after it at both sizes; the next words leaned to the missed lock; no console errors.
- Lab (`tools/difficulty/score.mts`, same seeds):

| Cell | Before (v2.9) | After (v3.0) |
|---|---|---|
| Furnace Core Expert 0.22 | 8%, best 95 / 57, seeds 7,1,15,3,7,7,19,3 | identical, seed by seed |
| Furnace Core Normal 0.27 | 55%, random 18%, best 95 / 91 | 52%, random 17%, best 100 / 90 (inside the noise) |
| Furnace Core Easy 0.18 | 67%, random 43%, best 100 / 97 | 68%, random 67%, best 100 / 100 |
| Mirror Shoals Easy 0.22 | 67%, random 40%, best 95 / 99 | 71%, random 46%, best 100 / 100 |

## Words to close every lock on Easy (flat reader, real word lists, 400 runs, median / 90th)

| Level (locks, rule now) | Today 50% | Today 60% | S-195 50% | S-195 60% | S-195 70% |
|---|---|---|---|---|---|
| Thornwood Edge (2, 9/10) | 400+ | 132/318 | 32/74 | 23/37 | 17/27 |
| Sunless Ruins (5, 5/6) | 143/248 | 78/127 | 93/145 | 60/84 | 46/59 |
| The Furnace Core (5, 6/7) | 258/400 | 131/201 | 91/146 | 60/84 | 46/58 |
| Mistveil Gorge (4, 9/10) | 400+ | 328/400 | 73/117 | 49/73 | 37/48 |
| The Mirror Shoals (4, 9/10) | 400+ | 327/400 | 75/116 | 49/70 | 37/49 |
| Barnacle Wreck (3, 9/10) | 400+ | 298/400 | 55/97 | 36/56 | 28/37 |

All 20 levels are in the `LENGTH=1` output. Worst level for a 60% reader: 60 words median, 84 at the 90th percentile.

Time: at about 9 seconds a word (read, feedback, the odd rule card), 15 minutes is about 100 words. The level's minimum waves (5 to 7, about 7 words each) already take 35 to 50 words. So a reader at 6 in 10 right finishes an Easy level in about 8 to 13 minutes, and a reader at 5 in 10 usually does (median under 100 words). A reader at 4 in 10 keeps practicing the open sound past 15 minutes; that student needs teaching on the sound, and the teacher view shows it.
