# Robot fix plan step 4: Rail openings out of the random plans (December 4, 2026, Opus)

Scratch copy of Studio 3098c5c (robot v2.3). Studio repo only read. Lab main settings, Lab seed 101, target reader per difficulty, one main seed (no extra seeds). Scripts: `tools/studio-tests/step4_patch.py`, `step4.ts`, `step4b.ts`.

Columns: **any** = random plans win (own rolls). **Lab** = Lab W / A. **best** = best plan wins / Anchor on 5 rolls. **good** = old 75th percentile plan.

## 1. Today vs openings removed everywhere (random pool and search)

| Cell | Target any | Today any | Today Lab | Today best | No openings any | No openings Lab | No openings best | Each opening alone (a / b / c) |
|---|---|---|---|---|---|---|---|---|
| W2-L2 Easy | 93 | 94 | 100/99 | 100/100 | 81 | 100/99 | 100/100 | 100 / 87 / 100 |
| W2-L2 Normal | 63 | 72 | 100/99 | 100/99 | 51 | 100/98 | 100/100 | 88 / 57 / 98 |
| W2-L2 Hard | 48 | 54 | 100/74 | 100/74 | 32 | 90/76 | 100/100 | 57 / 27 / 90 |
| W2-L2 Expert | 26 | 25 | 100/84 | 100/100 | 14 | 100/90 | 100/100 | 35 / 25 / 70 |
| W2-L3 Easy | 92 | 91 | 100/100 | 100/100 | 80 | 100/100 | 100/100 | 93 / 83 / 100 |
| W2-L3 Normal | 62 | 72 | 100/96 | 100/100 | 54 | 100/94 | 100/100 | 82 / 67 / 95 |
| W2-L3 Hard | 47 | 47 | 100/68 | 100/78 | 18 | 70/51 | 100/92 | 62 / 37 / 75 |
| W2-L3 Expert | 26 | 26 | 100/71 | 100/86 | 4 | 70/37 | 100/67 | 38 / 5 / 82 |
| W2-L4 Easy | 92 | 92 | 90/84 | 80/67 | 83 | 100/86 | 100/100 | 93 / 100 / 98 |
| W2-L4 Normal | 62 | 60 | 100/79 | 100/69 | 32 | 100/89 | 100/80 | 82 / 37 / 98 |
| W2-L4 Hard | 47 | 58 | 100/76 | 100/97 | 22 | 100/78 | 100/94 | 68 / 18 / 98 |
| W2-L4 Expert | 26 | 22 | 90/71 | 100/85 | 2 | 40/31 | **80/61** | 25 / 0 / 75 |
| W2-L5 Easy | 92 | 85 | 90/84 | 80/67 | 74 | 70/65 | 80/70 | 88 / 90 / 95 |
| W2-L5 Normal | 62 | 54 | 100/86 | 100/89 | 32 | 100/91 | 100/98 | 50 / 33 / 88 |
| W2-L5 Hard | 47 | 40 | 100/74 | 100/81 | 11 | 100/60 | 100/85 | 70 / 3 / 93 |
| W2-L5 Expert | 26 | 28 | 100/89 | 100/96 | 2 | 80/39 | 100/51 | 33 / 0 / 82 |
| W3-L1 Easy | 91 | 89 | 100/100 | 100/100 | 89 | 100/95 | 100/100 | 88 / 95 / 90 |
| W3-L1 Normal | 61 | 76 | 100/95 | 100/90 | 38 | 80/75 | 100/98 | 97 / 52 / 98 |
| W3-L1 Hard | 46 | 53 | 100/100 | 100/100 | 23 | 100/71 | 100/100 | 85 / 23 / 100 |
| W3-L1 Expert | 25 | 14 | 100/85 | 100/100 | 1 | 20/3 | **40/7** | 10 / 0 / 28 |
| W3-L2 Easy | 91 | 94 | 100/82 | 100/76 | 88 | 100/85 | 100/70 | 95 / 97 / 98 |
| W3-L2 Normal | 61 | 44 | 80/61 | 100/69 | 22 | 80/77 | 100/98 | 63 / 47 / 72 |
| W3-L2 Hard | 46 | 41 | 100/100 | 100/100 | 11 | 80/70 | 100/98 | 45 / 17 / 60 |
| W3-L2 Expert | 25 | 11 | 100/82 | 100/100 | 2 | 60/51 | 100/100 | 27 / 3 / 23 |
| W3-L3 Easy | 90 | 91 | 100/100 | 100/100 | 86 | 100/99 | 100/100 | 90 / 97 / 100 |
| W3-L3 Normal | 60 | 56 | 70/62 | 60/60 | 31 | 100/88 | 100/88 | 87 / 38 / 100 |
| W3-L3 Hard | 46 | 48 | 100/100 | 100/100 | 15 | 90/87 | 100/99 | 68 / 15 / 98 |
| W3-L3 Expert | 25 | 24 | 100/100 | 100/100 | 2 | 50/45 | 100/91 | 17 / 0 / 82 |

Each opening alone: 60 plans, refine 0, one roll each (seed + 7919).

Findings:
- Random plans win falls 10 to 37 points on Normal, Hard and Expert of every Rail level; Expert lands at 1 to 4% on five of six levels.
- Every random plan still has at least one Rail Turret with the openings gone (100% on all 24 cells). The counter rules buy a Rail or Acid Sprayer for armor. That is step 5 (drop the hand lists and the Rail and Acid bonus).
- Opening (c), Mr. Scott's layout, is the strong one (70 to 100% on most cells). Opening (b), Rails only, wins Expert almost never.
- Removing the openings from the search too: the best plan collapses on W3-L1 Expert (100 to 40 wins) and drops on W2-L4 Expert (100 to 80).

## 2. S-84 design: openings out of the random pool, in the search as 60 starting plans, own row

| Cell | any | Lab | best | good | Rail openings row (a / b / c) |
|---|---|---|---|---|---|
| W3-L3 Easy | 86 | 100/97 | 100/100 | 100/94 | 92 (85 / 90 / 100) |
| W3-L3 Normal | 31 | 100/89 | 100/100 | 100/77 | 75 (90 / 35 / 100) |
| W3-L3 Hard | 15 | 100/100 | 100/100 | 100/100 | 62 (75 / 15 / 95) |
| W3-L3 Expert | 2 | 100/84 | 100/100 | 100/68 | 33 (30 / 0 / 70) |
| W3-L1 Expert | 1 | 100/72 | 100/92 | 100/52 | 22 (20 / 0 / 45) |
| W2-L4 Expert | 2 | 100/69 | 100/87 | 100/50 | 25 (20 / 0 / 55) |
| W2-L5 Expert | 2 | 100/86 | 100/97 | 100/75 | 42 (50 / 0 / 75) |
| W2-L3 Hard | 18 | 100/84 | 100/96 | 100/71 | 63 (80 / 35 / 75) |

- Random plans win is the same as "no openings" (separate random stream for the openings).
- The best plan is back to today's strength on the Expert cells that collapsed.
- Extra cost: 120 sims per main cell, about 1 to 2 seconds.

## What this means for step 7

The any-plan targets (Expert about 25%, Hard about 46%, Normal about 61%) were set against a random pool that was 65% Mr. Scott's openings. After S-84 most Rail level cells will read far below target. Before the step 7 retune, Claude re-picks the any-plan targets for the clean random pool (after step 5 changes the robot's habits), so levels are not made far easier to hit old numbers.
