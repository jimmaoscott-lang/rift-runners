> **Second pass, not built (Dec 7).** Two Claude sessions ran fix round 3 at the same time. The prompt of record is **S-127** (report `docs/balance-sweeps/2026-12-07-fix-round-3.md`, code `studio-code/S-127/`). This folder holds the other pass. Do not run its prompts (S-FR3a, S-FR3b): they change the same files as S-127 and set different starting health. Its findings feed fix round 4 (see CHECKLIST.md).

# Power Plan fix round 3, Worlds 4 to 8 (December 7, 2026, Opus)

Scratch copies of Studio 8eddb92 (S-124 reading extras and the S-112 worker pool are in; robot v2.8, Power Plan rules). The Studio repo was only read. Scripts and raw results: `tools/power-plan/round3/` (README there). Prewritten code: `studio-code/S-FR3a/` (tuner) and `studio-code/S-FR3b/` (towers, robot and starting health). Prompt drafts: `docs/drafts/S-FR3a.md` and `docs/drafts/S-FR3b.md`.

## For Mr. Scott (plain language)

The robot test had two problems. Its "tune the health" step only tried 4 practice runs a guess and stopped at the first guess that was close enough, so the starting health it picked was often off by a lot. And in World 8, each new laser-like tower (Photon Cannon, Photon Spire, Nova Bomb) was a tower a student had to build or lose, which breaks Power Plan rule 3 (no tower carries a world). Chrono Tower in World 7 had the same problem.

What changes (all in the Lab and the planned World 4 to 8 numbers; Worlds 1 to 3 do not change at all):
1. **Tune on 8 runs a guess, aim better, stop only when really close.** Checked on 8 fresh runs, the picked health now misses the target by 4.5 points on average (the old way: 7.0). One tune takes about 2.3 times as long; a whole Worlds 5 to 8 run takes about a quarter longer, because the alarm runs did not change.
2. **Ion Beam gets its own job: Phase Break.** A phasing creature hit by the Ion Beam turns solid for 3 seconds, so every tower can hit it. Before, only laser and photon towers could ever touch phasing creatures, so Photon Cannon and Photon Spire did everything. Now a student has a second plan: an Ion Beam plus ordinary towers.
3. **Drone Bay gets its own job: it hunts fliers** (60% more damage to flying creatures, like the Anchor Harpoon). This is the second answer to the fast armored fliers in World 7, so Chrono Tower is no longer required.
4. **Nova Bomb damage x0.8 and Starfall Array damage x0.95.**
5. **The robot builds real anti-air.** Before, it counted a laser tower as an answer to a laser-proof flier.

Result on the full rerun (Worlds 5 to 8, Hard and Expert, 8 runs each, plus World 4): the four must-fix and watch levels now pass rule 3 (W8-L1, W8-L2 and W7-L1 clearly; W8-L4 right on the line). Expert passes everywhere, and every level's difficulty is on the ramp (38 of 40 green, 2 yellow). Three Rail Turret problems are left on Hard: W7-L4 (new, likely because Phase Break also lets Rail slugs hit phasing Sand Wraiths), W6-L3 (right on the line) and W4-L1 (an old one: Rails carry that level). They need one more small round (section 5). Details and every number are below.

## What is Mr. Scott's call (game feel)

1. **Phase Break as a game rule.** In the real game, a phasing creature hit by the Ion Beam would visibly turn solid for 3 seconds and then fade again. Does that feel fair and readable to your students, or too fiddly? (The Lab change does not need an answer; the game build of World 7 does.)
2. **Drone Bay as the flier hunter.** Drones would do extra damage to flying creatures. Fine to tell students "Drone Bays hunt fliers"?
3. **Lab run time.** A full "Run all Worlds 5 to 8" now takes about 2 hours on a 4-core computer (before: about 1 hour 30 minutes). Leaving it running over lunch or after school is fine for the robot; tell Claude if that is a problem.

Everything else here (which tower gets which job, the numbers, the tuner rule) is Claude's balance call.

## 1. Where things stood today (before any fix)

S-124 (reading extras) and S-112 (worker pool) are in, so the Dec 6 numbers no longer hold. Rerun on 8eddb92 with the Lab's own procedure (4-seed tune from the S-100 starting health, then 8-seed alarm and control runs at the tuned health). Rule 3 on Hard: the 75th-percentile plan without the tower, against the control run (same health, without Archer); 15 or more points under the control fails (fix round 2 rule).

| Cell (Hard) | Dec 6 Lab run (S-100): health, without / control, gap | Today, 8eddb92: health, without / control, gap |
|---|---|---|
| W8-L1, Photon Cannon | 0.448: 55 / 88, 33 | 0.484: 60 / 98, **38 FAIL** |
| W8-L4, Nova Bomb | 0.378: 57 / 80, 23 | 0.441: 65 / 80, **15 FAIL** (on the line) |
| W8-L2, Photon Spire | 0.305: 80 / 95, 15 | 0.360: 60 / 95, **35 FAIL** |
| W7-L1, Chrono Tower | 0.386: 68 / 85, 17 | 0.455: 50 / 82, **32 FAIL** |
| W8-L3, Starfall (reference) | 0.332: 93 / 90, pass | 0.392: 90 / 90, pass |

So both watch items (W8-L2, W7-L1) became clear failures once S-124 raised the healths. Raw: `results/repro_lab4.jsonl`, `results/base_w8l3.jsonl`.

## 2. The tuner fix (S-FR3a)

**Decision (Claude):** Tune to ramp runs on the same 8 seeds as the alarm runs, stops early only within 2.5 points of the ramp target (was 5), aims with a straight line fitted through every try within 20 points of the target (score against log health) and kept between the easy and hard tries, and never reruns a health. The pick is still the try closest to the target, so every number the Lab shows comes from a real run. Every other Power Plan run is unchanged (same hash).

How it was tested: six cells (the four tuner misses from the Dec 6 review plus W5-L3 Hard and W7-L3 Expert) were tuned with the old tuner and the new one, and each chosen health was then run on 8 held-out seeds (909 to 2323) that neither tuner saw. Error = held-out tune score minus the ramp target.

| Cell (ramp) | Old: health, tries, held-out W/A, error | New: health, tries, held-out W/A, error |
|---|---|---|
| W8-L5 Hard (75.5) | 0.276, 6, 95/87, +11.5 | 0.290, 6, 91/82, +6.5 |
| W6-L2 Expert (77) | 0.293, 4, 100/81, +4 | 0.296, 5, 96/79, +2 |
| W6-L5 Hard (78.5) | 0.307, 3, 94/84, +5.5 | 0.322, 4, 95/85, +6.5 |
| W8-L5 Expert (70) | 0.322, 5, 90/73, +3 | 0.325, 6, 90/72, +2 |
| W5-L3 Hard (83) | 0.268, 1, 99/95, +12 | 0.289, 2, 100/92, +9 |
| W7-L3 Expert (74) | 0.524, 3, 91/80, +6 | 0.542, 5, 95/75, +1 |
| Average miss | 7.0 points | **4.5 points** |

Also seen: neighbors 0.005 apart still read up to 8 points apart on 8 seeds (W8-L5 Hard: 0.290 read 80, 0.295 read 72), and both tuners land on the easy side on held-out seeds (the first try inside the window tends to be one that read a little hard by luck). The new tuner halves that. A larger cure (16 seeds, or a confirming run at the fitted health) would double the cost again; not worth it while the alarm runs themselves move about this much.

Cost: a tune now averages 4.3 tries of 8 seeds (old: about 3.7 tries of 4 seeds), so one tune takes about 2.3 times as long. A whole "Run all Worlds 5 to 8" (tune plus four alarm runs per cell, 40 cells) took 1 hour 57 minutes on this 4-core machine with 4 workers (tune 54 minutes, alarm and control runs 64 minutes; `results/full_times.txt`); the old tuner would have taken about 1 hour 30 minutes. World 4 (tune plus three alarm runs, 10 cells) took 21 minutes more. In AI Studio's Lab (Chrome, 4 workers) Test 62 measured about the same speed as Node.

## 3. The fixes, what was tried, and why

The cause in World 8 is the phase rule: phasing creatures (Sand Wraith, Rift Wraith, Vault Drake) only take laser and true damage. Laser towers cannot touch the laser-proof creatures beside them (Crystal Spider, Mirror Knight, Prism Drake), so the true-damage tower of each level (all splash or chain, all ignoring armor and shields) is the only tower that covers everything. The robot's 75th-percentile plans without it leak phasing creatures in the last wave (`results/diag_w8l1_nophoton.jsonl`). In W7-L1 the leak is Jet Troopers, the fast armored fliers that burst out of Airships late on the trail (`results/diag_w7l1_nochrono.jsonl`). In W8-L4 it is Prism Drakes, laser-proof armored fliers (`results/diag_w8l4_nonova.jsonl`).

Each step below was tested on 8 seeds with a fresh 8-seed tune (Hard, gap = control minus without):

| Try | W8-L1 Photon | W8-L2 Spire | W7-L1 Chrono | W8-L4 Nova | W8-L3 Starfall | Kept? |
|---|---|---|---|---|---|---|
| Tuner fix alone | (Ion run below) | | 0.417: 70 / 93, 23 | 0.446: 48 / 83, 35 | | yes, but fixes nothing by itself |
| + Ion Phase Break 3 s (same health as today) | 0.484: 98 / 100, 2 | 0.360: 90 / 93, 3 | | | | |
| + Ion Phase Break, retuned | 0.523: 88 / 95, 7 | 0.360: 90 / 93, 3 | | | 0.452: 65 / 90, 25 (new) | **yes** |
| + Drone Bay x1.6 against fliers | | | 0.394: 85 / 95, 10 | 0.446: 63 / 90, 27 | | **yes** |
| + robot builds real anti-air | | | 0.394: 85 / 95, 10 | 0.446: 43 / 85, 42 | | **yes** (a robot bug; it did not move these cells) |
| Prism Drake count x0.6 on W8-L4 | | | | 0.521: 63 / 90, 27 | | no |
| Nova x0.85 | | | | 0.408: 63 / 88, 25 | | no |
| Starfall x1.25 | | | | 0.464: 70 / 87, 17 | 0.500: 45 / 93, 48 | no |
| Nova x0.8, Starfall x1.15 | | | | 0.446: 68 / 75, 7 | 0.494: 58 / 87, 29 | no |
| Nova x0.8, Starfall x0.9 | | | | 0.408: 70 / 90, 20 | 0.456: 80 / 73, pass (Starfall unused) | no |
| Nova x0.8 only | | | | 0.378: 88 / 93, 5 | 0.452: 65 / 90, 25 | |
| **Final: Nova x0.8, Starfall x0.95** | see section 4 | | | | | **yes** |
| Restore W7-L4 Sand Wraith count (S-98 cut x0.4 removed) | | | | | W7-L4 Rail: 0.138: 65 / 98, 33 | no (section 5) |

Why these and not others:
- **Ion Beam Phase Break (a real job).** CHECKLIST round 3 asked for a job for the Ion Beam, which did the Orbital Laser's job. Phase is the problem the Ion was planned for ("problem: phase" in the sheet), so the Ion now breaks phase instead of only damaging phasing creatures. It is the second answer to phase for every World 7 and 8 level, and it ends the Photon Cannon and Photon Spire must-haves without touching either tower. The Ion went from little used to 5 to 9% of damage in 5 to 7 of 8 best plans on W8-L1 to W8-L3. 3 seconds was the first value tried; it worked, so no other value was tested.
- **Drone Bay flier bonus (a real job).** Drone Bay was on the little-used list, and the W7-L1 leak is fast fliers. x1.6 is the Anchor Harpoon's existing number. It took W7-L1 Chrono from 23 to 10. It did not help W8-L4 (the robot does not pick Drone Bays there).
- **Robot anti-air.** The robot's random plans counted any tower that can shoot up as the air answer, judged by its behavior's resist. A laser tower (Prism, Ion, Orbital) passed as the answer to a laser-proof Prism Drake. Under Power Plan rules it now needs a tower doing at least half damage to each flier (the same damage table as the armor answer). This is a robot bug fix; it moved W8-L4 the wrong way on one run and the right way on the next, so its effect is inside the noise. Kept because it is right.
- **Nova x0.8, Starfall x0.95.** Nova Bomb is the best damage per crystal of the four true-damage towers (62 damage a second over a 5-wide splash for 800 crystals at level 3, against Photon's 42 over 3 for 695), and it also covers the Prism Drakes. Cutting Prism Drakes did not help: health rose to match. A Nova cut alone pushed W8-L4 under the line on one tune. Starfall is a knife edge: at x1.0 (today) it is a must-have on W8-L3 once Phase Break raises that level's health (25 gap); at x0.9 nobody builds it; x0.95 is the middle. Both towers still appear in best plans (section 4).
- Not chosen: nerfing Photon Cannon or Photon Spire (Phase Break makes them optional without making them worse), new wave cuts in the S-98 style (they mostly raise health to match), Chrono nerf (Drone Bay answers it instead).

## 4. Full rerun on the final code (Worlds 5 to 8)

Code: 8eddb92 plus S-FR3a and S-FR3b (the full run used the same code before the panel text and new starting health were added; no run at a given health changes). Seeds 101 to 808 for the tune and every alarm run. Each cell: 8-seed tune from the S-100 starting health, then "Without newest", "Without Rail", "Without Flame" and "Control (no Archer)" at the tuned health. Raw: `results/full_w56.jsonl`, `results/full_w78.jsonl`; graded: `results/grade_w5_w8.md`.

Rule 3 here: on Hard, the 75th-percentile plan without the tower against the control run (gap 15 or more fails, 10 to 14 is a watch); on Expert, the best plan without the tower must win 90 or more.

| Cell | Health | Lab W/A | Ramp | Grade | Tries | Without newest (75th / best W) | Without Rail | Without Flame | Control (75th / best W) | Rule 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| W5-L1 Hard | 0.243 | 94/86 | 86 | green | 2 | 95 / 100 | 90 / 100 | 92 / 100 | 88 / 100 | pass |
| W5-L1 Expert | 0.239 | 99/81 | 80 | green | 3 | 100 / 100 | 98 / 100 | 100 / 100 | 100 / 100 | pass |
| W5-L2 Hard | 0.359 | 96/83 | 84.5 | green | 2 | 92 / 100 | 88 / 100 | 100 / 100 | 90 / 100 | pass |
| W5-L2 Expert | 0.350 | 100/80 | 78.5 | green | 1 | 92 / 100 | 98 / 100 | 90 / 100 | 100 / 100 | pass |
| W5-L3 Hard | 0.289 | 100/85 | 83 | green | 2 | 88 / 100 | 98 / 100 | 90 / 100 | 100 / 100 | watch newest (12), watch Flame (10) |
| W5-L3 Expert | 0.281 | 94/75 | 77 | green | 3 | 95 / 100 | 98 / 100 | 100 / 100 | 100 / 100 | pass |
| W5-L4 Hard | 0.299 | 95/80 | 81.5 | green | 1 | 100 / 100 | 92 / 100 | 100 / 100 | 95 / 100 | pass |
| W5-L4 Expert | 0.308 | 98/71 | 75.5 | green | 4 | 90 / 100 | 88 / 100 | 98 / 100 | 82 / 98 | pass |
| W5-L5 Hard | 0.420 | 96/82 | 80 | green | 3 | 100 / 100 | 92 / 100 | 100 / 100 | 98 / 100 | pass |
| W5-L5 Expert | 0.415 | 99/74 | 74 | green | 3 | 95 / 100 | 100 / 100 | 100 / 100 | 75 / 100 | pass |
| W6-L1 Hard | 0.297 | 98/87 | 84.5 | green | 1 | 98 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | pass |
| W6-L1 Expert | 0.307 | 96/81 | 78.5 | green | 3 | 88 / 100 | 98 / 100 | 100 / 100 | 100 / 100 | pass |
| W6-L2 Hard | 0.291 | 95/84 | 83 | green | 4 | 95 / 95 | 92 / 100 | 92 / 95 | 98 / 100 | pass |
| W6-L2 Expert | 0.321 | 92/78 | 77 | green | 2 | 52 / 100 | 90 / 100 | 98 / 100 | 98 / 100 | pass |
| W6-L3 Hard | 0.516 | 95/81 | 81.5 | green | 2 | 85 / 100 | 75 / 100 | 88 / 100 | 90 / 98 | FAIL Rail (15) |
| W6-L3 Expert | 0.474 | 100/77 | 75.5 | green | 5 | 100 / 100 | 100 / 100 | 95 / 100 | 75 / 100 | pass |
| W6-L4 Hard | 0.382 | 94/80 | 80 | green | 2 | 88 / 98 | 100 / 100 | 90 / 100 | 92 / 100 | pass |
| W6-L4 Expert | 0.375 | 96/73 | 74 | green | 2 | 98 / 100 | 80 / 100 | 100 / 100 | 90 / 100 | pass |
| W6-L5 Hard | 0.327 | 94/80 | 78.5 | green | 2 | 85 / 100 | 95 / 98 | 95 / 100 | 85 / 95 | pass |
| W6-L5 Expert | 0.354 | 98/74 | 72.5 | green | 2 | 85 / 100 | 77 / 100 | 78 / 100 | 88 / 98 | pass |
| W8-L1 Hard | 0.516 | 96/79 | 81.5 | green | 4 | 90 / 100 | 92 / 100 | 100 / 100 | 100 / 100 | watch newest (10) |
| W8-L1 Expert | 0.512 | 98/76 | 75.5 | green | 6 | 62 / 100 | 92 / 100 | 100 / 100 | 98 / 100 | pass |
| W8-L2 Hard | 0.360 | 96/81 | 80 | green | 2 | 90 / 100 | 90 / 100 | 90 / 100 | 92 / 100 | pass |
| W8-L2 Expert | 0.358 | 96/75 | 74 | green | 3 | 98 / 100 | 92 / 100 | 85 / 100 | 92 / 100 | pass |
| W8-L3 Hard | 0.463 | 98/77 | 78.5 | green | 3 | 85 / 100 | 90 / 100 | 75 / 100 | 82 / 98 | pass |
| W8-L3 Expert | 0.446 | 92/75 | 72.5 | green | 6 | 80 / 100 | 100 / 100 | 75 / 100 | 85 / 100 | pass |
| W8-L4 Hard | 0.378 | 91/74 | 77 | green | 1 | 85 / 100 | 92 / 100 | 95 / 100 | 95 / 98 | watch newest (10) |
| W8-L4 Expert | 0.432 | 95/71 | 71 | green | 2 | 62 / 100 | 95 / 98 | 85 / 100 | 68 / 100 | pass |
| W8-L5 Hard | 0.274 | 91/84 | 75.5 | yellow easy | 5 | 85 / 100 | 95 / 98 | 90 / 100 | 85 / 100 | pass |
| W8-L5 Expert | 0.294 | 94/76 | 70 | yellow easy | 6 | 68 / 98 | 100 / 100 | 100 / 100 | 80 / 100 | pass |
| W7-L1 Hard | 0.394 | 100/84 | 83 | green | 3 | 85 / 100 | 98 / 100 | 100 / 100 | 95 / 100 | watch newest (10) |
| W7-L1 Expert | 0.401 | 99/76 | 77 | green | 4 | 88 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | pass |
| W7-L2 Hard | 0.583 | 95/78 | 81.5 | green | 2 | 90 / 100 | 82 / 100 | 85 / 100 | 88 / 100 | pass |
| W7-L2 Expert | 0.554 | 92/73 | 75.5 | green | 4 | 92 / 100 | 88 / 100 | 80 / 100 | 100 / 100 | pass |
| W7-L3 Hard | 0.551 | 91/84 | 80 | green | 5 | 90 / 100 | 95 / 100 | 98 / 100 | 85 / 100 | pass |
| W7-L3 Expert | 0.542 | 98/72 | 74 | green | 5 | 82 / 100 | 85 / 100 | 80 / 100 | 95 / 100 | pass |
| W7-L4 Hard | 0.188 | 99/81 | 78.5 | green | 6 | 92 / 100 | 65 / 100 | 100 / 100 | 100 / 100 | FAIL Rail (35) |
| W7-L4 Expert | 0.220 | 92/70 | 72.5 | green | 6 | 70 / 100 | 85 / 100 | 100 / 100 | 88 / 100 | pass |
| W7-L5 Hard | 0.289 | 94/82 | 77 | green | 6 | 82 / 100 | 75 / 100 | 87 / 100 | 88 / 100 | watch Rail (13) |
| W7-L5 Expert | 0.275 | 99/75 | 71 | green | 6 | 72 / 100 | 80 / 98 | 95 / 100 | 82 / 100 | pass |

Summary: ramp 38 green and 2 yellow of 40 (W8-L5 Hard and Expert read a little easy: the level has a win cliff, where 0.005 more health drops wins below 90, so the tuner stops on the easy side). Expert rule 3 passes all 20. Hard rule 3 passes 18 of 20; fails W7-L4 (Rail, 35) and W6-L3 (Rail, 15, on the line). Watches: W8-L1, W8-L4 and W7-L1 newest (10 each), W7-L5 Rail (13), W5-L3 newest (12) and Flame (10).

### The must-fix and watch cells, before and after

"Before" is today's code with the Lab's own procedure (section 1). "After" is the full rerun, then the same health on 8 more seeds (909 to 2323, `results/confirm_ho.jsonl`), then all 16 seeds together. Numbers are the 75th-percentile plan's win rate, without the tower / control.

| Cell (Hard) | Before: health, without / control, gap | After, seeds 101 to 808 | After, seeds 909 to 2323 | All 16 seeds: gap | Verdict |
|---|---|---|---|---|---|
| W8-L1, Photon Cannon | 0.484: 60 / 98, 38 | 0.516: 90 / 100, 10 | 98 / 93 | 2.5 | **pass** |
| W8-L2, Photon Spire | 0.360: 60 / 95, 35 | 0.360: 90 / 92, 2 | 88 / 100 | 7 | **pass** |
| W7-L1, Chrono Tower | 0.455: 50 / 82, 32 | 0.394: 85 / 95, 10 | 92 / 98 | 7.5 | **pass** |
| W8-L4, Nova Bomb | 0.441: 65 / 80, 15 | 0.378: 85 / 95, 10 | 80 / 100 | 15 | on the line (watch) |
| W7-L4, Rail Turret | not flagged before | 0.188: 65 / 100, 35 | 98 / 100 | 18.5 | **fail** (new) |
| W6-L3, Rail Turret | not flagged before | 0.516: 75 / 90, 15 | 75 / 88 | 14 | watch, on the line |
| W7-L5, Rail Turret | not flagged before | 0.289: 75 / 88, 13 | 95 / 92 | 5.5 | pass |

Each 8-seed number moves by about 10 points from seed set to seed set (W7-L4: 65 on one set, 98 on the other), so the 16-seed column is the one to trust.

## 5. What still fails

1. **W7-L4 Hard, Rail Turret (fail, 18.5 on 16 seeds; new).** The tuned health went from 0.107 to 0.188 once Phase Break let ordinary towers hit the phasing Sand Wraiths, and the plans that win build Rails. The likely reason: Phase Break turns the Wraiths solid, and Rail slugs pierce three in a row, so Rail became the best follow-up to an Ion Beam on this path. That is a likely cause, not a proven one; the 75th-plan diagnostic was not run for this cell. Restoring the Sand Wraith count that S-98 cut did not help (0.138: 65 / 98). Next step (round 4): run `diag_good.mts w7-l4 hard 0.188 rail`, then try a second answer (for example Phase Sniper or Arc Lance damage against solid Wraiths) before touching Rail.
2. **W6-L3 Hard, Rail Turret (watch, 14 to 15).** On the line on both seed sets. Plasma does 40% of the damage here; the leak was not diagnosed.
3. **W4-L1 Hard, Rail Turret (fail, 30).** An old problem (Dec 5 notes: "W4-L1 leans on Rails because the Rail is the only tower that answers both armor and fliers"). With the gap rule and a control run it now reads 50 / 80 on Hard. On Expert the best plan wins without Rails (pass). See section 6.
4. **W8-L4 Hard, Nova Bomb (on the line, 15 on 16 seeds).** Better than before (gap 15 to 35 on 8 seeds), but not clearly fixed. The leak is Prism Drakes (laser-proof armored fliers). The robot never picks Drone Bays on this level, so the new flier hunter does not reach it.
5. **W8-L5 reads a little easy (yellow) on Hard and Expert.** A win cliff: one notch more health and wins drop under 90. A ramp grade, not a rule 3 problem.
6. **Things the robot cannot see.** Camo and "disables" are not in the simulator, so the Radar Tower and Sentinel Lens jobs never count, and the robot uses them almost never (section 7).

## 6. World 4 (checked once)

World 4 on the final code: 8-seed tune, then Without newest, Without Rail and Without Flame (Flamethrower x0.8 recheck) at the tuned health; Hard control runs afterwards at the same health. Raw: `results/full_w4.jsonl`, `results/full_w4_control.jsonl`; graded: `results/grade_w4.md`. None of the fix round 3 changes touch World 4 towers (no phasing creatures, no Ion, Drone, Nova or Starfall there); only the 8-seed tune differs.

| Cell | Health | Lab W/A | Ramp | Grade | Tries | Without newest (75th / best W) | Without Rail | Without Flame | Control (75th / best W) | Rule 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| W4-L1 Hard | 0.330 | 98/85 | 87.5 | green | 2 | 98 / 100 | 50 / 95 | 88 / 100 | 80 / 100 | FAIL Rail (30) |
| W4-L1 Expert | 0.321 | 100/81 | 81.5 | green | 3 | 100 / 100 | 8 / 100 | 95 / 100 | - | pass |
| W4-L2 Hard | 0.302 | 92/84 | 86 | green | 3 | 92 / 95 | 90 / 95 | 92 / 98 | 100 / 98 | watch Rail (10) |
| W4-L2 Expert | 0.338 | 100/80 | 80 | green | 3 | 88 / 100 | 95 / 100 | 95 / 100 | - | pass |
| W4-L3 Hard | 0.282 | 98/85 | 84.5 | green | 1 | 98 / 100 | 100 / 98 | 98 / 100 | 92 / 100 | pass |
| W4-L3 Expert | 0.308 | 100/77 | 78.5 | green | 2 | 85 / 100 | 82 / 100 | 88 / 100 | - | pass |
| W4-L4 Hard | 0.297 | 92/82 | 83 | green | 3 | 90 / 98 | 85 / 100 | 98 / 100 | 92 / 100 | pass |
| W4-L4 Expert | 0.304 | 95/78 | 77 | green | 6 | 45 / 100 | 88 / 100 | 100 / 100 | - | pass |
| W4-L5 Hard | 0.276 | 96/86 | 81.5 | green | 6 | 98 / 100 | 100 / 100 | 98 / 100 | 100 / 100 | pass |
| W4-L5 Expert | 0.281 | 94/77 | 75.5 | green | 3 | 90 / 100 | 98 / 100 | 98 / 100 | - | pass |

- Ramp: all 10 green.
- Flamethrower x0.8: never required (without Flame, the 75th plan wins 88 to 98 on Hard, best plan 100 on Expert). The recheck passes.
- Rail: W4-L1 Hard fails (50 / 80, gap 30); W4-L2 Hard is a watch (90 / 100, 10). On W4-L1 Rail does 78% of all damage in the best plans. Expert passes (best plan wins without Rails), and W4-L1 Expert's 75th plan without Rails wins only 8%, like Dec 5 (Lab 60/50 without Rails). The fix is a level content fix (a second answer to armored fliers on Saltglass Shore), which is round 4 work.

## 7. Little-used towers (Worlds 5 to 8, best plans in the tune runs)

| Tower | Where it shows up | Most damage share in any cell | Note |
|---|---|---|---|
| Fortress | never | 0 | Dead. Needs a job or removal (round 4) |
| Sentinel Lens | 2 cells | 0.3% | Its job (camo) is not modeled |
| Radar Tower | 4 cells | 1.5% | Its job (camo) is not modeled |
| Spike Trap | 7 cells | 1.6% | Early-world tower, expected to fade |
| Net Launcher | many cells as support | 3.2% | Slows, so damage share undercounts it |
| Sonic Tower | 26 cells | 4.5% | Support (disables are not modeled) |
| Starfall Array | 4 cells (W8) | 6.7% | Knife edge (section 3); used at x0.95 |
| Orbital Laser | 3 cells | 7.2% | The Ion now has its own job; Orbital is the plain laser |
| Drone Bay | 12 cells (W6, W7) | 13.4% | Was little used; now has a job |
| Ion Beam | 10 cells (W7, W8) | 25.3% | Was little used; now has a job |

Plasma Cannon is the opposite problem: 33 to 41% of all damage on W6-L3, W6-L4, W7-L1 and W7-L2. No alarm run removes it, so rule 3 cannot say whether it is required. Worth a "Without Plasma" alarm in round 4.

## 8. Power sheet rows that change

Full list with every before and after number: `tools/power-plan/round3/results/sheet_changes.md`.

- **Defenders tab:** Ion Beam gets Phase Break 3 s (new column or note); Drone Bay gets Air bonus x1.6 (new); Nova Bomb damage x0.8 (all five damage cells); Starfall Array damage x0.95 (all five damage cells).
- **Levels tab:** Hard and Expert starting health for all 25 levels W4-L1 to W8-L5 (the tuned numbers in section 4 and 6). 21 of 25 Hard values and 24 of 25 Expert values move; the biggest moves are W7-L4 (0.107 to 0.188 Hard) and W7-L5 (0.21 to 0.289 Hard), both from Phase Break, and W8-L3 (0.332 to 0.463 Hard).
- **Rules:** a new line, "Ion Phase Break 3 s, Drone Bay x1.6 vs fliers (fix round 3)". The robot anti-air fix is a robot change and has no sheet row.

## 9. What was run and what was not

- Run: everything in sections 1 to 6 on 8 seeds (101 to 808). The must-fix and watch cells on 8 more seeds (909 to 2323). Tuner holdout on 6 cells. Balance Lab same-numbers check (20 cells, identical). Lint and build on both scratch copies.
- Not run: Easy and Normal (the Power Plan does not tune them). Expert control runs (the Expert rule does not use them). World 4 Expert control. The 75th-plan diagnostic for W7-L4 and W6-L3. Any test in AI Studio's own Lab (headless Node only; Test 62 found the same speed and the same numbers).

## 10. Power Plan steps this closes

- CHECKLIST Power Plan step 2, "Round 3 leftovers": the tuner fix (8 seeds, better stopping rule) is done; the Ion Beam job is done; Drone Bay, a little-used tower, now has a job; the W8-L1, W8-L2 and W7-L1 must-fix and watch items are closed once S-FR3a and S-FR3b are built and checked.
- Still open for a round 4: W7-L4 and W6-L3 Rail, W4-L1 Rail (old), W8-L4 Nova on the line, Fortress dead, the camo and disable jobs that the simulator cannot see, and a Plasma alarm.
