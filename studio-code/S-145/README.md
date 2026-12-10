# S-145: The Silver Crown waves and health

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e7e0fa2 plus S-144. Nothing was pushed to the Studio.

**Rechecked on the traced road (Dec 10, Test 75, Studio 4a2a72c with these edits applied).** The first numbers were set on the road Claude sketched in the brief. On AI Studio's traced road (coverage 0.99, sketch 0.95) Easy, Normal and Expert stay within 0.01 of their targets; Hard played easier, so it moved from 0.27 to 0.275. Ready to run.

## What it does
- W3-L5 gets its own seven waves (the brief's draft `waves_v2.json`, Mr. Scott kept the Wave 7 hawk finale on Dec 9). Fliers are 49% of creature health: Wave 2 ends with one Storm Hawk scout, Wave 3 brings the first flock of 6 and ends with one Ice Gargoyle, Waves 4 to 6 have flocks of 8 to 9 and 2 to 4 Gargoyles, Wave 7 ends with a flock of 10 Storm Hawks.
- W3-L5 health: Easy 0.235, Normal 0.41, Hard 0.275, Expert 0.265.
- W3-L6 (Stormspire Keep) copies W3-L5, so it now pins `waves: W3_LEVEL3.waves` and keeps exactly what it plays today.

## Files
- `level1.ts.edits.txt`: 2 edits in src/data/level1.ts. The FIND texts avoid the lines S-143 adds right after `...W3_LEVEL4,` and `...W3_LEVEL5,`, and the S-144 edits.

## Tests on the traced road (Dec 10, Studio 4a2a72c plus these edits)
- The edits apply to the synced level1.ts (every FIND found once); lint passes; `waves145.test.ts` spawns all seven waves as planned.
- Robot, Lab seeds 101 to 404 (4 seeds), Mistveil Gorge targets in brackets:

| | Health | Random plans win (Mistveil) | First-try score (Mistveil) | Typical plan win / Anchor | Best plan win / Anchor |
|---|---|---|---|---|---|
| Easy | 0.235 | 79 (74) | 1.77 (1.728) | 100 / 96 | 100 / 100 |
| Normal | 0.41 | 42 (39) | 1.26 (1.277) | 90 / 79 | 100 / 96 |
| Hard | 0.275 | 14 (11) | 0.853 (0.838) | 85 / 59 | 100 / 91 |
| Expert | 0.265 | 11 (7) | 0.944 (0.953) | 95 / 71 | 100 / 94 |

  Neighbors tried: Easy 0.245 (1.665), Normal 0.42 (1.15) and 0.43 (1.239), Hard 0.27 (0.924), 0.28 (0.62), 0.29 to 0.31 (0.50 to 0.31), Expert 0.275 (0.772).
- Rule 3, Hard at 0.275, 16 seeds: without the Archer (control) typical plan wins 79.5; without the Rail 74 (gap 5.5, pass). Hard at 0.27, 8 seeds: without the Flak 83 against control 80 (pass). Expert at 0.265, 4 seeds: best plan wins 100 without the Flak (Anchor 97) and 100 without the Rail (Anchor 97), pass. An 8-seed no-Rail run at 0.27 read 57; the 16-seed run shows that was seed noise.
- Raw results: `tools/power-plan/step6/s145/results/` (scan3*, rule3_traced, r3_*).

## Earlier tests (scratch copy, sketched road)
- Lint and build pass, also on e7e0fa2 with a stand-in S-143 change plus S-144 plus S-145.
- Every level except W3-L5 deep-equals e7e0fa2 apart from S-144's defender lists (W3-L6 waves and balance unchanged). W3-L5 fliers carry 0.49 of creature health.
- `waves145.test.ts` (real engine, Normal): all seven waves spawn; Storm Hawk first in Wave 2 (one), Ice Gargoyle first in Wave 3 (one), Wave 7 ends with the hawks.
- Robot, Lab seeds 101 to 404 (4 seeds), against Mistveil Gorge at today's health (the level Mr. Scott said feels good on Expert):

| | Health | Random plans win (Mistveil) | First-try score (Mistveil) | Typical plan win / Anchor | Best plan win / Anchor |
|---|---|---|---|---|---|
| Easy | 0.235 | 75 (74) | 1.685 (1.728) | 100 / 87 | 95 / 95 |
| Normal | 0.41 | 36 (39) | 1.255 (1.277) | 100 / 79 | 95 / 90 |
| Hard | 0.27 | 13 (11) | 0.808 (0.838) | 80 / 55 | 95 / 81 |
| Expert | 0.265 | 9 (7) | 0.947 (0.953) | 100 / 72 | 100 / 95 |

  Expert moved from the brief's 0.275 to 0.265: with S-144's code (Seeker Flak hits one flier, the robot knows the Flak is a splash cannon) 0.275 scored 0.774, harder than Mistveil (best plan Anchor 77).
- Rule 3 (no tower carries the level). Hard at 0.27, 8 seeds: without the Archer (control) typical plan 80 / 47; without the Flak 85 / 58; without the Rail 83 / 52. No drop, pass. Expert at 0.265, 4 seeds: best plan wins 100 without the Flak (Anchor 97) and 100 without the Rail (Anchor 81), pass. The Flak is in the best plans at 4 to 10% of damage. Tesla still does about half the damage (watch item from the brief).
- Raw results: `tools/power-plan/step6/s145/results/` (scan1 2 seeds, scan2 4 seeds, rule3).

## Not tested
- Audio, mic and a Chromebook. A full human play of the new waves.
