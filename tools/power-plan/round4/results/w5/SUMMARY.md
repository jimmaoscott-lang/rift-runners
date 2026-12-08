# Round 4, World 5 (Studio 897dc1a, helper run, Dec 8 2026)

Rail damage factors x1.0, x0.9, x0.85, x0.8. Hard fails when the no-tower run is 15 or more under control (75th plan). Expert fails when the best plan without the tower is under 60. Tune runs and alarm runs use 8 seeds; near-line cells were rechecked on 8 more (16 seeds total, averaged).

## Answer

- **x0.85 is the first factor where every World 5 Hard cell passes the no-Rail check** (W5-L1 no Rail gap 9 on 16 seeds; every other cell 8 or less on 8 seeds). x0.9 still fails W5-L1 (no Rail 65 against control 98, gap 33). x0.8 fails W5-L1 again (gap 16 on 16 seeds), so the result is not steady below x0.85.
- **Health change at x0.85:** W5-L1 Hard 0.167 to 0.149 (-11%). W5-L2 +1%, W5-L3 -2%, W5-L4 -2%, W5-L5 -6%. W5-L1 is the only cell where the Rail matters: it does 57% of damage at x1.0 and 70% after the cut, so the tune compensates by lowering health.
- **Other failing tower: the Rocket (newest) on W5-L2 Hard.** x1.0 gap 20 (fail), x0.9 gap 2 (pass), x0.85 gap 15 on 8 seeds and 17 on 16 seeds (fail), x0.8 gap 6 (pass). The Rail cut does not move it in a steady way. It flips between pass and fail with the seeds and health, so it needs its own fix. Flamethrower never fails.
- **Expert:** all five levels pass at every factor. Best plan without Rail, without the newest tower and without the Flamethrower is 100 everywhere (98 once for no_flame at W5-L5, x0.85).
- Expert needs no change from the Rail cut in World 5.

## Per cell (Hard): tuned health (change against x1.0, Rail share of damage in the tune run)

| cell | x1.0 | x0.9 | x0.85 | x0.8 |
|---|---|---|---|---|
| W5-L1 | 0.167 (0%, 57%) | 0.167 (0%, 57%) | 0.149 (-11%, 71%) | 0.150 (-10%, 70%) |
| W5-L2 | 0.324 (0%, 10%) | 0.314 (-3%, 5%) | 0.327 (+1%, 5%) | 0.338 (+4%, 2%) |
| W5-L3 | 0.286 (0%, 9%) | 0.273 (-5%, 2%) | 0.279 (-2%, 2%) | 0.283 (-1%, 5%) |
| W5-L4 | 0.288 (0%, 18%) | 0.289 (0%, 7%) | 0.282 (-2%, 6%) | 0.290 (+1%, 3%) |
| W5-L5 | 0.410 (0%, 0%) | 0.387 (-6%, 0%) | 0.387 (-6%, 0%) | 0.394 (-4%, 0%) |

## Per cell (Hard): no-Rail gap (control minus no Rail, points)

| cell | x1.0 | x0.9 | x0.85 | x0.8 |
|---|---|---|---|---|
| W5-L1 | 33 FAIL | 33 FAIL | 13 (16 seeds: 9) pass | 18 (16 seeds: 16) FAIL |
| W5-L2 | 5 | -6 | 10 (16 seeds: 6) | -7 |
| W5-L3 | -8 | 5 | -16 | 5 |
| W5-L4 | -8 | 2 | -3 | -3 |
| W5-L5 | 5 | -3 | 2 | 2 |

## Rechecks on 8 extra seeds (909,1111,1313,1515,1717,1919,2121,2323), 75th-plan win rate

| cell, factor, run | first 8 | extra 8 | 16 seeds |
|---|---|---|---|
| W5-L1 x0.85 control | 95 | 100 | 98 |
| W5-L1 x0.85 no Rail | 82 | 95 | 89 |
| W5-L2 x0.85 control | 95 | 98 | 96 |
| W5-L2 x0.85 no newest (Rocket) | 80 | 78 | 79 |
| W5-L2 x0.85 no Rail | 85 | 95 | 90 |
| W5-L1 x0.8 control (extra, gap 18) | 98 | 95 | 96 |
| W5-L1 x0.8 no Rail | 80 | 80 | 80 |

Gaps on 16 seeds: W5-L1 x0.85 no Rail 9 (pass); W5-L2 x0.85 no newest 17 (fail), no Rail 6 (pass); W5-L1 x0.8 no Rail 16 (fail). Other cells with a gap of 10 to 20 at x0.9 or x0.85: none besides these.

## Notes

- One seed set of 8 swings the Hard numbers by 10 to 15 points, so single-run gaps near 15 are not reliable. W5-L1 x0.8 is the example: it fails with 16 seeds, which says the Rail still carries that level, and x0.85 passing is partly seed luck (9 to 13).
- Recommendation for the director: x0.85 passes the Rail check everywhere in World 5, but W5-L1 sits only 6 points inside the line on 16 seeds and fails again at x0.8. Treat W5-L1 as a per-cell fix candidate (Rail share is 70% there). The W5-L2 Rocket gap needs a separate look.

## Tables from summarize.py

### Factor x1.0

```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w5-l1 expert    0.202  96/82      80   green |         100        100        100        100 | ok
w5-l2 expert     0.32  96/80    78.5   green |         100        100        100        100 | ok
w5-l3 expert    0.275  94/75      77   green |         100        100        100        100 | ok
w5-l4 expert    0.293  98/77    75.5   green |         100        100        100        100 | ok
w5-l5 expert    0.415  95/73      74   green |         100        100        100        100 | ok
w5-l1 hard      0.167 100/86      86   green |          98         65         90         98 | FAIL no_rail -33
w5-l2 hard      0.324  98/84    84.5   green |          75         90        100         95 | FAIL no_newest -20
w5-l3 hard      0.286  99/82      83   green |          95         98         98         90 | ok
w5-l4 hard      0.288  96/79    81.5   green |         100        100         95         92 | ok
w5-l5 hard       0.41  94/83      80   green |          77         80         92         85 | ok
```

### Factor x0.9

```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w5-l1 expert      0.2 100/79      80   green |         100        100        100        100 | ok
w5-l2 expert    0.295  99/87    78.5  yellow |         100        100        100        100 | ok
w5-l3 expert     0.28 100/81      77   green |         100        100        100        100 | ok
w5-l4 expert    0.283  95/76    75.5   green |         100        100        100        100 | ok
w5-l5 expert    0.405 100/74      74   green |         100        100        100        100 | ok
w5-l1 hard      0.167  99/84      86   green |         100         65         98         98 | FAIL no_rail -33
w5-l2 hard      0.314  96/86    84.5   green |          90         98         92         92 | ok
w5-l3 hard      0.273  98/84      83   green |          98         95        100        100 | ok
w5-l4 hard      0.289  98/83    81.5   green |          90         90         90         92 | ok
w5-l5 hard      0.387  98/80      80   green |          87         98         92         95 | ok
```

### Factor x0.85

```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w5-l1 expert    0.185  99/81      80   green |         100        100        100        100 | ok
w5-l2 expert     0.32  99/81    78.5   green |         100        100        100        100 | ok
w5-l3 expert    0.281  99/78      77   green |         100        100        100        100 | ok
w5-l4 expert    0.291 100/77    75.5   green |         100        100        100        100 | ok
w5-l5 expert    0.371  92/73      74   green |         100        100         98        100 | ok
w5-l1 hard      0.149  99/83      86   green |          98         82         95         95 | ok
w5-l2 hard      0.327  98/86    84.5   green |          80         85         98         95 | FAIL no_newest -15
w5-l3 hard      0.279  99/81      83   green |          88         98         98         82 | ok
w5-l4 hard      0.282  92/79    81.5   green |          95         98        100         95 | ok
w5-l5 hard      0.387  98/86      80  yellow |          98         98         98        100 | ok
```

### Factor x0.8

```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w5-l1 expert    0.185  99/81      80   green |         100        100        100        100 | ok
w5-l2 expert    0.304  94/81    78.5   green |         100        100        100        100 | ok
w5-l3 expert     0.28 100/76      77   green |         100        100        100        100 | ok
w5-l4 expert    0.286  96/76    75.5   green |         100        100        100        100 | ok
w5-l5 expert    0.393  96/72      74   green |         100        100        100        100 | ok
w5-l1 hard       0.15 100/85      86   green |         100         80        100         98 | FAIL no_rail -18
w5-l2 hard      0.338  96/82    84.5   green |          82         95         82         88 | ok
w5-l3 hard      0.283  96/79      83   green |          88         95         95        100 | ok
w5-l4 hard       0.29  95/79    81.5   green |          98         98         92         95 | ok
w5-l5 hard      0.394  96/78      80   green |          82         90         92         92 | ok
```

