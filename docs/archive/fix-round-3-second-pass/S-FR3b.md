> **Second pass, not built (Dec 7).** Two Claude sessions ran fix round 3 at the same time. The prompt of record is **S-127** (report `docs/balance-sweeps/2026-12-07-fix-round-3.md`, code `studio-code/S-127/`). This folder holds the other pass. Do not run its prompts (S-FR3a, S-FR3b): they change the same files as S-127 and set different starting health. Its findings feed fix round 4 (see CHECKLIST.md).

## S-FR3b: Ion Beam Phase Break, Drone Bay hunts fliers, robot anti-air, Nova and Starfall, new starting health (Lab only)

Status: not built, replaced by S-127
Prewritten code: yes (tested on Studio 8eddb92 with S-FR3a applied; folder studio-code/S-FR3b/)
Goes with: CHECKLIST Power Plan step 2, "Round 3 leftovers"; fix round 3 (docs/balance-sweeps/2026-12-07-fix-round-3.md, sections 3 to 7). Run after S-FR3a.

Why: In World 8 each new laser-like tower (Photon Cannon, Photon Spire, Nova Bomb) was a tower the robot had to build or lose, and Chrono Tower was the same in World 7. That breaks Power Plan rule 3 (no tower carries a world). The cause is the phase rule: only laser and true-damage towers can hit phasing creatures. This gives the Ion Beam a real job (Phase Break: a phasing creature it hits stays solid for 3 seconds, so every tower can hit it) and the Drone Bay a real job (x1.6 damage to fliers, the Anchor Harpoon's number). It fixes a robot bug that counted a laser tower as the air answer to a laser-proof flier, trims Nova Bomb (x0.8) and Starfall Array (x0.95), and stores the new tuned starting health for Hard and Expert in Worlds 4 to 8. On the full rerun, W8-L1, W8-L2 and W7-L1 pass rule 3 and W8-L4 sits on the line. Expert passes everywhere. Two cells still fail (W7-L4 and W6-L3, Rail Turret), and W4-L1 Hard shows Rail carrying the level; those need their own fix.

PASTE INTO AI STUDIO:

```
Task S-FR3b: Lab only. Give the planned Ion Beam and Drone Bay their own jobs, fix the robot's anti-air check, trim Nova Bomb and Starfall Array, and store new starting health for Worlds 4 to 8 Hard and Expert. Do only this task. S-FR3a must already be applied.

Files to change: src/balance/sim.ts, src/balance/bot.ts, src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts, src/balance/powerPlanRunner.ts and src/components/PowerPlanPanel.tsx (only the edits below), BUILD.md and docs/SESSION-LOG.md.
Leave alone: labRunner.ts, labTypes.ts, labWorker.ts, labExtras.ts, readingExtras.ts, powerPlanPool.ts, keepAwake.ts, sizeCheck.ts, BalanceLabScreen.tsx, every live game file (Worlds 1 to 3 towers, creatures, levels and words), speech checking, Spanish supports and save data. The real game must not change in any way. Nothing a student sees may change.

The rule for checking: every Balance Lab cell (Worlds 1 to 3) gives exactly the same numbers as before, to the last digit. Power Plan numbers change on purpose. Size Check numbers change only for Nova Bomb, Starfall Array and Drone Bay.

1. Claude wrote and tested these edits. Open studio-code/S-FR3b/ in jimmaoscott-lang/rift-runners (main branch) and apply them exactly, in this order:
   a. sim.ts.edits.txt (4 edits) to src/balance/sim.ts.
   b. bot.ts.edits.txt (5 edits) to src/balance/bot.ts.
   c. plannedDefs.ts.edits.txt (9 edits) to src/balance/planned/plannedDefs.ts.
   d. plannedLevels.ts.edits.txt (1 edit) to src/balance/planned/plannedLevels.ts.
   e. powerPlanRunner.ts.edits.txt (1 edit) to src/balance/powerPlanRunner.ts.
   f. PowerPlanPanel.tsx.edits.txt (1 edit) to src/components/PowerPlanPanel.tsx.
   Each edit says: find this exact text (it appears once), replace it with this exact text. Do not retype, reorder, rename or "improve" anything. If a FIND text is not in the file, stop and tell Mr. Scott. S-FR3b.patch shows the same changes as one diff, for reference only. HASHES.txt lists the sha256 of each file after the edits.

2. What the edits do (for your notes, do not add anything else):
   - sim.ts: a Lab tower may have breaksPhase (seconds). With the Power Plan rules on, a phasing creature hit by that tower stays solid for that many seconds, so every tower can hit it.
   - bot.ts: with the Power Plan rules on, the robot values a phase breaker against phasing creatures, counts a tower's air bonus against fliers, and needs an air answer that does at least half damage to each flier.
   - plannedDefs.ts: Ion Beam breaksPhase 3; Drone Bay airBonus 1.6; Nova Bomb damage x0.8 (L1 154.9, L2 223.0, L3 309.8, Supernova 339.3, Nova Shell 516.3); Starfall Array damage x0.95 (L1 29.1, L2 41.8, L3 58.0, Meteor Rain 61.3, Star Spear 122.5).
   - plannedLevels.ts: new Hard and Expert starting health for W4-L1 to W8-L5 (the fix round 3 tuned numbers). Easy and Normal do not change.
   - powerPlanRunner.ts: the "Rules:" line of Copy results names Ion Phase Break 3 s and Drone Bay x1.6 vs fliers.
   - PowerPlanPanel.tsx: saved Power Plan results move to keys ending in _fr3b, so old saved numbers are not mixed in.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-FR3b: Lab only. Ion Beam Phase Break (3 s), Drone Bay x1.6 vs fliers, robot anti-air check, Nova Bomb x0.8, Starfall Array x0.95, new Hard and Expert starting health for Worlds 4 to 8 (fix round 3). Worlds 1 to 3 unchanged." Add to BUILD.md under the Balance Lab notes: "Planned towers (fix round 3, S-FR3b): Ion Beam breaks phase (a phasing creature it hits is solid for 3 seconds); Drone Bay does x1.6 damage to fliers; Nova Bomb damage x0.8; Starfall Array damage x0.95. Under the Power Plan rules the robot's air answer must do half damage or more to each flier." In BUILD.md Mr. Scott's decisions list add: "Lab only for now: Ion Beam Phase Break and Drone Bay flier bonus are planned tower jobs; whether they reach the real game waits for Mr. Scott (Claude, fix round 3, Dec 7, 2026)."

4. Sync now (with S-FR3a if it is not synced yet). This prompt changes six files.

Done when:
- Lint and build pass.
- Power Plan tab, W8-L1 Hard, Tune to ramp from the default health: the default is now 0.516; one try, 96W/79A; chosen 0.516.
- Power Plan tab, W8-L1 Hard, health 0.516, "Without Photon Cannon": Lab 95W/70A, 75th 90. "Control (no Archer)" at 0.516: Lab 100W/86A, 75th 100.
- Power Plan tab, W7-L4 Hard, health 0.188, "Without Rail": Lab 83W/73A, 75th 65 (a known open problem, listed so Claude can check the numbers).
- Copy results shows a "Rules:" line ending with "Ion Phase Break 3 s, Drone Bay x1.6 vs fliers (fix round 3)".
- Balance Lab, W3-L5, all four difficulties, Lab seed 101: exactly the same as before (Easy Lab 100W/88A, Normal 100/100, Hard 100/100, Expert 100/91).
- The game plays exactly as before. Nothing new shows on any student screen.
```

CLAUDE TESTS AFTER:
- The six files in the synced Studio equal `studio-code/S-FR3b/HASHES.txt` (sha256). No other src file changed.
- Same numbers, Balance Lab: `tools/lab-speed/lab_cells.mts` hashes for W1-L1, W2-L5, W3-L4, W3-L5, W3-L6 at Lab seed 101, all difficulties, equal 8eddb92 (`tools/power-plan/round3/results/lc_base.txt`; checked identical on the tested files in `lc_fr3b_final.txt`).
- Power Plan, seeds 101 to 808: `pp_par.mts one w8-l1 hard tune 0` gives 0.516, one try, sha 5a887b48f311bbcd; `pp_par.mts one w8-l1 hard no_newest 0.516` gives sha 8a06dc28f6f2884e; `one w8-l1 hard control 0.516` sha 7621b1ea15d581a4; `one w7-l4 hard no_rail 0.188` sha d39184e925be9d24.
- Optional: rerun "Run all Worlds 5 to 8" in the Lab and compare with `tools/power-plan/round3/results/full_w56.jsonl` and `full_w78.jsonl` (same code, same seeds, so the tuned healths should match).
