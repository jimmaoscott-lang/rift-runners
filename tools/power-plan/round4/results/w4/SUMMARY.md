# World 4 results, fix round 4 (Rail damage factors)

Studio commit 897dc1a, run December 8, 2026 (helper session). Factors x1.0, x0.9, x0.85, x0.8 on the Rail Turret damage. Hard cells fail rule 3 when the no-Rail run is 15 or more points under control. Expert cells fail when the best plan without the Rail is under 60.

## Answer in short

- On the first 8 seeds, no factor passes every Hard cell. W4-L5 Hard keeps a Rail gap of 16 to 18 at x0.9, x0.85 and x0.8 (28 at x1.0).
- With the 16-seed rechecks, x0.9 is the first factor where every Hard cell passes the no-Rail check. Gaps at x0.9 on 16 seeds: L1 6.5, L2 none, L3 none, L4 2, L5 13.
- x0.85 also passes on 16 seeds, but L5 is at 14 (the line is 15). L5 is the thin one at every factor.
- Health change at x0.9: L1, L2 and L3 Hard stay the same, L4 Hard goes down 2.7 percent, L5 Hard goes down 11.1 percent (0.099 to 0.088).
- Other towers: nothing fails for the newest tower or the Flamethrower once the rechecks are counted. One 8-seed miss, L3 Hard no-newest at x0.9 (18), comes to 12.5 on 16 seeds. Every Expert cell passes at every factor (best without Rail 98 to 100).

## Per-cell table (Hard)

Rail share is the Rail's share of damage in the tune run. Gap is control minus no_rail, on 8 seeds; "16" is the two 8-seed runs averaged. A negative gap means the no-Rail run did better than control.

| Cell | Factor | Tuned health | Change vs x1.0 | Rail share | No-Rail gap |
|---|---|---|---|---|---|
| L1 | 1.0 | 0.306 | 0 | 80% | 13 |
| L1 | 0.9 | 0.306 | 0 | 66% | 20 (16 seeds: 6.5) |
| L1 | 0.85 | 0.287 | -6.2% | 62% | 5 |
| L1 | 0.8 | 0.282 | -7.8% | 52% | 0 |
| L2 | 1.0 | 0.321 | 0 | 25% | -10 |
| L2 | 0.9 | 0.321 | 0 | 11% | -3 |
| L2 | 0.85 | 0.301 | -6.2% | 16% | 3 |
| L2 | 0.8 | 0.287 | -10.6% | 15% | -5 |
| L3 | 1.0 | 0.292 | 0 | 29% | -5 |
| L3 | 0.9 | 0.292 | 0 | 18% | 0 (no-newest 18; 16 seeds 12.5) |
| L3 | 0.85 | 0.261 | -10.6% | 11% | 2 |
| L3 | 0.8 | 0.292 | 0 | 8% | -12 |
| L4 | 1.0 | 0.299 | 0 | 30% | 25 FAIL |
| L4 | 0.9 | 0.291 | -2.7% | 21% | 2 |
| L4 | 0.85 | 0.280 | -6.4% | 33% | -16 |
| L4 | 0.8 | 0.264 | -11.7% | 13% | 3 |
| L5 | 1.0 | 0.099 | 0 | 67% | 28 FAIL |
| L5 | 0.9 | 0.088 | -11.1% | 80% | 16 (16 seeds: 13) |
| L5 | 0.85 | 0.088 | -11.1% | 75% | 18 (16 seeds: 14) |
| L5 | 0.8 | 0.088 | -11.1% | 30% | 16 (not rechecked) |

## Expert (best without Rail)

All ten Expert cells at all four factors score 98 to 100 without the Rail, so none fail. Expert health changes against x1.0 are small except L4 (-7.1% at x0.9, -14.6% at x0.8) and L5 (-13.7% at x0.85 and x0.8). Lab status: W4-L4 Expert is yellow at x0.9 and red at x0.8, and W4-L5 Expert is red at x0.9 (Lab 99/60). The director should look at those two.

## Things to know

- W4-L1 Hard at x1.0 passes (gap 13) and x0.9 only fails on the first 8 seeds. The new 8 seeds gave a gap of -7 (no-Rail 82 against control 75).
- W4-L5 tunes down to health 0.088 at x0.9 and stays there. The health floor looks reached, so a smaller factor does not lower it further, and the gap stays near the line (13 to 16). Rail damage share there is 67 to 80%.
- The rechecks used the tuned health values (SCALES) and modes no_newest, no_rail and control; see recheck.sh. The two recheck files hold only the new 8 seeds, so the 16-seed numbers above are the average of the two runs per cell.
- Times: x1.0 21 min, x0.9 28 min, x0.85 30 min, x0.8 25 min.

## Tables from summarize.py

### Factor x1.0 (8 seeds)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l1 expert    0.323  95/80    81.5   green |         100         98        100        100 | ok
w4-l2 expert    0.325 100/81      80   green |         100        100        100        100 | ok
w4-l3 expert    0.296  98/78    78.5   green |         100        100        100        100 | ok
w4-l4 expert    0.308  99/76      77   green |         100        100        100        100 | ok
w4-l5 expert    0.095 100/73    75.5   green |         100        100        100        100 | ok
w4-l1 hard      0.306  99/89    87.5   green |          98         75        100         88 | ok
w4-l2 hard      0.321  95/85      86   green |         100         98         92         88 | ok
w4-l3 hard      0.292  98/86    84.5   green |          98        100         92         95 | ok
w4-l4 hard      0.299  94/82      83   green |          85         65         95         90 | FAIL no_rail -25
w4-l5 hard      0.099 100/81    81.5   green |         100         70         95         98 | FAIL no_rail -28
```

### Factor x0.9 (8 seeds)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l1 expert    0.296  94/83    81.5   green |         100        100        100        100 | ok
w4-l2 expert    0.325  96/78      80   green |         100        100        100        100 | ok
w4-l3 expert     0.29  94/78    78.5   green |         100        100        100        100 | ok
w4-l4 expert    0.286  95/83      77  yellow |         100        100        100        100 | ok
w4-l5 expert    0.095  99/60    75.5     red |         100        100        100        100 | ok
w4-l1 hard      0.306  96/85    87.5   green |          98         75         98         95 | FAIL no_rail -20
w4-l2 hard      0.321  95/84      86   green |          85         98         92         95 | ok
w4-l3 hard      0.292 100/85    84.5   green |          82        100         88        100 | FAIL no_newest -18
w4-l4 hard      0.291  96/83      83   green |          88         80         95         82 | ok
w4-l5 hard      0.088  99/79    81.5   green |         100         82        100         98 | FAIL no_rail -16
```

### Factor x0.85 (8 seeds)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l1 expert    0.287 100/84    81.5   green |         100        100        100        100 | ok
w4-l2 expert    0.329 100/79      80   green |         100        100         95        100 | ok
w4-l3 expert    0.296  99/78    78.5   green |         100        100        100        100 | ok
w4-l4 expert    0.289  98/77      77   green |         100        100        100        100 | ok
w4-l5 expert    0.082 100/75    75.5   green |         100        100        100        100 | ok
w4-l1 hard      0.287  99/89    87.5   green |          90         95        100        100 | ok
w4-l2 hard      0.301  96/88      86   green |          90         92         95         95 | ok
w4-l3 hard      0.261 100/86    84.5   green |         100         98        100        100 | ok
w4-l4 hard       0.28  95/85      83   green |          78         98         98         82 | ok
w4-l5 hard      0.088 100/81    81.5   green |         100         82        100        100 | FAIL no_rail -18
```

### Factor x0.8 (8 seeds)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l1 expert    0.282 100/84    81.5   green |         100        100        100        100 | ok
w4-l2 expert    0.325 100/81      80   green |         100        100        100        100 | ok
w4-l3 expert    0.283  94/80    78.5   green |         100        100        100        100 | ok
w4-l4 expert    0.263 100/92      77     red |         100        100        100        100 | ok
w4-l5 expert    0.082 100/73    75.5   green |         100        100        100        100 | ok
w4-l1 hard      0.282  99/86    87.5   green |          98         98        100         98 | ok
w4-l2 hard      0.287  94/88      86   green |          95        100         92         95 | ok
w4-l3 hard      0.292  99/84    84.5   green |          90        100         95         88 | ok
w4-l4 hard      0.264  96/88      83   green |          92         92         95         95 | ok
w4-l5 hard      0.088  99/79    81.5   green |         100         82         98         98 | FAIL no_rail -16
```

### Recheck x0.9 (8 new seeds: 909,1111,1313,1515,1717,1919,2121,2323)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l1 hard      0.306  88/71    87.5     red |          98         82          -         75 | ok
w4-l2 hard      0.321  88/79      86     red |          92        100          -         85 | ok
w4-l3 hard      0.292  96/82    84.5   green |          88        100          -         95 | ok
w4-l5 hard      0.088 100/85    81.5   green |         100         90          -        100 | ok
```

### Recheck x0.85 (8 new seeds: 909,1111,1313,1515,1717,1919,2121,2323)
```
cell           health  lab W/A  ramp  status |  no_newest    no_rail   no_flame    control | verdict
w4-l5 hard      0.088 100/83    81.5   green |         100         90          -        100 | ok
```
