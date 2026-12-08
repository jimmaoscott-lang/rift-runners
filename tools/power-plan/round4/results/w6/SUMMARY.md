# World 6, fix round 4: Rail damage factors x1.0, x0.9, x0.85, x0.8

Studio commit 897dc1a. Run by a helper session (Sonnet) for the Opus director. Tune plus no_newest, no_rail, no_flame and control, 8 seeds per cell. Hard cells with a gap of 10 to 20 were rerun on 8 more seeds (909 to 2323); the numbers below use the 16-seed average where a recheck exists (marked *). Run times are in `w6_times.txt`.


## Findings (read this first)

- **Rail rule 3 in World 6 Hard: every cell passes at every factor, including x1.0.** On the 8-seed runs, one cell failed for the Rail (w6-l2 hard at x0.9, gap 20). The 8 extra seeds moved the 16-seed gap to -1, so that was seed luck. The other near-line Rail call (w6-l1 hard x0.9, gap 20 on the new seeds) averages 11 over 16 seeds, which passes. So no Rail cut is needed for World 6, and no factor changes the Rail result. The "first factor that passes" is x1.0.
- **Health change at that factor:** none needed. Tuned health stays within about plus or minus 8 percent of x1.0 at every factor, and the moves look like tuner noise, not a Rail effect (w6-l3 hard x0.8 is the one larger move, 0.483 to 0.426 with a yellow status).
- **The Rail is a small part of World 6 damage.** Its share in the tune runs is 0 to 3 percent in almost every cell. The two exceptions are w6-l5 (21 percent on Expert, 20 percent on Hard at x1.0, falling to 6 to 12 percent at lower factors). Cutting the Rail here moves little, because the robot rarely builds it.
- **W6-L3 Rail on Hard (round 3 watch item): clear.** At x1.0 the no-Rail gap is 1 on 16 seeds (control 85, no Rail 84). The first 8 seeds alone showed no Rail at 82 against control 75, so the control swings more than the Rail effect does. No action.
- **Other towers that fail (not the Rail):**
  - Newest tower (no_newest) on w6-l2 hard: gap 15 at x1.0 (8 seeds, not rechecked), 12 and 13 at x0.9 (8 seeds and 16 seeds, pass), and 19 at x0.8 on 16 seeds (fail). The 75th-plan numbers on this cell move 62 to 98 between seeds, so treat it as a watch item rather than a proven fail. The x1.0 value of 15 sits exactly on the line.
  - w6-l1 hard x0.9 no_newest gap is 10 on 16 seeds (pass). w6-l5 hard x0.85 gaps of 10 to 12 on 16 seeds (pass).
  - Flamethrower (no_flame): w6-l2 hard x0.9 failed on 8 seeds (gap 38) and averages 9 on 16 seeds (pass). No remaining Flamethrower failure.
  - All Expert cells pass at every factor: best plan without the Rail, Newest or Flamethrower is 98 to 100.
- Rechecked on 16 seeds: x0.9 w6-l1 and w6-l2 hard, x0.85 w6-l3 and w6-l5 hard, x0.8 w6-l2 hard, x1.0 w6-l3 hard. The x1.0 w6-l2 newest gap of 15 was not rechecked (the README lists only x0.9 and x0.85); the director may want it.
- Files here: the four `w6_r*.jsonl` and `.log` files, the `w6_recheck_r*.jsonl` and `.log` files (8 extra seeds only), and `w6_times.txt` (run took 1 hour 33 minutes).

## summarize.py table, x1.0
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w6-l1 expert    0.281 100/80    78.5   green |         100        100        100        100 | ok
w6-l2 expert    0.321  95/77      77   green |         100        100        100        100 | ok
w6-l3 expert    0.435  98/78    75.5   green |         100        100        100        100 | ok
w6-l4 expert    0.374  94/70      74   green |         100        100        100        100 | ok
w6-l5 expert    0.318 100/76    72.5   green |         100        100        100        100 | ok
w6-l1 hard      0.302  95/82    84.5   green |          90        100         88         92 | ok
w6-l2 hard      0.339  98/82      83   green |          72        100        100         87 | FAIL no_newest -15
w6-l3 hard      0.483  94/80    81.5   green |          95         82        100         75 | ok
w6-l4 hard      0.375  98/80      80   green |          92         88         92         98 | ok
w6-l5 hard        0.3  96/83    78.5   green |          95         98         88         95 | ok
```

## summarize.py table, x0.9
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w6-l1 expert    0.277 100/83    78.5   green |         100        100        100        100 | ok
w6-l2 expert    0.321  95/78      77   green |         100        100        100        100 | ok
w6-l3 expert    0.428  94/77    75.5   green |         100        100        100        100 | ok
w6-l4 expert    0.351  96/77      74   green |         100        100        100        100 | ok
w6-l5 expert    0.311  98/76    72.5   green |         100        100        100        100 | ok
w6-l1 hard      0.305  96/84    84.5   green |          87         98         98        100 | ok
w6-l2 hard      0.344  96/82      83   green |          88         80         62        100 | FAIL no_rail -20, no_flame -38
w6-l3 hard      0.479  96/82    81.5   green |          92         90         95         82 | ok
w6-l4 hard       0.37  92/79      80   green |          90         82         92         90 | ok
w6-l5 hard      0.307  95/78    78.5   green |          95         90         85         85 | ok
```

## summarize.py table, x0.85
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w6-l1 expert    0.276  98/80    78.5   green |         100        100        100        100 | ok
w6-l2 expert    0.321  92/78      77   green |         100        100        100        100 | ok
w6-l3 expert    0.454  98/78    75.5   green |         100        100        100        100 | ok
w6-l4 expert    0.346  98/75      74   green |         100        100        100        100 | ok
w6-l5 expert    0.325  94/70    72.5   green |         100        100        100        100 | ok
w6-l1 hard      0.287 100/86    84.5   green |          98        100         98        100 | ok
w6-l2 hard      0.314  95/82      83   green |          98         92         98        100 | ok
w6-l3 hard      0.488  94/82    81.5   green |          82         92         82         92 | ok
w6-l4 hard      0.369  95/78      80   green |          95         90         98         88 | ok
w6-l5 hard      0.299  95/79    78.5   green |          90         85         85         98 | ok
```

## summarize.py table, x0.8
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w6-l1 expert    0.276 100/79    78.5   green |         100        100        100        100 | ok
w6-l2 expert    0.333  92/74      77   green |         100        100        100        100 | ok
w6-l3 expert    0.468  96/78    75.5   green |         100        100        100        100 | ok
w6-l4 expert    0.357  95/72      74   green |         100        100        100        100 | ok
w6-l5 expert    0.326  95/70    72.5   green |          98        100        100         98 | ok
w6-l1 hard      0.279  95/85    84.5   green |         100        100         98        100 | ok
w6-l2 hard      0.314  96/84      83   green |          80         92        100         98 | FAIL no_newest -18
w6-l3 hard      0.426  98/89    81.5  yellow |          98        100        100         95 | ok
w6-l4 hard      0.361  95/83      80   green |          90         85         95         95 | ok
w6-l5 hard      0.303  94/76    78.5   green |          82         90         90         92 | ok
```

## Per cell

Rail share is the Rail's share of damage in the tune run (from the `weapons` list; tune run only). Gap is control minus no-Rail on the 75th plan (Hard, fail at 15 or more) and best plan without the Rail (Expert, fail under 60).

| cell | factor | tuned health | change vs x1.0 | Rail share | no_rail gap / best | other gaps (newest, flame) |
|---|---|---|---|---|---|---|
| w6-l1 hard | x1.0 | 0.302 | 0.0% | 0% | -8 | 2, 5 |
| w6-l1 hard | x0.9 | 0.305 | 1.0% | 2% | 11* | 10*, 1* |
| w6-l1 hard | x0.85 | 0.287 | -5.0% | 0% | 0 | 2, 2 |
| w6-l1 hard | x0.8 | 0.279 | -7.6% | 1% | 0 | 0, 2 |
| w6-l2 hard | x1.0 | 0.339 | 0.0% | 0% | -13 | 15, -13 |
| w6-l2 hard | x0.9 | 0.344 | 1.5% | 0% | -1* | 12*, 9* |
| w6-l2 hard | x0.85 | 0.314 | -7.4% | 3% | 8 | 2, 2 |
| w6-l2 hard | x0.8 | 0.314 | -7.4% | 0% | 6* | 19*, 5* |
| w6-l3 hard | x1.0 | 0.483 | 0.0% | 0% | 1* | 5*, -5* |
| w6-l3 hard | x0.9 | 0.479 | -0.8% | 0% | -8 | -10, -12 |
| w6-l3 hard | x0.85 | 0.488 | 1.0% | 0% | 0* | 2*, 1* |
| w6-l3 hard | x0.8 | 0.426 | -11.8% | 0% | -5 | -2, -5 |
| w6-l4 hard | x1.0 | 0.375 | 0.0% | 2% | 10 | 5, 5 |
| w6-l4 hard | x0.9 | 0.37 | -1.3% | 0% | 8 | 0, -2 |
| w6-l4 hard | x0.85 | 0.369 | -1.6% | 2% | -2 | -8, -10 |
| w6-l4 hard | x0.8 | 0.361 | -3.7% | 1% | 10 | 5, 0 |
| w6-l5 hard | x1.0 | 0.3 | 0.0% | 20% | -2 | 0, 8 |
| w6-l5 hard | x0.9 | 0.307 | 2.3% | 5% | -5 | -10, 0 |
| w6-l5 hard | x0.85 | 0.299 | -0.3% | 8% | 11* | 10*, 8* |
| w6-l5 hard | x0.8 | 0.303 | 1.0% | 4% | 2 | 10, 2 |
| w6-l1 expert | x1.0 | 0.281 | 0.0% | 0% | best 100 | 100, 100 |
| w6-l1 expert | x0.9 | 0.277 | -1.4% | 0% | best 100 | 100, 100 |
| w6-l1 expert | x0.85 | 0.276 | -1.8% | 0% | best 100 | 100, 100 |
| w6-l1 expert | x0.8 | 0.276 | -1.8% | 0% | best 100 | 100, 100 |
| w6-l2 expert | x1.0 | 0.321 | 0.0% | 1% | best 100 | 100, 100 |
| w6-l2 expert | x0.9 | 0.321 | 0.0% | 2% | best 100 | 100, 100 |
| w6-l2 expert | x0.85 | 0.321 | 0.0% | 0% | best 100 | 100, 100 |
| w6-l2 expert | x0.8 | 0.333 | 3.7% | 0% | best 100 | 100, 100 |
| w6-l3 expert | x1.0 | 0.435 | 0.0% | 0% | best 100 | 100, 100 |
| w6-l3 expert | x0.9 | 0.428 | -1.6% | 0% | best 100 | 100, 100 |
| w6-l3 expert | x0.85 | 0.454 | 4.4% | 0% | best 100 | 100, 100 |
| w6-l3 expert | x0.8 | 0.468 | 7.6% | 0% | best 100 | 100, 100 |
| w6-l4 expert | x1.0 | 0.374 | 0.0% | 3% | best 100 | 100, 100 |
| w6-l4 expert | x0.9 | 0.351 | -6.1% | 4% | best 100 | 100, 100 |
| w6-l4 expert | x0.85 | 0.346 | -7.5% | 4% | best 100 | 100, 100 |
| w6-l4 expert | x0.8 | 0.357 | -4.5% | 0% | best 100 | 100, 100 |
| w6-l5 expert | x1.0 | 0.318 | 0.0% | 21% | best 100 | 100, 100 |
| w6-l5 expert | x0.9 | 0.311 | -2.2% | 12% | best 100 | 100, 100 |
| w6-l5 expert | x0.85 | 0.325 | 2.2% | 6% | best 100 | 100, 100 |
| w6-l5 expert | x0.8 | 0.326 | 2.5% | 8% | best 100 | 98, 100 |