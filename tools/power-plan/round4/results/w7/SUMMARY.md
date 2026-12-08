# Round 4, World 7 (helper run, Studio 897dc1a)

Branch `claude/round4-w7`. Run by Mr. Scott's session. Raw files are in this folder (`w7_r<factor>.jsonl` and `.log`, `w7_recheck_r*`, `w7_times.txt`).

One note on the run: the container restarted during the x0.8 factor. The unfinished x0.8 output is kept as `w7_r0.8.partial.*` and is not used. x0.8 was rerun from the start and finished clean.

## Short answer

- **x0.85 is the first factor where every World 7 Hard cell passes the no-Rail check** (largest no-Rail gap at x0.85 is 6, the fail line is 15). x1.0 fails W7-L2 (62 without Rail against 82, gap 20). x0.9 fails W7-L5 (75 against 100, gap 25). x0.8 also passes.
- **Health change at x0.85 against x1.0:** L1 0%, L2 -8%, L3 +6%, L4 -7%, L5 -10% (Hard). Expert: L1 +3%, L2 +2%, L3 -1%, L4 0%, L5 +9%.
- **Caution on what that means.** The Rail does almost nothing in World 7. In the tune runs its share of damage is 0 to 8% in every cell, and 0% in W7-L5 Hard at three of four factors. The two Rail failures (x1.0 L2, x0.9 L5) happen where the Rail did 4.5% and 0% of the damage, so they look like seed noise in the no-Rail check, not a Rail effect. The health changes track the same noise (L3 goes up, L5 at x0.8 barely moves). A Rail cut does not look like the lever for World 7.
- **Other towers fail Hard cells at every factor** (see below). These are the real World 7 problem.

## summarize.py tables

### x1.0
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w7-l1 expert    0.404 100/76      77   green |         100        100        100        100 | ok
w7-l2 expert    0.519  96/77    75.5   green |         100        100        100        100 | ok
w7-l3 expert    0.535  91/72      74   green |         100        100        100        100 | ok
w7-l4 expert    0.263 100/70    72.5   green |         100        100        100        100 | ok
w7-l5 expert    0.253  96/78      71  yellow |         100        100        100        100 | ok
w7-l1 hard      0.423  98/82      83   green |          75         98         98         90 | FAIL no_newest -15
w7-l2 hard      0.568  94/79    81.5   green |          85         62         85         82 | FAIL no_rail -20
w7-l3 hard      0.529  96/86      80  yellow |          92         90         85         95 | ok
w7-l4 hard      0.243 100/79    78.5   green |          98        100        100         82 | ok
w7-l5 hard      0.288  92/77      77   green |          82         90         82         80 | ok
```

### x0.9
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w7-l1 expert    0.431  98/77      77   green |         100        100        100        100 | ok
w7-l2 expert     0.53  95/79    75.5   green |         100        100        100        100 | ok
w7-l3 expert    0.529  91/76      74   green |         100        100        100        100 | ok
w7-l4 expert    0.263 100/73    72.5   green |         100        100        100        100 | ok
w7-l5 expert    0.276  94/69      71   green |         100        100        100        100 | ok
w7-l1 hard      0.423  98/82      83   green |          72         98         98         98 | FAIL no_newest -26
w7-l2 hard      0.559  95/80    81.5   green |          85         82        100         85 | ok
w7-l3 hard      0.559  98/86      80  yellow |          77         92         80         95 | FAIL no_newest -18, no_flame -15
w7-l4 hard      0.225 100/76    78.5   green |         100         92        100         95 | ok
w7-l5 hard      0.266  94/85      77  yellow |         100         75         80        100 | FAIL no_rail -25, no_flame -20
```

### x0.85
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w7-l1 expert    0.418  99/75      77   green |         100        100        100        100 | ok
w7-l2 expert    0.531  98/77    75.5   green |         100        100        100        100 | ok
w7-l3 expert    0.529  91/76      74   green |         100        100        100        100 | ok
w7-l4 expert    0.263 100/72    72.5   green |         100        100        100        100 | ok
w7-l5 expert    0.276  95/73      71   green |         100        100        100        100 | ok
w7-l1 hard      0.423 100/82      83   green |          62         98         98         92 | FAIL no_newest -30
w7-l2 hard      0.525  96/85    81.5   green |          95        100         95         88 | ok
w7-l3 hard      0.559  98/86      80  yellow |          77         92         78         95 | FAIL no_newest -18, no_flame -17
w7-l4 hard      0.225  98/76    78.5   green |          95         92        100         98 | ok
w7-l5 hard      0.259  90/85      77  yellow |          95         98         80         98 | FAIL no_flame -18
```

### x0.8
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w7-l1 expert    0.418  98/78      77   green |         100        100        100        100 | ok
w7-l2 expert    0.534  95/74    75.5   green |         100        100        100        100 | ok
w7-l3 expert    0.537  91/68      74  yellow |         100        100        100        100 | ok
w7-l4 expert    0.263  99/70    72.5   green |         100        100        100        100 | ok
w7-l5 expert    0.266  95/80      71  yellow |         100        100        100        100 | ok
w7-l1 hard      0.423  94/85      83   green |          80         98        100         95 | FAIL no_newest -15
w7-l2 hard      0.519  98/79    81.5   green |          82        100         90        100 | FAIL no_newest -18
w7-l3 hard      0.557  98/84      80   green |          60         92         75         98 | FAIL no_newest -38, no_flame -23
w7-l4 hard      0.222  99/77    78.5   green |          88        100        100        100 | ok
w7-l5 hard      0.285  91/78      77   green |          78         62         98         72 | ok
```

## Per cell

Columns: cell, factor, tuned health, health change against x1.0, Rail share of damage in the tune run, then for Hard the no-Rail score against control and the gap (fails at 15 or more), for Expert the best score without Rail (fails under 60).

| cell | factor | health | change | Rail share | no-Rail check |
|---|---|---|---|---|---|
| w7-l1 hard | x1.0 | 0.423 | +0% | 6.5% | 98 vs 90, gap -8 |
| w7-l1 hard | x0.9 | 0.423 | +0% | 8.4% | 98 vs 98, gap 0 |
| w7-l1 hard | x0.85 | 0.423 | +0% | 3.5% | 98 vs 92, gap -5 |
| w7-l1 hard | x0.8 | 0.423 | +0% | 5.2% | 98 vs 95, gap -2 |
| w7-l2 hard | x1.0 | 0.568 | +0% | 4.5% | 62 vs 82, gap 20 |
| w7-l2 hard | x0.9 | 0.559 | -2% | 1.9% | 82 vs 85, gap 2 |
| w7-l2 hard | x0.85 | 0.525 | -8% | 0% | 100 vs 88, gap -12 |
| w7-l2 hard | x0.8 | 0.519 | -9% | 0.7% | 100 vs 100, gap 0 |
| w7-l3 hard | x1.0 | 0.529 | +0% | 0.7% | 90 vs 95, gap 5 |
| w7-l3 hard | x0.9 | 0.559 | +6% | 0% | 92 vs 95, gap 2 |
| w7-l3 hard | x0.85 | 0.559 | +6% | 0% | 92 vs 95, gap 2 |
| w7-l3 hard | x0.8 | 0.557 | +5% | 0% | 92 vs 98, gap 5 |
| w7-l4 hard | x1.0 | 0.243 | +0% | 0% | 100 vs 82, gap -18 |
| w7-l4 hard | x0.9 | 0.225 | -7% | 0.4% | 92 vs 95, gap 2 |
| w7-l4 hard | x0.85 | 0.225 | -7% | 0% | 92 vs 98, gap 5 |
| w7-l4 hard | x0.8 | 0.222 | -9% | 3.6% | 100 vs 100, gap 0 |
| w7-l5 hard | x1.0 | 0.288 | +0% | 0% | 90 vs 80, gap -10 |
| w7-l5 hard | x0.9 | 0.266 | -8% | 0% | 75 vs 100, gap 25 |
| w7-l5 hard | x0.85 | 0.259 | -10% | 0% | 98 vs 98, gap 0 |
| w7-l5 hard | x0.8 | 0.285 | -1% | 0% | 62 vs 72, gap 10 |
| w7-l1 expert | x1.0 | 0.404 | +0% | 2.4% | best without Rail 100 |
| w7-l1 expert | x0.9 | 0.431 | +7% | 4% | best without Rail 92 |
| w7-l1 expert | x0.85 | 0.418 | +3% | 0% | best without Rail 100 |
| w7-l1 expert | x0.8 | 0.418 | +3% | 2.4% | best without Rail 100 |
| w7-l2 expert | x1.0 | 0.519 | +0% | 4% | best without Rail 98 |
| w7-l2 expert | x0.9 | 0.53 | +2% | 0% | best without Rail 92 |
| w7-l2 expert | x0.85 | 0.531 | +2% | 0% | best without Rail 82 |
| w7-l2 expert | x0.8 | 0.534 | +3% | 0% | best without Rail 92 |
| w7-l3 expert | x1.0 | 0.535 | +0% | 0% | best without Rail 78 |
| w7-l3 expert | x0.9 | 0.529 | -1% | 0% | best without Rail 82 |
| w7-l3 expert | x0.85 | 0.529 | -1% | 0% | best without Rail 82 |
| w7-l3 expert | x0.8 | 0.537 | +0% | 0% | best without Rail 92 |
| w7-l4 expert | x1.0 | 0.263 | +0% | 0% | best without Rail 90 |
| w7-l4 expert | x0.9 | 0.263 | +0% | 0% | best without Rail 90 |
| w7-l4 expert | x0.85 | 0.263 | +0% | 0% | best without Rail 90 |
| w7-l4 expert | x0.8 | 0.263 | +0% | 0% | best without Rail 90 |
| w7-l5 expert | x1.0 | 0.253 | +0% | 0% | best without Rail 98 |
| w7-l5 expert | x0.9 | 0.276 | +9% | 0% | best without Rail 85 |
| w7-l5 expert | x0.85 | 0.276 | +9% | 0% | best without Rail 85 |
| w7-l5 expert | x0.8 | 0.266 | +5% | 0% | best without Rail 88 |

## Other towers (not the Rail)

Hard cells that fail for the newest tower (no_newest) or the Flamethrower (no_flame), from the main run:

| factor | failing cells |
|---|---|
| x1.0 | L1 no_newest -15 |
| x0.9 | L1 no_newest -26; L3 no_newest -18, no_flame -15; L5 no_flame -20 (and no_rail -25) |
| x0.85 | L1 no_newest -30; L3 no_newest -18, no_flame -17; L5 no_flame -18 |
| x0.8 | L1 no_newest -15; L2 no_newest -18; L3 no_newest -38, no_flame -23 |

W7-L1 Hard is the steady one: without the newest tower it loses 15 to 30 points at every factor, so it does not depend on the Rail factor.

## 16-seed rechecks (8 new seeds: 909, 1111, 1313, 1515, 1717, 1919, 2121, 2323)

Near-line cells (gap 15 to 20), run at the tuned health with no_newest, no_flame and control. W7-L3 has the same tuned health (0.559) at x0.9 and x0.85, so its recheck is one run and counts for both.

| cell | check | first 8 seeds | new 8 seeds | 16-seed average | control (16 seeds) | gap |
|---|---|---|---|---|---|---|
| W7-L3 Hard x0.9 and x0.85 | no_newest | 77 | 72 | 74.5 | 84 (95 and 73) | 9.5, pass |
| W7-L3 Hard x0.9 and x0.85 | no_flame | 80 (x0.9), 78 (x0.85) | 72 | 76 and 75 | 84 | 8 to 9, pass |
| W7-L5 Hard x0.85 | no_flame | 80 | 95 | 87.5 | 95 (98 and 92) | 7.5, pass |

On 16 seeds all three near-line cells drop under the fail line of 15. The new seeds gave much lower control scores for W7-L3 (73 against 95), which shows how noisy 8 seeds are for this level.

## W7-L4

- **Rail on Hard:** the no-Rail check passes at every factor (no Rail 100 against control 82 at x1.0, 92 against 95 at x0.9, 92 against 98 at x0.85, 100 against 100 at x0.8). Rail share of damage is 0 to 3.6%.
- **Expert:** best plan without the Rail is 90 at every factor, well over the line of 60. Tune status is green at all four factors (it was yellow in round 3), and the tuned health stays 0.263.
