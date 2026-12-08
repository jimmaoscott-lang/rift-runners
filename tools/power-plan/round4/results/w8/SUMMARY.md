# World 8 Rail cut results (round 4 helper, Dec 8, 2026)

Studio commit 897dc1a, read only. Four Rail damage factors (x1.0, x0.9, x0.85, x0.8), five levels, Hard and Expert, 8 seeds per run. The container restarted during x0.85; that factor was rerun from the start (the partial files were discarded), so every number below comes from a clean run. Hard cells at x0.9 and x0.85 with a gap of 10 to 20 were rechecked on 8 more seeds (909 to 2323), so those calls rest on 16 seeds.

## Short answer

- **The Rail is not a World 8 problem.** In every World 8 cell the Rail Turret carries 0 to 1.2% of damage in the tune run. Without the Rail, no Hard cell is ever more than 10 points under control, at any factor, including x1.0. So every World 8 Hard cell passes the no-Rail check already at x1.0, and no Rail cut is needed for World 8.
- **Health change at that factor (x1.0): 0%.** The health changes in the table below at x0.9 to x0.8 (about -11% to +12%) are tuner noise, not Rail effects. The Rail has almost no damage to cut here.
- **Other failing towers.** The Newest tower (Nova, W8-L4) still fails on Hard at x1.0 (gap 40), x0.9 (gap 30 on 16 seeds) and x0.8 (gap 33, 8 seeds). It passes only at x0.85 (gap 11 on 16 seeds, 16 on the first 8). The result jumps around between factors, so the Rail cut does not move it. W8-L3 (Starfall, Flamethrower) now passes at every factor, but x0.85 is close (Flamethrower gap 13.8 on 16 seeds).

## Per factor, summarize.py tables

Hard fails at 15 or more under control on the 75th plan. Expert fails when the best plan without the tower is under 60. 8 seeds.

### x1.0
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w8-l1 expert    0.483 100/79    75.5   green |         100        100        100        100 | ok
w8-l2 expert    0.349  99/74      74   green |         100        100        100        100 | ok
w8-l3 expert    0.486  91/71    72.5   green |         100        100        100        100 | ok
w8-l4 expert    0.482 100/73      71   green |         100        100        100        100 | ok
w8-l5 expert    0.289  91/81      70     red |         100        100        100        100 | ok
w8-l1 hard      0.523  98/80    81.5   green |          85         98         98         98 | ok
w8-l2 hard       0.34  98/82      80   green |          88         98         90         95 | ok
w8-l3 hard       0.51  95/74    78.5   green |          77         88         78         85 | ok
w8-l4 hard      0.508  96/77      77   green |          60         90         90        100 | FAIL no_newest -40
w8-l5 hard       0.29  91/78    75.5   green |          75         75         98         78 | ok
```

### x0.9
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w8-l1 expert    0.504  98/74    75.5   green |         100        100        100        100 | ok
w8-l2 expert    0.344  99/75      74   green |         100        100        100        100 | ok
w8-l3 expert    0.483  98/75    72.5   green |         100        100        100        100 | ok
w8-l4 expert    0.478  99/73      71   green |         100        100        100        100 | ok
w8-l5 expert    0.323  94/73      70   green |         100        100        100        100 | ok
w8-l1 hard      0.501  98/84    81.5   green |          98         98         98         95 | ok
w8-l2 hard      0.347  98/80      80   green |          82         98         78         98 | FAIL no_newest -16, no_flame -20
w8-l3 hard      0.472  94/80    78.5   green |          95         95         87        100 | ok
w8-l4 hard      0.526 100/76      77   green |          58         92         75         92 | FAIL no_newest -34, no_flame -17
w8-l5 hard      0.296  90/77    75.5   green |          68         75         85         78 | ok
```

### x0.85
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w8-l1 expert    0.516  96/76    75.5   green |         100        100        100        100 | ok
w8-l2 expert    0.344  99/76      74   green |         100        100        100        100 | ok
w8-l3 expert    0.494  91/73    72.5   green |         100        100        100        100 | ok
w8-l4 expert    0.484  99/72      71   green |         100        100        100        100 | ok
w8-l5 expert    0.325  90/68      70   green |         100        100        100        100 | ok
w8-l1 hard      0.503  99/84    81.5   green |          92         95         98         92 | ok
w8-l2 hard      0.342  98/80      80   green |          88         95         98         98 | ok
w8-l3 hard      0.475  94/78    78.5   green |          98         95         88        100 | ok
w8-l4 hard      0.475  92/77      77   green |          82        100         98         98 | FAIL no_newest -16
w8-l5 hard      0.292  91/80    75.5   green |          68         80         90         75 | ok
```

### x0.8
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w8-l1 expert    0.503  99/78    75.5   green |         100        100        100        100 | ok
w8-l2 expert    0.344  99/75      74   green |         100        100        100        100 | ok
w8-l3 expert     0.49  90/67    72.5  yellow |         100        100        100        100 | ok
w8-l4 expert    0.487  91/72      71   green |         100        100        100        100 | ok
w8-l5 expert    0.311  90/76      70  yellow |         100        100        100        100 | ok
w8-l1 hard      0.523  96/80    81.5   green |          75         98         98         95 | FAIL no_newest -20
w8-l2 hard      0.346  95/80      80   green |          95         92         80         98 | FAIL no_flame -18
w8-l3 hard      0.455  94/81    78.5   green |          90         98         87         95 | ok
w8-l4 hard      0.505  95/77      77   green |          55         92         75         88 | FAIL no_newest -33
w8-l5 hard      0.292  90/79    75.5   green |          70         80         85         80 | ok
```

## Per cell

Health change is against x1.0. Rail share is the Rail's damage share in the tune run. The last column is the no-Rail gap for Hard (control minus no_rail on the 75th plan, negative means no Rail did better) and the best plan without the Rail for Expert (fail under 60).

| Cell | Factor | Tuned health | Health change | Rail share | no_rail gap (Hard) / best without Rail (Expert) |
|---|---|---|---|---|---|
| w8-l1 hard | x1.0 | 0.523 | +0.0% | 0.0% | 0 |
| w8-l1 hard | x0.9 | 0.501 | -4.2% | 0.0% | -3 |
| w8-l1 hard | x0.85 | 0.503 | -3.8% | 0.2% | -3 |
| w8-l1 hard | x0.8 | 0.523 | +0.0% | 0.0% | -3 |
| w8-l2 hard | x1.0 | 0.34 | +0.0% | 0.0% | -3 |
| w8-l2 hard | x0.9 | 0.347 | +2.1% | 0.0% | 0 |
| w8-l2 hard | x0.85 | 0.342 | +0.6% | 0.0% | 3 |
| w8-l2 hard | x0.8 | 0.346 | +1.8% | 0.0% | 6 |
| w8-l3 hard | x1.0 | 0.51 | +0.0% | 1.2% | -3 |
| w8-l3 hard | x0.9 | 0.472 | -7.5% | 0.0% | 5 |
| w8-l3 hard | x0.85 | 0.475 | -6.9% | 0.0% | 5 |
| w8-l3 hard | x0.8 | 0.455 | -10.8% | 0.0% | -3 |
| w8-l4 hard | x1.0 | 0.508 | +0.0% | 0.0% | 10 |
| w8-l4 hard | x0.9 | 0.526 | +3.5% | 0.0% | 0 |
| w8-l4 hard | x0.85 | 0.475 | -6.5% | 0.0% | -2 |
| w8-l4 hard | x0.8 | 0.505 | -0.6% | 0.0% | -4 |
| w8-l5 hard | x1.0 | 0.29 | +0.0% | 0.0% | 3 |
| w8-l5 hard | x0.9 | 0.296 | +2.1% | 0.0% | 3 |
| w8-l5 hard | x0.85 | 0.292 | +0.7% | 0.0% | -5 |
| w8-l5 hard | x0.8 | 0.292 | +0.7% | 0.0% | 0 |
| w8-l1 expert | x1.0 | 0.483 | +0.0% | 0.0% | 100 |
| w8-l1 expert | x0.9 | 0.504 | +4.3% | 1.0% | 100 |
| w8-l1 expert | x0.85 | 0.516 | +6.8% | 1.0% | 100 |
| w8-l1 expert | x0.8 | 0.503 | +4.1% | 0.0% | 100 |
| w8-l2 expert | x1.0 | 0.349 | +0.0% | 0.0% | 100 |
| w8-l2 expert | x0.9 | 0.344 | -1.4% | 0.0% | 100 |
| w8-l2 expert | x0.85 | 0.344 | -1.4% | 0.0% | 100 |
| w8-l2 expert | x0.8 | 0.344 | -1.4% | 0.0% | 100 |
| w8-l3 expert | x1.0 | 0.486 | +0.0% | 1.2% | 100 |
| w8-l3 expert | x0.9 | 0.483 | -0.6% | 0.0% | 100 |
| w8-l3 expert | x0.85 | 0.494 | +1.6% | 0.0% | 100 |
| w8-l3 expert | x0.8 | 0.49 | +0.8% | 0.0% | 100 |
| w8-l4 expert | x1.0 | 0.482 | +0.0% | 0.0% | 100 |
| w8-l4 expert | x0.9 | 0.478 | -0.8% | 0.0% | 100 |
| w8-l4 expert | x0.85 | 0.484 | +0.4% | 0.0% | 100 |
| w8-l4 expert | x0.8 | 0.487 | +1.0% | 0.0% | 100 |
| w8-l5 expert | x1.0 | 0.289 | +0.0% | 0.0% | 100 |
| w8-l5 expert | x0.9 | 0.323 | +11.8% | 0.0% | 100 |
| w8-l5 expert | x0.85 | 0.325 | +12.5% | 0.0% | 100 |
| w8-l5 expert | x0.8 | 0.311 | +7.6% | 0.0% | 100 |

The Rail never shows up as a main damage source, so the health moves come from tuner noise (the tuner lands within a few percent of the same target each time, with some bigger swings at W8-L5 Expert).

## 16-seed rechecks (Hard, Nova and Flamethrower)

Mean of the 8 original seeds and the 8 new seeds, 75th plan win rate. Gap is control minus the mode.

| Cell | Factor | no_newest | no_flame | control | Nova gap | Flamethrower gap |
|---|---|---|---|---|---|---|
| w8-l2 | x0.9 | 91.2 | 85.0 | 96.2 | 5.0 | 11.2 |
| w8-l3 | x0.9 | 92.5 | 88.8 | 87.5 | -5.0 | -1.3 |
| w8-l4 | x0.9 | 57.5 | 77.5 | 87.5 | **30.0 fail** | 10.0 |
| w8-l5 | x0.9 | 83.7 | 88.8 | 87.5 | 3.8 | -1.3 |
| w8-l2 | x0.85 | 93.8 | 98.8 | 95.0 | 1.2 | -3.8 |
| w8-l3 | x0.85 | 96.2 | 81.2 | 95.0 | -1.2 | 13.8 |
| w8-l4 | x0.85 | 87.5 | 98.8 | 98.8 | 11.3 | 0.0 |

The 8-seed fails at x0.9 W8-L2 (Nova 16, Flamethrower 20), x0.9 W8-L4 Flamethrower (17) and x0.85 W8-L4 Nova (16) were noise at 16 seeds except x0.9 W8-L4 Nova. Not rechecked (outside the README's x0.9 and x0.85 scope): x0.8 W8-L1 Nova gap 20, x0.8 W8-L2 Flamethrower gap 18, x0.8 W8-L4 Nova gap 33 (8 seeds only), and x1.0 W8-L4 Nova gap 40.

## Round 3 open items

- W8-L3 (Starfall, Flamethrower): passes at every factor on 8 seeds (gaps 7, 13, 12, 8). On 16 seeds x0.85 is 13.8, close to the line. The Rail cut does not seem to be what moves it.
- W8-L4 (Nova): still open. Gap 40, 30, 11 and 33 across x1.0, x0.9, x0.85, x0.8. Not a Rail effect. Needs a per-cell fix for Nova on Hard (the director's call).

## Limits

8 and 16 seed win rates move by 10 to 15 points from seed noise alone, so single gaps near the 15-point line are weak evidence. Headless runs only.

## Files

`w8_r<factor>.jsonl`, `.log`, `w8_times.txt` (the x0.85 start line at 00:56 is the run the restart cut off; the clean run starts at 01:10), `w8_recheck_r0.9.*`, `w8_recheck_r0.85.*`, `recheck.sh`, `summary_x<factor>.txt`.
