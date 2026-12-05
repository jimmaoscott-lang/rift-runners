# Robot fix plan step 6: creature health spread (scratch test, December 4, 2026)

Claude (Opus) tested the spread on a scratch copy of Studio f257463 (robot v2.7). The Studio repo was only read. Source idea: Fable R4 and idea 57.

What was tested: every creature's health is multiplied by a random number from 0.92 to 1.08 when it spawns. Bosses (Thornking, Iron Warden) and creatures born from a split get no roll (split children already carry the parent's health). In the Lab the roll comes from its own random stream, seeded from the run seed, so word rolls, lanes and every other random draw stay where they were.

Tools: `tools/studio-tests/step6_patch.py` (spread behind env `HPSPREAD`), `s6cells.ts` (every Lab target cell, same format as `s87_cells.ts`), `s6cmp.py` (compares with the v2.7 Test 49 runs), `s6curve.ts` and `s6fine.ts` (win and Anchor curves over health for golden plans), `s6rail.sh` with `rail_stack.ts` (plans `rail3`, `rail3f`). Raw output: `docs/balance-sweeps/step6-raw/`.

Check first: with the spread off, the scratch copy matches robot v2.7 exactly (W1-L1, all four cells).

## 1. Lab numbers barely move

All 52 target cells, Lab seeds 101 and 202, 8% spread against Test 49 (robot v2.7).

- Random plans win: average change -0.2 points, average size 0.8 points, largest +2.5 (W1-L4 Expert) and -2.0 (W2-L3 Normal, W3-L3 Easy). All inside the seed noise.
- Seed agreement: gap between seeds 2.2 points on average (was 2.0), largest 10 (was 8). No real change.
- Best plan Anchor: 95.0 average (was 95.2). Cells where the best plan loses a roll on either seed: 3 (was 1).
- Good plan Anchor gap between seeds: 10.4 (was 11.3).
- Best without Rail line: same picture. Still no plan without a Rail wins any Expert level except W2-L2 (20%).
- Run time: 681 s for one seed (was 607 s).

Every cell is in `step6-raw/sp08_101.txt` and `sp08_202.txt`. These are the numbers S-88 must reproduce exactly.

## 2. Golden plans (fixed plans saved at b046104), 20 rolls each

- 83 of 104 plans the same, 21 moved by the golden rule (more than 1 win or more than 5 Anchor points).
- Average Anchor -1.4 points; 14 plans down more than 5, 4 up more than 5. Average wins -0.05 per 20 rolls.
- Biggest: W2-L5 Hard best plan 79 to 52 Anchor (still 20 of 20 wins), W3-L3 Expert first-try plan 82 to 67, W2-L1 Expert first-try plan 18 to 13 wins, W3-L1 Expert first-try plan 4 to 9 wins.
- Read: a fixed plan that lived right on a kill line loses a little Anchor when some creatures roll tougher. Wins hardly change. After S-88 syncs, the Test 50 golden check should show these same 21 MOVED lines (`step6-raw/golden_08.txt`), then the golden set gets re-saved.

## 3. Does it soften the cliff?

Fable's cliff came from six Piercing Rails, which the 3-Rail limit (S-79) no longer allows. Two tests on what the game allows today.

**Golden plans, 1% health steps, 24 rolls** (`fine1`, `fine2`): mixed. The biggest Anchor drop between two neighboring 1% steps went down on two plans (W3-L3 Expert first try 16 to 9, W3-L1 Expert best 28 to 17) and up on three (W1-L5 Expert first try 9 to 14, W2-L2 Expert best 15 to 19, W3-L3 Expert best 10 to 12). With 24 rolls each point is good to about 10 points, so this is noise. These plans already fade over 10 to 15% of health today.

**Three Piercing Rails on Skyreach Bridge Expert, 1% steps, 24 rolls** (`rail3`), the same kind of plan Fable measured:

| Health | 0.28 | 0.29 | 0.30 | 0.31 | 0.32 | 0.33 | 0.34 | 0.35 | 0.36 |
|---|---|---|---|---|---|---|---|---|---|
| No spread: win / Anchor | 100 / 74 | 96 / 61 | 100 / 59 | 67 / 22 | 50 / 17 | 33 / 19 | 8 / 4 | 4 / 2 | 0 / 0 |
| 8% spread: win / Anchor | 100 / 73 | 92 / 54 | 79 / 38 | 54 / 18 | 21 / 9 | 25 / 16 | 17 / 3 | 4 / 1 | 0 / 0 |

Without the spread, one 1% step (0.30 to 0.31) costs 37 Anchor points: every creature of one type stops dying to one Rail hit at the same moment. With the spread the biggest step is 20 points and the fade runs over 6 steps instead of 4. This is Fable's cause 2, and the spread softens it.

**Different endings per health step** (how many different final Anchor numbers 24 rolls produce, a sign that rolls are not all the same game on Expert): up on 4 of 5 golden plans (for example W3-L1 Expert best 7.8 to 9.4).

## Decision (Claude)

Go ahead with 8%, as planned. It costs one prompt, moves no Lab target number beyond noise, so step 7 does not change because of it, and it removes the exact one-hit lines that a kill zone can sit on, which matters more as towers with fixed hit damage are added in later worlds. It is a small help today, not a big one; the cliff Fable saw was mostly the Rail wall, which S-79 already ended.

Not tried: 5% or 12%. With the Lab moving this little at 8%, a bigger spread is the only way to get a bigger effect, and it would also make single creatures feel random to students. 8% stays.

Written as S-88 (game and Lab together, robot version v2.8).
