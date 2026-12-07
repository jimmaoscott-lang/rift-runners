> **Second pass, not built (Dec 7).** Two Claude sessions ran fix round 3 at the same time. The prompt of record is **S-127** (report `docs/balance-sweeps/2026-12-07-fix-round-3.md`, code `studio-code/S-127/`). This folder holds the other pass. Do not run its prompts (S-FR3a, S-FR3b): they change the same files as S-127 and set different starting health. Its findings feed fix round 4 (see CHECKLIST.md).

## S-FR3a: Tune to ramp on 8 seeds, with better aiming (Lab only)

Status: not built, replaced by S-127
Prewritten code: yes (tested on Studio 8eddb92; folder studio-code/S-FR3a/)
Goes with: CHECKLIST Power Plan step 2, "Round 3 leftovers"; fix round 3 (docs/balance-sweeps/2026-12-07-fix-round-3.md, section 2). Run before S-FR3b.

Why: Tune to ramp ran on 4 seeds and stopped at the first try within 5 points of the target. Two healths 0.01 apart could read 10 points apart, so four of the 40 tuned healths in the Dec 6 run were too easy, and every alarm run for those levels used the too-easy health. On 8 seeds with a tighter stop and a fitted aim, the tuned health missed the target by 4.5 points on average when checked on 8 fresh seeds (the old tuner: 7.0). A tune takes about twice as long. Every other Power Plan number stays the same.

PASTE INTO AI STUDIO:

```
Task S-FR3a: make the Power Plan's Tune to ramp use 8 seeds and aim better. Lab only. Do only this task.

Files to change: src/balance/powerPlanRunner.ts and src/components/PowerPlanPanel.tsx (only the edits below), BUILD.md and docs/SESSION-LOG.md.
Leave alone: sim.ts, bot.ts, labRunner.ts, labTypes.ts, labWorker.ts, labExtras.ts, readingExtras.ts, powerPlanPool.ts, keepAwake.ts, sizeCheck.ts, everything in src/balance/planned/, BalanceLabScreen.tsx, every level, tower, creature and word, speech checking, Spanish supports and save data. The real game must not change in any way. Nothing a student sees may change.

The rule for checking: every Power Plan run that is not a Tune must give exactly the same numbers as before, to the last digit. Only Tune to ramp results change. The Balance Lab and the Size Check do not change at all.

1. Claude wrote and tested these edits. Open studio-code/S-FR3a/ in jimmaoscott-lang/rift-runners (main branch) and apply them exactly, in order:
   a. studio-code/S-FR3a/powerPlanRunner.ts.edits.txt (4 edits) to src/balance/powerPlanRunner.ts.
   b. studio-code/S-FR3a/PowerPlanPanel.tsx.edits.txt (3 edits) to src/components/PowerPlanPanel.tsx.
   Each edit says: find this exact text (it appears once), replace it with this exact text. Do not retype, reorder, rename or "improve" anything. If a FIND text is not in the file, stop and tell Mr. Scott. studio-code/S-FR3a/S-FR3a.patch shows the same changes as a diff, for reference only.

2. What the edits do (for your notes, do not add anything else): Tune to ramp uses the 8 alarm seeds (POWER_PLAN_SEEDS now equals POWER_PLAN_ALARM_SEEDS); a try ends the tune early only within 2.5 points of the target (POWER_PLAN_TUNE_STOP_WITHIN); once tries on both sides of the target exist, the next health comes from a straight line fitted through the tries near the target, kept between the easy and hard tries; the tune stops if the next health was already tried. Saved Power Plan results move to new storage keys ending in _fr3a, so an old batch with 4-seed healths is not resumed.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-FR3a: Power Plan Tune to ramp uses 8 seeds, stops only within 2.5 points of the target and aims with a line fitted through its tries (fix round 3). Other Power Plan runs unchanged." Add to BUILD.md under the Balance Lab notes: "Power Plan Tune to ramp (fix round 3, S-FR3a): 8 seeds (the alarm seeds), up to 6 tries, stops early only within 2.5 points of the ramp target, aims with a line fitted through the tries within 20 points of the target, never reruns a health. A tune takes about 2.3 times as long as the 4-seed tune; a full Worlds 5 to 8 run about a quarter longer." In BUILD.md Mr. Scott's decisions list add: "Power Plan tunes on 8 seeds; a full Worlds 5 to 8 run takes about 2 hours, a quarter longer than before (Claude, fix round 3, Dec 7, 2026)."

4. Sync with the next prompt (S-FR3b). This prompt changes two files.

Done when:
- Lint and build pass.
- Power Plan tab, W8-L1 Hard, health 0.484, "Without Photon Cannon": Lab 80W/62A, 75th 60, exactly as before this change.
- Power Plan tab, W5-L3 Hard, Tune to ramp from the default health (0.268): tries 0.268 (100W/91A) then 0.289 (100W/85A), chosen 0.289, Lab 100W/85A. The progress bar counts 8 seeds a try.
- The panel text says "8-seed tune, then 8-seed alarms & control".
- The Balance Lab, the Size Check and the game work exactly as before.
```

CLAUDE TESTS AFTER:
- powerPlanRunner.ts and PowerPlanPanel.tsx in the synced Studio equal the tested files: sha256 ef1878dd2ed1fa8e7f79d4ac75dcc6893329a62c81e47ffd3e75abe22ec023ce and d36a026f2438db589b73a1ab7c5e430e2692fa12e26ec524908d63ba342e5124 (if S-FR3b is synced too, compare against the S-FR3b hashes instead). No other src file changed.
- Same numbers: `tools/power-plan/round3/pp_par.mts one w8-l1 hard no_newest 0.484` with SEEDS=101,...,808 gives sha 253342a7ab27e0c6 (unchanged from 8eddb92).
- Tune: `pp_par.mts one w5-l3 hard tune 0` gives health 0.289, Lab 100/84.8, sha 80a1af4213518404; `pp_par.mts one w6-l2 expert tune 0` gives 0.296, Lab 95/76.1, sha 5aad51162867412b (tested with the tuner change alone).
- Balance Lab: `tools/lab-speed/lab_cells.mts` hashes for W1-L1, W2-L5, W3-L4, W3-L5, W3-L6 at Lab seed 101 equal 8eddb92 (`tools/power-plan/round3/results/lc_base.txt`).
