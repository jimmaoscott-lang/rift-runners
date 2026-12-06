# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

Finished and cancelled prompts are in `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`. Do not run them again.
Archived: S-101, S-102, S-103 (both versions), S-104, S-105, S-01, S-02, S-03, S-04, S-05, S-06, S-07, S-08, S-09, S-10, S-11, S-12, S-13, S-14, S-15, S-16, S-21, S-22, S-24, S-26, S-27, S-28, S-30, S-31, S-32, S-33, S-34, S-36, S-37, S-38, S-39, S-40, S-41, S-42, S-56, S-56b, S-57, S-58, S-59, S-60, S-61, S-62, S-63, S-64, S-65, S-66, S-67, S-77, S-78, S-79, S-80, S-81, S-82, S-83, S-84, S-85, S-86, S-87.

## Template

```
S-##: <title>
Status: ready | sent | built | tested
Goes with: CHECKLIST step, test report problem number

PASTE INTO AI STUDIO:
<the prompt>

CLAUDE TESTS AFTER:
<what Claude checks in the next session>
```

---

## S-114: Clean up the background music buzz

Status: ready
Goes with: Test 55 problem 1 (buzz in the background music, reported by Mr. Scott Dec 6)

Run this on its own, before or after any batch. It touches one function in one file.

PASTE INTO AI STUDIO:

```
Task S-114: Remove the buzz from the background music. Touch only src/lib/audio.ts, and inside it only the functions setMusic and applyMusicGain. Do not touch sound effects (the sfx function, the noise buffer, the effects compressor), voice playback, phonics clips, speech checking, Spanish supports, the Settings sliders or save data. Do not change where setMusic is called from.

Why: the music is a drone built from very low tones (73 Hz triangle wave, plus 110, 147 and 175 Hz). A low triangle wave sounds buzzy by itself, and laptop and Chromebook speakers cannot play tones that low, so they rattle. The tones are also detuned against each other, which adds a wobble. Turning the music down hides it; we want it clean at every volume.

Make these exact changes in setMusic:
1. Every music oscillator is type 'sine'. No triangle, square or sawtooth.
2. Raise the notes one octave. Calm: [146.83, 220.00, 293.66]. Battle: [146.83, 220.00, 293.66, 349.23].
3. Remove the detune. Every oscillator has detune 0.
4. Give each oscillator its own gain node before the filter, at these levels: first note 1.0, second 0.7, third 0.5, fourth 0.35.
5. Add a highpass filter at 110 Hz (Q 0.7) in front of the existing lowpass filter. Change the lowpass to 900 Hz for calm and 1200 Hz for battle, Q 0.7. Chain: oscillators, their gain nodes, highpass, lowpass, music gain, ctx.destination.
6. Stopping old music must not click. When setMusic switches mood or turns music off, fade the old music gain to 0 with setTargetAtTime(0, now, 0.08), stop its oscillators at now + 0.4 seconds, and disconnect its nodes after they stop (use the oscillator onended event). The new music starts at gain 0.0001 and fades up through applyMusicGain as it does today.

In applyMusicGain:
7. Change the music ceiling from 0.085 to 0.06 (higher notes sound louder at the same level). Keep the ducking rules exactly as they are (duck level 1 = 30 percent, level 2 = silent).

Keep: music volume 0 means silent; the Music slider in Settings changes the music right away; ducking during voice lines still works; calm and battle music still switch at the same moments.

Housekeeping: run npm run lint and npm run build, and add an entry to docs/SESSION-LOG.md in your repo. No BUILD.md change is needed.

Done when:
- Background music plays on the title screen and in battle with no buzz or rattle, with Music at 10 and device volume high.
- Every music oscillator is a sine wave and the lowest music note is 146.83 Hz.
- No click or pop when a battle starts, when a battle ends, or when you leave to the map.
- Music slider at 0 is silent; at 10 it is clearly audible but softer than voice.
- Voice lines still lower the music while they play.
- Sound effects sound the same as before.
- npm run lint and npm run build pass.
```

CLAUDE TESTS AFTER:
- Read setMusic and applyMusicGain: all sines, notes and gains as listed, highpass 110 Hz, lowpass 900/1200, ceiling 0.06, fade-out then stop.
- Render the calm and battle music offline (OfflineAudioContext in headless Chrome) and check that nothing below 120 Hz carries real energy and nothing above 1.5 kHz either.
- Check no other function in audio.ts changed (diff).
- Mr. Scott checks by ear on a Chromebook: Music at 10, no buzz, no clicks between screens.

---

## Lab speed prompts S-108 to S-113 (from Fable review 2)

Source: `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md` (Fable, Dec 6) and Claude's repeat of its checks (Test 54 in `docs/STUDIO-TESTS.md`). Exact scratch edits are in `tools/lab-speed/fast_patch.py` and `tools/lab-speed/par_patch.py`.

The one rule for all six: **same inputs, same numbers.** These prompts make the Balance Lab faster. They must not move a single number the Lab prints. Claude checks every result field against the old code after each sync.

Order: run these after the W3-L5 prompts S-106 and S-107 are synced (they touch different files, so they cannot collide). **Batch A** is S-108, S-109, S-110 (all in `src/balance/sim.ts`). Sync once after S-110. Claude checks numbers. **Batch B** is S-111, S-112, S-113 (the Power Plan uses every processor core, and the tab stays awake). Run Batch B after Claude passes Batch A. Run both before fix round 3, so fix round 3's 8-seed runs are fast.

Not included (Claude's call, Dec 6): speedup F (trail search starts at the last piece; gain was within noise on Power Plan runs), the early stop for break-even health (prints the same label but plays fewer battles, so it breaks "same number of rolls"), exact-repeat battle lookup (1 to 2%), and splitting one robot search across workers (large change to bot.ts, little gain once S-112 is in). The main Lab tab (built levels) gets its own worker pool later if Mr. Scott wants it.

---

## S-108: Lab speed 1: stop copying tower stats; creatures keep their own data (Lab only)

Status: ready
Goes with: Fable Lab speed review 3.2 A and B; CHECKLIST Lab speed

PASTE INTO AI STUDIO:

```
Task S-108: Make the Balance Lab's battle step faster. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, labRunner.ts, powerPlanRunner.ts, any level, tower, creature, word, speech checking, Spanish supports or save data. The real game (CanvasBattleEngine.ts) must not change. Nothing a student sees may change.

The rule: every number the Lab prints must stay exactly the same, to the last digit. Do not reorder any math, change any formula, round anything, or "tidy" nearby code.

1. Stop copying tower stats. In sim.ts, function getDefenderStats, change
      return { ...cfg.spec[def.spec].stats };
   to
      return cfg.spec[def.spec].stats;
   and change
      return { ...cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)] };
   to
      return cfg.levels[Math.min(def.level - 1, cfg.levels.length - 1)];
   Put this comment on the line above the function:
      // Returns the tower data's own stats object. Read only: never write to it.
   Then check: nothing in sim.ts may ever write to the object getDefenderStats returns (for example st.range = ..., st.dmg *= ...). Today nothing does. Do not add any.

2. Each creature keeps its own data record.
   a. In the CreatureRuntime interface, add this line right after "type: CreatureType;":
      cfg: SimExtraCreatureDef;
   b. In spawnCreature, the creature object (const cr: CreatureRuntime = { ... }) gets "cfg," on the line right after "type,". The local variable cfg already holds this.getCreatureDef(type) there.
   c. Replace every this.getCreatureDef(X.type), where X is a creature (cr, a, b, o, c, v, cand or primary), with X.cfg. There are 19 of them, including the one inside isCreatureFlying. Examples:
      this.getCreatureDef(cr.type).slowResist   becomes   cr.cfg.slowResist
      const aCfg = this.getCreatureDef(a.type);  becomes   const aCfg = a.cfg;
   d. Leave these 3 alone: this.getCreatureDef(grp.type) (two places, grp is a wave group) and this.getCreatureDef(type) inside spawnCreature.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add this line to BUILD.md under the Balance Lab notes: "sim.ts getDefenderStats returns the data's own stats object (read only, S-108). Creatures carry cfg from spawnCreature."

Done when: lint and build pass; the Balance Lab tab still runs a level and the Power Plan tab still runs a Tune to ramp; the game itself plays the same. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: diff of sim.ts matches fast_patch.py A and B; `lab_cells.mts` hashes at seeds 101 and 202 identical to the unchanged copy; golden check identical; W4-L1 Expert and W8-L1 Hard Tune to ramp hashes identical.

---

## S-109: Lab speed 2: faster range checks with the same answers (Lab only)

Status: ready
Goes with: Fable Lab speed review 3.2 C

PASTE INTO AI STUDIO:

```
Task S-109: Faster "is this creature in range" checks in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. Do not touch bot.ts, the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. In sim.ts, add these two functions just above the line "class HeadlessBattleSim {". Copy them exactly, including the 1.000001 and 0.999999 numbers and the Math.hypot fallback lines. The fallback is what keeps the answers identical; never remove it.

// Same answer as Math.hypot(dx, dy) <= r (r must be 0 or more). The squared test settles every case
// except a hair-thin band at the edge, where the original Math.hypot test decides.
function within(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) <= r;
}
// Same answer as Math.hypot(dx, dy) < r.
function withinStrict(dx: number, dy: number, r: number): boolean {
  const d2 = dx * dx + dy * dy;
  const r2 = r * r;
  if (d2 > r2 * 1.000001) return false;
  if (d2 < r2 * 0.999999) return true;
  return Math.hypot(dx, dy) < r;
}

2. Inside these three functions only: castHeroPower, maybeCastHeroPowers and stepWaveTick, replace
      Math.hypot(A, B) <= R     with   within(A, B, R)
      Math.hypot(A, B) < 150    with   withinStrict(A, B, 150)
   Keep A, B and R exactly as written. There are 23 places: 21 with "<=" and 2 with "< 150". Example:
      Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
   becomes
      within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
   Do not change any other Math.hypot in the file: the placement checks near the top (the "< 70", "< 76", "< 46", "< 72", "< 78", "< 48" ones) and any Math.hypot that works out a distance or a direction stay as they are.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "sim.ts range checks use within() and withinStrict() (S-109). They must keep the Math.hypot fallback."

Done when: lint and build pass; sim.ts has 21 within( calls and 2 withinStrict( calls inside the three functions; the Balance Lab and Power Plan tabs still run. Do not sync yet (sync after S-110).
```

CLAUDE TESTS AFTER: count of within/withinStrict calls (21 and 2) and the helper text; same number checks as S-108.

---

## S-110: Lab speed 3: trail directions worked out once; step helpers become methods (Lab only)

Status: ready
Goes with: Fable Lab speed review 3.2 E and D

PASTE INTO AI STUDIO:

```
Task S-110: Two more speedups in the Balance Lab's battle step. Lab only, no change to any result. Touch only src/balance/sim.ts. bot.ts has its own copy of the path class: leave bot.ts alone. Do not touch the real game (CanvasBattleEngine.ts), levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Lab prints must stay exactly the same, to the last digit.

1. SmoothPath (in sim.ts) works out each trail piece's direction once.
   a. Next to "private cumLen: number[] = [];" add four lists:
      private segDx: number[] = [];
      private segDy: number[] = [];
      private segTx: number[] = [];
      private segTy: number[] = [];
   b. At the end of the constructor, after "this.totalLen = Math.max(1, acc);", add:
      for (let i = 0; i < this.samples.length - 1; i++) {
        const dx = this.samples[i + 1].x - this.samples[i].x;
        const dy = this.samples[i + 1].y - this.samples[i].y;
        const d = Math.hypot(dx, dy) || 1;
        this.segDx.push(dx);
        this.segDy.push(dy);
        this.segTx.push(dx / d);
        this.segTy.push(dy / d);
      }
   c. In pointAt, keep the search for lo and hi and the frac line exactly as they are. Replace the part from "const a = this.samples[lo];" to the end of the return statement with:
      const a = this.samples[lo];
      if (hi !== lo + 1) {
        // Only possible on a path with a single sample; keep the original arithmetic.
        const b = this.samples[hi];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const d = Math.hypot(dx, dy) || 1;
        return { x: a.x + dx * frac, y: a.y + dy * frac, tx: dx / d, ty: dy / d };
      }
      return {
        x: a.x + this.segDx[lo] * frac,
        y: a.y + this.segDy[lo] * frac,
        tx: this.segTx[lo],
        ty: this.segTy[lo],
      };

2. The two small helper functions made inside stepWaveTick on every step become ordinary methods.
   a. Delete the two arrow functions "const tagNewProjectiles = () => { ... };" and "const mergeSplitChildren = () => { ... };" from inside stepWaveTick.
   b. Add these two methods to the class, just above "private stepWaveTick(dt: number)":
      private tagNewProjectiles(prevDef: DefenderRuntime | null, projStartIdx: number): void {
        if (!prevDef) return;
        for (let i = projStartIdx; i < this.projectiles.length; i++) {
          this.projectiles[i].owner = prevDef;
        }
      }

      private mergeSplitChildren(allCreatures: CreatureRuntime[]): void {
        if (this.creatures !== allCreatures) {
          for (const c of this.creatures) {
            if (!allCreatures.includes(c)) allCreatures.push(c);
          }
        }
      }
   c. They are called in two places today, each as "mergeSplitChildren();" then "tagNewProjectiles();". Change both places to:
      this.mergeSplitChildren(allCreatures);
      this.tagNewProjectiles(prevDef, projStartIdx);
      Same two places, same order, same variables as today. Do not move the calls.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Lab speed S-108 to S-110 are in sim.ts. Any later sim.ts change must keep them."

Done when: lint and build pass; the Balance Lab and Power Plan tabs still run; the game plays the same. Sync to GitHub now (end of Batch A: S-108, S-109, S-110).
```

CLAUDE TESTS AFTER: sim.ts diff against fast_patch.py E and D; full same-number checks for Batch A (lab_cells hashes at seeds 101 and 202 over every built level, golden check, two Tune to ramp cells), and timing before and after.

---

## S-111: Lab speed 4: Power Plan seed work split out (no workers yet) (Lab only)

Status: ready (run after Claude passes Batch A)
Goes with: Fable Lab speed review 3.1, first half

PASTE INTO AI STUDIO:

```
Task S-111: Prepare the Power Plan to run its seeds side by side. This prompt only reorganizes the code; it still runs on one worker. Lab only, no change to any result. Touch only src/balance/powerPlanRunner.ts and src/balance/labWorker.ts. Do not touch sim.ts, bot.ts, labRunner.ts, PowerPlanPanel.tsx, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Power Plan prints, and every field Copy results shows, must stay exactly the same, to the last digit.

1. In powerPlanRunner.ts add an exported interface and function, above evaluateSinglePass:

export interface PowerPlanSeedJob {
  levelId: PlannedLevelId;
  difficulty: DifficultyId;
  balanceScale: number;
  excludedTypes: string[];
}

export interface PowerPlanSeedPart {
  bot: {
    winRateRandom: number; optimalWinRate: number; optimalAnchorPct: number;
    goodWinRate: number; goodAnchorPct: number;
    balanceTarget: { winRate: number; anchorPct: number };
    optimal: { plan: TowerPlanItem[]; saveHeroPowers?: boolean };
    mostLeakedCreature?: { name: string };
  };
  replays: Array<{ combatReport: any }>;
}

export function computePowerPlanSeedPart(job: PowerPlanSeedJob, baseSeed: number): PowerPlanSeedPart

   computePowerPlanSeedPart does exactly what one turn of the seed loop in evaluateSinglePass does today for its two heavy jobs, with the same arguments:
   a. It calls buildContext(levelId, excludedTypes), works out acc, diffIdx, accIdx, startPlans and cellSeed (getPowerPlanCellSeed(baseSeed, levelId, diffIdx, accIdx)) the same way evaluateSinglePass does.
   b. It calls runBalanceBot with exactly the same options object as today (copy it, do not retype it).
   c. It builds simSeeds with exactly the same formula, and calls simulateBattle for each one with exactly the same options as today (copy them). It pushes { combatReport: simRes.combatReport } for each, in order.
   d. It returns the bot fields listed in PowerPlanSeedPart (copied straight from botResult, unrounded) and the replays list.

2. evaluateSinglePass gets a new required parameter, parts: PowerPlanSeedPart[] (one per seed, in seed order). Inside the seed loop:
   a. Replace the runBalanceBot call with: const botResult = parts[i].bot;
   b. Replace the simulateBattle call inside "for (const sSeed of simSeeds)" with the replay from the part: loop ri from 0 to simSeeds.length - 1 and use const simRes = parts[i].replays[ri];
   c. Everything else in the loop stays exactly as it is: the sums (anySum += vAny / seeds.length and the rest) in seed order, seedSummaries, the weapon and leak totals, the trail lists, bestSeedScore. Do not reorder anything.
   d. Remove the onProgress call from inside the loop (progress moves to step 3).

3. runPowerPlan becomes async, with one optional second argument:

export type SeedPartsFn = (job: PowerPlanSeedJob, seeds: number[], onSeedDone: () => void) => Promise<PowerPlanSeedPart[]>;
export async function runPowerPlan(options: RunPowerPlanOptions, getParts: SeedPartsFn = computePartsHere): Promise<PowerPlanRunResult>

   a. computePartsHere (not exported) runs computePowerPlanSeedPart for each seed in order, calls onSeedDone() after each, and returns the list in seed order.
   b. Before each of the two evaluateSinglePass calls (the one inside the Tune loop and the one for the other modes), get the parts with await getParts(...). The Tune loop passes balanceScale = roundedB and excludedTypes = [] (the same values it passes to evaluateSinglePass today). The other modes pass requestedBalanceScale and excludedTypes. Pass the parts to evaluateSinglePass.
   c. Progress: keep one running count of finished seeds for the whole run. Each onSeedDone() adds 1 and calls onProgress with completedUnits = that count, the same totalUnits as today, and a label like today's (for Tune: "Try 2/6 (health 0.448) · 3/4 seeds done").
   d. The result must keep every field it has today, filled the same way. elapsedMs still measures the whole run.
   e. The returned parts must be used in the order of the seeds list. Never in the order seeds finish.

4. labWorker.ts: the "run_power_plan" handler awaits the result: const result = await runPowerPlan({...}). Make the onmessage handler async so the try / catch still reports errors.

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Power Plan seeds are worked out by computePowerPlanSeedPart and combined in seed order (S-111). Any change to the robot search or the replays goes in computePowerPlanSeedPart."

Done when: lint and build pass; Tune to ramp on W8-L1 Hard prints the same health, Lab W / A and plans as before this change; the progress bar still moves; the game is unchanged. Do not sync yet (sync after S-113).
```

CLAUDE TESTS AFTER: W4-L1 Expert and W8-L1 Hard Tune to ramp (4 seeds) and W8-L1 Hard alarm (8 seeds) full-result hashes identical to before.

---

## S-112: Lab speed 5: Power Plan uses every processor core (Lab only)

Status: ready (run after S-111)
Goes with: Fable Lab speed review 3.1, second half

PASTE INTO AI STUDIO:

```
Task S-112: Run the Power Plan's seeds side by side, one Web Worker per processor core. Lab only, no change to any result. Touch only src/balance/labWorker.ts, src/balance/labTypes.ts, src/components/PowerPlanPanel.tsx and one new file, src/balance/powerPlanPool.ts. Do not touch sim.ts, bot.ts, powerPlanRunner.ts (S-111 finished it), labRunner.ts, BalanceLabScreen.tsx, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data.

The rule: every number the Power Plan prints, and every field Copy results shows, must stay exactly the same as with one worker.

1. labTypes.ts: add a request { type: 'run_power_plan_seed'; runId: number; jobId: number; job: PowerPlanSeedJob; baseSeed: number } to LabWorkerRequest, and a message { type: 'power_plan_seed_done'; runId: number; jobId: number; part: PowerPlanSeedPart } to LabWorkerMessage.

2. labWorker.ts: on 'run_power_plan_seed', call computePowerPlanSeedPart(req.job, req.baseSeed) and post { type: 'power_plan_seed_done', runId, jobId, part }. Post the part object as it is. Do not round, reformat or JSON-encode any number. Errors go back as the usual 'error' message with the same runId. Keep the old 'run_power_plan' handler working.

3. New file src/balance/powerPlanPool.ts exports createPowerPlanSeedPool(size: number) that returns { size, getParts, terminate }.
   a. It starts size workers with new Worker(new URL('./labWorker.ts', import.meta.url), { type: 'module' }).
   b. getParts matches the SeedPartsFn type from powerPlanRunner.ts. It sends one 'run_power_plan_seed' job per seed to the next free worker, calls onSeedDone() as each one finishes, and returns Promise.all over the seeds list, so the parts come back in seed order no matter which finishes first.
   c. terminate() stops every worker and rejects any job still waiting with an Error("stopped").
   d. An 'error' message or a worker onerror rejects that call to getParts with the message.

4. PowerPlanPanel.tsx:
   a. Pool size: Math.max(1, Math.min(navigator.hardwareConcurrency || 2, 8)).
   b. A single run (Tune to ramp or any alarm button): make a pool, then call await runPowerPlan({ config, onProgress }, pool.getParts) right in the panel, with the same config the panel sends today. On success, save and show the result exactly as the 'power_plan_done' handler does today. Then terminate the pool.
   c. Run all Worlds 5 to 8: use one pool for the whole batch. Run the steps one after another, in the same order as today, with the same health choice (Tune steps start from PLANNED_DEFAULT_BALANCE; alarm steps use the tuned health saved for that cell). Save the result and the batch state after every step, exactly as today, so Resume still works. Only the seeds inside one step run side by side.
   d. Stop, an error, or closing the panel: terminate the pool, and ignore the "stopped" error that follows. A run that was stopped must not save a result.
   e. Next to the elapsed time, show: "Using N cores" (N = the pool size).

5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. Add to BUILD.md under the Balance Lab notes: "Power Plan runs one worker per core (S-112). Seed parts are combined in seed order. Never combine in finish order."

Done when: lint and build pass; "Using N cores" shows during a run; Tune to ramp on W8-L1 Hard gives the same health and Lab W / A as before, faster; Stop ends the run and Resume continues a Run all Worlds 5 to 8; the game is unchanged. Do not sync yet (sync after S-113).
```

CLAUDE TESTS AFTER: headless Chrome with real workers: W8-L1 Hard Tune to ramp and 8-seed alarm, and W4-L1 Expert Tune to ramp, full-result hashes identical to the single-worker result; Stop and Resume; timing.

---

## S-113: Lab stays awake during long runs; save warning (Lab only)

Status: ready (run after S-112)
Goes with: Fable Lab speed review 3.3 and 3.4

PASTE INTO AI STUDIO:

```
Task S-113: Keep long Lab runs alive and warn when results cannot be saved. Lab only. Touch only src/components/PowerPlanPanel.tsx and src/components/BalanceLabScreen.tsx (you may add one small helper file, src/balance/keepAwake.ts). Do not touch sim.ts, bot.ts, powerPlanRunner.ts, powerPlanPool.ts, labWorker.ts, the game, levels, towers, creatures, words, speech checking, Spanish supports or save data. No Lab number can change.

1. Keep awake while a run is going (Power Plan single runs, Run all Worlds 5 to 8, and Balance Lab runs):
   a. Hold a Web Lock: navigator.locks.request('rift-lab-run', () => promise that ends when the run ends). Chrome does not freeze a tab that holds a lock.
   b. Ask for a screen wake lock: navigator.wakeLock.request('screen'). If the tab becomes visible again while a run is going (visibilitychange), ask again. Release it when the run ends, stops or errors.
   c. Both are optional browser features: if one is missing or refused, carry on silently.

2. The elapsed time display updates once a second (setInterval 1000) in both panels, instead of every 200 ms.

3. PowerPlanPanel.tsx, saveRunsToStorage: if saving fails, do not ignore it. Show this red message above the results list until the next successful save:
   "Results could not be saved on this computer (storage is full). Click Copy results now so nothing is lost, then Clear old results."
   Keep MAX_SAVED_RUNS at 250 and keep the batch state save as it is.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; during a Power Plan run the elapsed time ticks once a second; the screen does not dim during a long run on a laptop; the game is unchanged. Sync to GitHub now (end of Batch B: S-111, S-112, S-113).
```

CLAUDE TESTS AFTER: code check of the locks and the message; one Power Plan run in headless Chrome still matches; Mr. Scott checks the screen stays on during a real run.

---

## S-106: Teach the game soft c, soft g, three-letter blends, long vowels with no e and the other start blends

Status: ready
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; S-107 comes right after

Why: The Silver Crown (World 3 Level 5) locks four patterns the game has never taught: soft c (ice, fence), soft g (page, edge), three-letter blends (strike, scrape, throne) and long vowels with no silent e (kind, old, most). The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught with no lock. The game has rule cards, sounds and speech checks for none of them. Today a student who says "ike" for "ice" or "tring" for "string" would pass. This prompt changes code only. The words, clips and level come in S-107. Nothing a student sees in an existing level changes.

PASTE INTO AI STUDIO:

```
Task S-106: teach the game soft c, soft g, three-letter blends, long vowels with no silent e, and the other start blends. Code only. Do only this task. S-101 and S-103 must already be built.

Files to change: src/data/level1.ts (PATTERN_RULES only), src/lib/speech.ts, src/components/BattleHUD.tsx (VOWEL_LOCK_STYLES only), src/components/QuickVoiceCheckModal.tsx, src/data/ellSpanish.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every word list and level, src/lib/audio.ts, the battle engine, src/balance/, src/data/placement.ts, audio files, save data, every existing pattern rule, Spanish tip and speech rule.

1. PATTERN_RULES: add these entries with exactly this text. (The four rule clips named here arrive in S-107. Until then the game falls back to the computer voice for them. That is expected.)
   soft_c: label 'Soft c', shortLabel 'c', sound 's', show '/s/', word 'ice', ruleAudioId 'rule.softc.v1', ruleLine 'When c comes before e, i or y, it says s, like in ice and fence.'
   soft_g: label 'Soft g and dge', shortLabel 'g', sound 'j', show '/j/', word 'page', ruleAudioId 'rule.softg.v1', ruleLine 'When g comes before e, it often says j, like in page. After a short vowel, dge says j, like in edge.'
   blend3: label 'Three-letter blend', shortLabel 'str', show '/str/', word 'strike', ruleAudioId 'rule.blend3.v1', ruleLine 'Three consonants slide together at the start, and you hear all three sounds.'
   long_closed: label 'Long vowel, no silent e', shortLabel 'i o', show '/ī/ /ō/', word 'kind', ruleAudioId 'rule.longclosed.v1', ruleLine 'Before ld, nd, st and lt, the vowels i and o often say their names, like in kind and old.'
   Start blends, one entry each, same shape and same ruleAudioId ('rule.blend.v2') and ruleLine as the existing bl entry: br (word 'brave', show '/br/'), cr ('crab', '/kr/'), dr ('drip', '/dr/'), tr ('trip', '/tr/'), pr ('print', '/pr/'), gl ('glad', '/gl/'), pl ('plan', '/pl/'), sl ('slip', '/sl/'), sm ('smell', '/sm/'), sn ('snap', '/sn/'), sw ('swim', '/sw/'), sk ('skip', '/sk/'), sc ('scan', '/sk/'), fl ('flag', '/fl/'), tw ('twin', '/tw/'). label is 'xx blend' and shortLabel is the two letters, as for bl. The key sk means the start blend, as it does in inferWordPatterns today. Do not touch sk_end.
   A word whose soft c or soft g sits in a tile sets vowelSound to s or j (S-64 sends vowelSound to the rule card and to the target tile). A long vowel word with no silent e sets vowelSound to i_e (long i) or o_e (long o). Nothing else is needed for that.

2. Speech checking (src/lib/speech.ts). Change nothing that exists today.
   a. inferWordPatterns, for the target word t: soft_c when t has c followed by e, i or y. soft_g when t ends in dge, or in ge after a vowel or n. blend3 when t starts with str, spr, scr, spl, thr, shr or squ. Add tw to the start blend list. Do not infer long_closed (it comes only from a word's own pattern), because lost and cost are short.
   b. DEFAULT_PATTERN_FLOOR: add
      soft_c: { base: 50, min: 28, forbiddenSwaps: ['k'] },
      soft_g: { base: 50, min: 28, forbiddenSwaps: ['g'] },
      blend3: { base: 42, min: 24, forbiddenSwaps: [] },
      long_closed: { base: 52, min: 28, forbiddenSwaps: ['ɪ', 'ɑ', 'ɔ', 'ʌ', 'ɛ', 'æ'] },
      br, cr, dr, tr and pr: { base: 42, min: 26, forbiddenSwaps: ['w'] }, and gl, pl, sl, sm, sn, sw, sk, sc, fl and tw: { base: 42, min: 26, forbiddenSwaps: [] }.
   c. Soft c and soft g check. In scoreAzureWord, in the consonant loop that holds the sh, ch, th, wh, ck and final ng or nk branches, add one more branch right after them, modeled on the ck branch (same getDigraphProfile lookup, same grace handling, same observedDigraph and digraphDetail fields).
      It runs for the c in ce, ci and cy (expected /s/) and for the g in ge and the dg in dge (expected /dʒ/). swapped = the top heard phoneme for a soft c is k, or for a soft g is g, and it is not in the profile's allowedHeard.
      baseFloor = the profile's targetFloor, or 40 with grace, or 52. swapFloor = 66 with grace, or 70. A miss (digraphSwapMiss true) when the score is under baseFloor, or when swapped and under swapFloor.
      Result: "ike" for "ice", "kake" for "cake"-style hard swaps and "gage" for "page" now miss.
      If Azure does not give you the phoneme you need for a soft c or soft g, say so in the session log and leave the branch in place.
   d. Three-letter blends and the other start blends use the ordinary per-sound scoring plus the S-103 start-blend rules. A reading that drops the first letter of a three-letter blend (trike for strike, sing for string) must miss. Do not change the S-103 numbers; check this in step 5.
   e. long_closed uses the ordinary vowel check with its floor. "kin" for "kind" and "cot" for "cold" are caught by the final consonant and the vowel.

3. Lock colors: in BattleHUD.tsx VOWEL_LOCK_STYLES add soft_c: LOCK_STYLE_PALETTE[1], soft_g: LOCK_STYLE_PALETTE[3], blend3: LOCK_STYLE_PALETTE[0], long_closed: LOCK_STYLE_PALETTE[2].

4. Voice check profiles (QuickVoiceCheckModal.tsx), same shape as nd:
   soft_c: label 'Soft c Sound', soundTile 'ce', anchor 'face', contrast 'fake', contrastPattern 'k', tip 'Say the s sound. A c before e, i or y does not say k.', swapHint 'Hiss the s of sun, so face does not turn into fake.'
   soft_g: label 'Soft g Sound', soundTile 'ge', anchor 'huge', contrast 'hug', contrastPattern 'g', tip 'Say the j sound of jump. A g before e does not say g.', swapHint 'Finish with the j of jump, so huge does not turn into hug.'
   blend3: label 'Three-Letter Blend', soundTile 'str', anchor 'string', contrast 'sting', contrastPattern 'r', tip 'Say all three sounds with no vowel between them: s, t, r.', swapHint 'Keep the r in there, so string does not turn into sting.'
   long_closed: label 'Long Vowel, No e', soundTile 'i', anchor 'kind', contrast 'kin', contrastPattern 'd', tip 'The vowel says its name. Finish with the n and the d.', swapHint 'Say the name of the vowel and finish the d, so kind does not turn into kin.'

5. Spanish (ellSpanish.ts), same shape as nd:
   soft_c: labelEs 'Sonido de la "c" suave'
        tipEs 'Cuando la "c" está antes de "e", "i" o "y", suena como "s". No suena como "k".'
        bridgeEs 'Es la misma "c" de "cena" y "cine" en Latinoamérica: suena como "s". En "ice" y "face" suena igual.'
   soft_g: labelEs 'Sonido de la "g" suave y "dge"'
        tipEs 'Cuando la "g" está antes de "e", suena como la "j" de "jump". Las letras "dge" también suenan así.'
        bridgeEs 'Cuidado: en español "ge" suena como en "gente". En inglés "ge" suena como la "ch" con voz, como en "page" y "edge".'
   blend3: labelEs 'Combinación inicial de tres letras'
        tipEs 'Junta las tres consonantes sin vocales entre ellas. No agregues una "e" al principio.'
        bridgeEs 'Di "strike", no "estrike". Lo mismo con "spring", "scratch" y "throne".'
   long_closed: labelEs 'Vocal larga sin "e" final'
        tipEs 'A veces la vocal dice su nombre aunque no haya una "e" al final, como en "kind", "old" y "most".'
        bridgeEs 'Pasa con "i" antes de "nd" y "ld", y con "o" antes de "ld", "st" y "lt".'
   Each new start blend (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw): labelEs 'Combinación inicial "xx"' (xx is the two letters), tipEs 'Di las dos consonantes juntas, sin una vocal entre ellas.', bridgeEs 'No agregues una "e" antes de la palabra: di "sm", no "esm".' (Use the word from step 1 in the bridgeEs, for example "smell".)

6. Must keep working: speech checking for every sh, ch, th, wh, ck, blend, short vowel, silent e, ng, nk and tch word that exists today (same scores as before on the saved Azure results in tools/studio-tests/mic-fixtures), tap mode, Spanish supports, voice fits, rift locks, saved progress, the Balance Lab and Builder Mode. World 1, World 2 and World 3 Levels 1 to 4 play exactly as before.

7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-106: soft c, soft g, three-letter blends, long vowels with no e and the other start blends added to rule cards, speech checking, voice checks and Spanish tips." In BUILD.md section 4 C add a line for the new patterns (soft c and soft g are checked for the k and g swap; three-letter blends use ordinary scoring plus the S-103 start-blend rules; long_closed is never inferred, only set by a word's own pattern). Add to Mr. Scott's decisions list: "Soft c, soft g, three-letter blends and long vowels with no silent e are taught in World 3 Level 5 (The Silver Crown). A soft c word sets vowelSound to s and a soft g word sets it to j; a long vowel with no e sets it to i_e or o_e. The other start blends (br cr dr tr pr gl pl sl sm sn sw sk sc fl tw) are taught there with no lock. (Claude, Dec 6, S-106)"
```

CLAUDE TESTS AFTER:
- Lint and build pass; the saved mic fixtures score the same as before (tools/studio-tests/mic-fixtures, s101_speech.mts style replay).
- The new keys exist in PATTERN_RULES, VOWEL_LOCK_STYLES, DEFAULT_PATTERN_FLOOR and the Spanish file; inferWordPatterns gives soft_c for face and ice, soft_g for page and edge, blend3 for strike, and nothing new for lost, cost, cube or cape.
- Every existing level plays as before (golden plans and word_check unchanged).

---

## S-107: The Silver Crown words and clips (World 3 Level 5, soft c and g, three-letter blends, long vowels with no e)

Status: ready (needs S-106 built first)
Goes with: CHECKLIST "W3-L5 The Silver Crown"; docs/WORD-PLAN.md "W3-L5"; DESIGN.md "World 3 Level 5". Sync now.

Why: the word list for World 3 Level 5. Claude chose and checked it (tools/studio-tests/w3l5_list.py: 0 flags in word_check.py, planned-level mode, choices included). Locks: soft c, soft g, three-letter blends and long vowels with no silent e. The other start blends (br dr gl sm fl and the rest) show up with no lock: five review words carry them, and place, price, space, twice, slice, bridge, plunge, troll and stage use them inside the locked words. Each tap choice is a near miss: the hard sound for a soft one (face: fake), the word without its first blend letter (strong: song), or the short vowel for a long one (kind: kin). The level borrows the Skyreach Bridge map, waves and creatures for now so the words can be heard and played. Its own map, the Flak Cannon, the Storm Hawk and the Ice Gargoyle come in later prompts, before any student reaches it. Battle orders start in this level, but they wait for the Lab rule that counts them as reads; this prompt adds none. The 199 new clips make this a big sync.

PASTE INTO AI STUDIO:

```
Task S-107: add World 3 Level 5, "The Silver Crown", with soft c, soft g, three-letter blends and long vowels with no silent e. Do only this task. S-106 must already be built.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips in the sprite and manifest), public/assets/audio/ui/ (four rule clips), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts, src/lib/audio.ts, src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Words. Add W3_L5_REAL_WORDS and W3_L5_RUNES exactly as listed, one entry each: word, pattern, tiles, targetTileIdx, options, es. Each row reads: word, pattern, tiles, targetTileIdx, [two tap choices], Spanish, and vowelSound 'xx' where shown (set vowelSound to that value). Mark cognate: true on chance, space, dance, prince, page and globe. The pattern keys br, dr, gl, sm and fl on the last five rows are review only: they are not locks.
   since    soft_c       [s,i,n,ce]             3 [sink, sing]  desde que o puesto que   vowelSound 's'
   place    soft_c       [pl,a,c,e]             2 [plate, plan]  lugar   vowelSound 's'
   face     soft_c       [f,a,c,e]              2 [fake, fate]  cara   vowelSound 's'
   nice     soft_c       [n,i,c,e]              2 [nick, nine]  agradable   vowelSound 's'
   chance   soft_c       [ch,a,n,ce]            3 [chant, chin]  oportunidad   vowelSound 's'
   price    soft_c       [pr,i,c,e]             2 [prim, prize]  precio   vowelSound 's'
   space    soft_c       [sp,a,c,e]             2 [spade, spat]  espacio   vowelSound 's'
   race     soft_c       [r,a,c,e]              2 [rack, rate]  carrera   vowelSound 's'
   ice      soft_c       [i,c,e]                1 [it, ill]  hielo   vowelSound 's'
   dance    soft_c       [d,a,n,ce]             3 [dank, dash]  bailar   vowelSound 's'
   twice    soft_c       [tw,i,c,e]             2 [twig, twine]  dos veces   vowelSound 's'
   prince   soft_c       [pr,i,n,ce]            3 [prink, print]  príncipe   vowelSound 's'
   slice    soft_c       [sl,i,c,e]             2 [slick, slide]  rebanada   vowelSound 's'
   fence    soft_c       [f,e,n,ce]             3 [fend, fell]  cerca   vowelSound 's'
   age      soft_g       [a,g,e]                1 [ag, ate]  edad   vowelSound 'j'
   page     soft_g       [p,a,g,e]              2 [pag, pale]  página   vowelSound 'j'
   stage    soft_g       [st,a,g,e]             2 [stag, state]  escenario   vowelSound 'j'
   huge     soft_g       [h,u,g,e]              2 [hug, hut]  enorme   vowelSound 'j'
   judge    soft_g       [j,u,dge]              2 [jug, jut]  juez o juzgar   vowelSound 'j'
   bridge   soft_g       [br,i,dge]             2 [brig, brick]  puente   vowelSound 'j'
   edge     soft_g       [e,dge]                1 [egg, end]  borde   vowelSound 'j'
   cage     soft_g       [c,a,g,e]              2 [cag, cake]  jaula   vowelSound 'j'
   ridge    soft_g       [r,i,dge]              2 [rig, rim]  cresta   vowelSound 'j'
   badge    soft_g       [b,a,dge]              2 [bag, bat]  insignia   vowelSound 'j'
   ledge    soft_g       [l,e,dge]              2 [leg, led]  saliente o repisa   vowelSound 'j'
   wedge    soft_g       [w,e,dge]              2 [web, wet]  cuña   vowelSound 'j'
   plunge   soft_g       [pl,u,n,ge]            3 [plug, plum]  zambullirse   vowelSound 'j'
   strong   blend3       [str,o,ng]             0 [strung, song]  fuerte
   spring   blend3       [spr,i,ng]             0 [sprang, sing]  primavera o resorte
   strike   blend3       [str,i,k,e]            0 [stick, stride]  golpear o huelga
   split    blend3       [spl,i,t]              0 [spit, slit]  dividir o partir
   string   blend3       [str,i,ng]             0 [sting, strung]  cuerda o hilo
   strap    blend3       [str,a,p]              0 [trap, strip]  correa
   stretch  blend3       [str,e,tch]            0 [sketch, stitch]  estirar
   stroke   blend3       [str,o,k,e]            0 [stoke, stock]  caricia o trazo
   scratch  blend3       [scr,a,tch]            0 [scrap, catch]  rasguñar o rascar
   throne   blend3       [thr,o,n,e]            0 [thorn, throw]  trono
   splash   blend3       [spl,a,sh]             0 [slash, spat]  salpicar o chapoteo
   shrink   blend3       [shr,i,nk]             0 [shrunk, sink]  encoger
   stripe   blend3       [str,i,p,e]            0 [strip, stride]  raya
   scrape   blend3       [scr,a,p,e]            0 [scrap, strap]  raspar
   most     long_closed  [m,o,st]               1 [mist, must]  la mayoría   vowelSound 'o_e'
   find     long_closed  [f,i,nd]               1 [fin, fund]  encontrar   vowelSound 'i_e'
   old      long_closed  [o,ld]                 0 [odd, ill]  viejo   vowelSound 'o_e'
   told     long_closed  [t,o,ld]               1 [tell, toll]  dijo o contó   vowelSound 'o_e'
   kind     long_closed  [k,i,nd]               1 [kin, kid]  amable   vowelSound 'i_e'
   post     long_closed  [p,o,st]               1 [pot, past]  poste o publicar   vowelSound 'o_e'
   mind     long_closed  [m,i,nd]               1 [mint, mild]  mente   vowelSound 'i_e'
   child    long_closed  [ch,i,ld]              1 [chill, chip]  niño o niña   vowelSound 'i_e'
   hold     long_closed  [h,o,ld]               1 [hole, held]  sostener   vowelSound 'o_e'
   gold     long_closed  [g,o,ld]               1 [goat, golf]  oro   vowelSound 'o_e'
   cold     long_closed  [c,o,ld]               1 [cot, coal]  frío   vowelSound 'o_e'
   wild     long_closed  [w,i,ld]               1 [will, wind]  salvaje   vowelSound 'i_e'
   bolt     long_closed  [b,o,lt]               1 [belt, boat]  perno o rayo   vowelSound 'o_e'
   troll    long_closed  [tr,o,ll]              1 [trill, drill]  trol   vowelSound 'o_e'
   brave    br           [br,a,v,e]             0 [brag, crave]  valiente
   drive    dr           [dr,i,v,e]             0 [drip, dive]  conducir
   globe    gl           [gl,o,b,e]             0 [glob, glove]  globo terráqueo
   smile    sm           [sm,i,l,e]             0 [smell, mile]  sonreír o sonrisa
   flame    fl           [fl,a,m,e]             0 [flap, blame]  llama
   Runes (kind rune, azureRef = the rune itself), same row shape without Spanish:
   drence   soft_c       [dr,e,n,ce]            3 [drent, drend]   vowelSound 's'
   rence    soft_c       [r,e,n,ce]             3 [renk, rend]   vowelSound 's'
   brence   soft_c       [br,e,n,ce]            3 [brenk, brend]   vowelSound 's'
   prace    soft_c       [pr,a,c,e]             2 [prack, prake]   vowelSound 's'
   thace    soft_c       [th,a,c,e]             2 [thack, thate]   vowelSound 's'
   plince   soft_c       [pl,i,n,ce]            3 [plink, plind]   vowelSound 's'
   slince   soft_c       [sl,i,n,ce]            3 [slink, slind]   vowelSound 's'
   dadge    soft_g       [d,a,dge]              2 [dag, dab]   vowelSound 'j'
   clidge   soft_g       [cl,i,dge]             2 [clig, clib]   vowelSound 'j'
   tradge   soft_g       [tr,a,dge]             2 [trag, trat]   vowelSound 'j'
   smodge   soft_g       [sm,o,dge]             2 [smog, smod]   vowelSound 'j'
   spedge   soft_g       [sp,e,dge]             2 [speg, sped]   vowelSound 'j'
   thodge   soft_g       [th,o,dge]             2 [thog, thod]   vowelSound 'j'
   studge   soft_g       [st,u,dge]             2 [stug, stud]   vowelSound 'j'
   ludge    soft_g       [l,u,dge]              2 [lug, lud]   vowelSound 'j'
   vodge    soft_g       [v,o,dge]              2 [vog, vod]   vowelSound 'j'
   thramp   blend3       [thr,a,mp]             0 [thram, thrap]
   splud    blend3       [spl,u,d]              0 [spud, splug]
   sprid    blend3       [spr,i,d]              0 [spid, sprig]
   shrud    blend3       [shr,u,d]              0 [shud, shrug]
   shrab    blend3       [shr,a,b]              0 [shab, shrag]
   sprod    blend3       [spr,o,d]              0 [spod, sprog]
   thrip    blend3       [thr,i,p]              0 [thip, thrim]
   strup    blend3       [str,u,p]              0 [stup, strub]
   thrag    blend3       [thr,a,g]              0 [thag, thrab]
   Do not add, drop or swap any word, rune or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.
   Add a Spanish meaning and an English definition line to src/data/ellSpanish.ts for every new real word that is not already in it, same shape as the other entries. Use the Spanish in the rows above.

2. New clips in Leda's voice, in the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Take the sounds from docs/word-ipa.json in jimmaoscott-lang/rift-runners (Claude added all of them there). Make them in batches of about 40 per TTS request (BUILD.md section 5, TTS quota hygiene). The list:
   Words (57): since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, age, page, stage, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge, strong, spring, strike, split, string, strap, stretch, stroke, scratch, throne, splash, shrink, stripe, scrape, find, old, told, kind, post, mind, child, hold, gold, wild, bolt, troll, brave, drive, globe, smile, flame.
   Choices (75): plate, plan, fake, fate, nick, chant, prim, prize, spade, spat, rate, ill, dank, twig, twine, prink, print, slick, slide, fend, fell, ag, ate, pag, pale, state, brig, brick, egg, end, cag, rig, led, wet, plug, plum, strung, sprang, stride, slit, trap, strip, sketch, stoke, stock, scrap, thorn, throw, slash, shrunk, must, fund, odd, toll, past, mint, mild, hole, goat, golf, coal, belt, boat, trill, drill, brag, crave, drip, dive, glob, glove, smell, mile, flap, blame.
   Runes (25): drence, rence, brence, prace, thace, plince, slince, dadge, clidge, tradge, smodge, spedge, thodge, studge, ludge, vodge, thramp, splud, sprid, shrud, shrab, sprod, thrip, strup, thrag.
   Rune choices (42): drent, drend, renk, rend, brenk, brend, prack, prake, thack, thate, plink, plind, slink, slind, dab, clig, clib, trag, trat, smog, smod, speg, thod, stud, lud, vog, vod, thram, thrap, splug, spid, sprig, shud, shrug, shrag, spod, sprog, thrim, stup, strub, thag, thrab.
   Sounds, new pure sounds with no schwa, made the same way as snd:bl and snd:nd (BUILD.md section 5): snd:br, snd:cr, snd:dr, snd:tr, snd:pr, snd:gl, snd:pl, snd:sl, snd:sm, snd:sn, snd:sw, snd:sc (same sound as snd:sk), snd:fl, snd:tw, snd:str, snd:spr, snd:scr, snd:spl, snd:thr, snd:shr, snd:ld (/ld/ as in old), snd:lt (/lt/ as in bolt). Docs/word-ipa.json has each one.
   Sound aliases, no new audio: register snd:ce as a copy of snd:s, and snd:ge and snd:dge as copies of snd:j. A soft c tile that sits alone (the c in place) plays /s/ because the word sets vowelSound to s; the same goes for a lone soft g (vowelSound j).
   Keep every existing clip exactly as it is (huge, most and cold already have clips).
   Watch these:
   - Soft c says /s/ in since, place, face, nice, chance, price, space, race, ice, dance, twice, prince, slice, fence, drence, rence, brence, prace, thace, plince and slince. Soft g and dge say /dʒ/ in age, page, stage, huge, judge, bridge, edge, cage, ridge, badge, ledge, wedge, plunge and the dge runes. The hard choices (prack, thack, renk, ag, pag, cag, stag, hug, jug, brig, rig, bag, leg, web, plug, clig, trag, smog, speg, thog, stug, lug, vog and the like) say a plain k or g.
   - Three-letter blends have all three sounds and no vowel between them: strike is /straɪk/, never "estrike". split, spring, scratch, throne, shrink, splash and the thr, shr, spr and spl runes the same.
   - Long vowels with no e: kind, find, mind, child and wild say the i of ice (/aɪ/). old, told, hold, gold, cold, bolt, most, post and troll say the o of go (/oʊ/). Their choices that look like near misses say the short sound: odd and ill, kin and kid, mint, will, fin, fund, cot, must and mist, pot and past, belt, tell, trill, drill. The long ones are mild (/maɪld/), hole, goat, coal, boat and toll (/oʊl/).
   - wind is /wɪnd/, the word for air that moves. Say dive, drive, crave and blame with the long vowel, and glob, brag, flap, smell and drip with the short one.
   - Every short o word, choice and rune says the short o of top (/ɑ/), including odd, stock, smog, smod, thog, thod, vog, vod, spod and sprog.
   - Every th in throne, thorn, throw, thramp, thrip, thrag, thram, thrap, thrim, thag, thrab, thace, thack, thate, thog, thod and thodge is the quiet th (/θ/).

3. Four rule clips in the ui manifest, same voice and style as rule.endblend.v2:
   rule.softc.v1: "When c comes before e, i or y, it says s, like in ice and fence."
   rule.softg.v1: "When g comes before e, it often says j, like in page. After a short vowel, d g e says j, like in edge."
   rule.blend3.v1: "Three consonants slide together at the start, and you hear all three sounds, like in strike."
   rule.longclosed.v1: "Before l d, n d, s t and l t, the vowels i and o often say their names, like in kind and old."

4. Level. Add W3_LEVEL5 by copying W3_LEVEL4, then change only these:
   id 'w3-l5', num 5, name 'The Silver Crown'
   headline 'Hold The Silver Crown'
   description 'A road climbs to a fortress of silver towers at the top of the world. Hold the summit while you master soft c and g, three-letter blends and long vowels with no silent e.'
   wordsSummary 'soft c and g, three-letter blends and long vowels with no silent e, with more start blends, plus runes'
   rewardSummary 'Silver Crown sealed'
   nextLevelId undefined
   vowels ['soft_c', 'soft_g', 'blend3', 'long_closed'] (the five review words have no lock)
   runeRate 0.33
   realWords W3_L5_REAL_WORDS, runes W3_L5_RUNES
   Keep the W3-L4 map, backdrop, path, no-build areas, waves, defenders, startCrystals, minWaves 7 and balance for now. The next prompts replace them. Add no new creature or defender in this task.
   Cutscenes: add W3_L5_CUTSCENES by reusing W3-L4's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "The Silver Crown. Master soft c and g, three-letter blends and long vowels to hold the summit."
     victory: "The Silver Crown is sealed. The summit is yours."
     defeat: "The rift creatures swarmed the summit. Regroup and try again."
   Spanish for those three lines:
     "La Corona de Plata. Domina la c y la g suaves, las combinaciones de tres letras y las vocales largas para defender la cima."
     "La Corona de Plata está sellada. La cima es tuya."
     "Las criaturas del rift invadieron la cima. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL4.nextLevelId = 'w3-l5'. Add 'w3-l5' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E, Long Vowels, Blends and Endings · Free Placement'. In MAP_URLS set 'w3-l5' to the W3-L4 map image for now.
   W3-L5 opens on the world map only after W3-L4 is won, like every other level.

5. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode. World 3 Levels 1 to 4 play exactly as before. The Balance Lab and its golden plans must not change for any other level.

6. Run the multi-voice Azure speech benchmark (BUILD.md section 4 B) on the new real words and runes, plus these swaps that must miss: nick for nice, rack for race, plate for place, hug for huge, jug for judge, brig for bridge, egg for edge, bag for badge, strung for strong, spit for split, sting for string, scrap for scratch, kin for kind, mint for mind, hole for hold, cot for cold, will for wild, odd for old, mist for most. Report any word or rune that fails when read correctly, and any swap that passes. Do not change speech.ts in this task; list the results in the session log. A rune Azure cannot judge goes on the tap only list, as for baf (BUILD.md decisions, Nov 29).

7. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-107: The Silver Crown (W3-L5) added: 60 real words, 25 runes, 199 clips, 22 sounds." In BUILD.md, Mr. Scott's decisions, add one line: "The Silver Crown (W3-L5) locks soft c, soft g, three-letter blends and long vowels with no silent e. It borrows the W3-L4 map for now. Battle orders wait for the Lab rule. (Claude, Dec 6, S-107)" In docs/DESIGN.md add W3-L5 with the same locks and the review start blends.

Sync now (new clips and many files).
```

CLAUDE TESTS AFTER:
- The built level matches docs/word-plan.json and tools/studio-tests/w3l5_list.py word for word (dump the level, run word_check.py: 0 flags).
- Clip check: every word, choice, rune and sound resolves in the manifest; the 22 new sounds and 3 aliases play in Slow blend; a soft c word (place) plays /s/ for its c tile; dge plays /j/; rule cards for the four locks show the new lines and play the new clips.
- Play W3-L5 at 1366 x 768 and 1093 x 614: lock bar shows four locks, words and runes are tappable, Spanish supports show the new tips, console clean. W3-L1 to W3-L4 unchanged.
- Read the benchmark table from the session log; write follow-up fix prompts for any correct reading that fails or swap that passes.

---

## S-100: Power Plan fix round 2 (Lab only)

Status: built and checked in code (Studio 37949df, Dec 6)
Goes with: docs/balance-sweeps/2026-12-05-fix-round-2.md, CHECKLIST Power Plan step 2 "second fix round"

PASTE INTO AI STUDIO:

```
Task S-100: Balance Lab fix round 2 for Worlds 5 to 8. Lab only. Touch only these files: src/balance/sim.ts (one line), src/balance/bot.ts (one line), src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts, src/balance/powerPlanRunner.ts and src/components/PowerPlanPanel.tsx. Do not change the game's levels, towers, creatures, words, speech checking, Spanish supports or save data. Nothing a student sees may change.

1. Rail damage takes the physical resist, under Power Plan rules only.
   a. src/balance/sim.ts, in damageCreature: change
      } else if (dType === 'physical' && this.powerPlanRules) {
      to
      } else if ((dType === 'physical' || dType === 'rail') && this.powerPlanRules) {
   b. src/balance/bot.ts, in towerDamageMult: change
      : dType === 'physical' && activePowerPlanCtx
      to
      : (dType === 'physical' || dType === 'rail') && activePowerPlanCtx
   Change nothing else in sim.ts or bot.ts.

2. src/balance/planned/plannedDefs.ts: set these dmg values (and the Flamethrower burnDps). Change nothing else.
| Tower | Level 1 / 2 / 3 dmg | Specialty a / b dmg |
|---|---|---|
| flame | 15 to 12 / 21.6 to 17.3 / 30 to 24 | 32.2 to 25.8 (burnDps 21.4 to 17.1) / 47.2 to 37.8 |
| nova | 154.9 to 193.6 / 223 to 278.8 / 309.8 to 387.2 | 339.3 to 424.1 / 516.3 to 645.4 |
| photonspire | 20.2 to 16.2 / 29.1 to 23.3 / 40.4 to 32.3 | 41.6 to 33.3 / 63.5 to 50.8 |
| starfall | 35.7 to 30.6 / 51.4 to 44 / 71.3 to 61.1 | 75.3 to 64.5 / 150.5 to 129 |

3. src/balance/planned/plannedLevels.ts:
   a. In S98_WAVE_COUNT_FACTORS add one line after the w8-l2 line:
      'w8-l3': { riftwraith: 0.5, nullswarm: 0.5 },
      All other waves stay exactly as they are.
   b. In PLANNED_DEFAULT_BALANCE set these Hard / Expert numbers. Leave World 4, Normal and Easy as they are.
      w5-l1 0.206/0.231, w5-l2 0.304/0.35, w5-l3 0.268/0.273, w5-l4 0.299/0.285, w5-l5 0.33/0.376,
      w6-l1 0.297/0.27, w6-l2 0.231/0.272, w6-l3 0.437/0.428, w6-l4 0.354/0.318, w6-l5 0.277/0.3,
      w7-l1 0.386/0.418, w7-l2 0.54/0.531, w7-l3 0.545/0.494, w7-l4 0.107/0.115, w7-l5 0.21/0.183,
      w8-l1 0.448/0.437, w8-l2 0.305/0.35, w8-l3 0.332/0.45, w8-l4 0.378/0.4, w8-l5 0.27/0.25.

4. src/balance/powerPlanRunner.ts: a control run and 8 seeds for the alarm.
   a. Add a new mode 'control' to PowerPlanMode. It removes only 'archer' from the level's towers. Label: "Control: without Archer". Add it to POWER_PLAN_BATCH_MODES after 'no_flame'.
   b. Add export const POWER_PLAN_ALARM_SEEDS = [101, 202, 303, 404, 505, 606, 707, 808]. In runPowerPlan, when config.seeds is not given: mode 'tune' keeps POWER_PLAN_SEEDS (4 seeds); every other mode uses POWER_PLAN_ALARM_SEEDS.
   c. In formatPowerPlanPlainText, the summary line of each cell also shows the control run and, for every alarm run, the 75th-percentile plan, like this:
      no_rail 94W/80A 75th 88 | control 93W/84A 75th 85
      (75th = goodWinRate as a whole percent.) Keep everything else in the text the same.

5. src/components/PowerPlanPanel.tsx:
   a. Add a "Control (no Archer)" button next to "Without Flamethrower", same style, that calls startRun('control').
   b. Change both storage keys from _s98 to _s100, so Run all Worlds 5 to 8 starts fresh.

6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry. In BUILD.md, under Mr. Scott's decisions, add: "Power Plan Lab (Claude, Dec 5): Rail damage takes the physical resist under Power Plan rules; Hard rule 3 is judged against a control run without Archer, on 8 seeds."

Done when: lint and build pass; the Power Plan tab shows the Control button and opens with the new starting health numbers and no old results; Run all Worlds 5 to 8 lists 5 runs per level and difficulty (tune, without newest, without Rail, without Flamethrower, control); the game itself is unchanged; golden plans unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: diff against docs/balance-sweeps/r2-raw/scratch-r2.diff (same numbers, plus the control mode and seeds); golden plans unchanged; W7-L3 Hard at 0.545 without Flamethrower on 8 seeds reads about 80 (75th) as in the report. Then the full Worlds 5 to 8 run (Claude in a Sonnet chat, or Mr. Scott in the Lab), graded with the control rule.

---

## S-98: Power Plan Lab, Worlds 5 to 8 resize and wave fixes (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-98: Balance Lab numbers for Worlds 5 to 8. Lab only. Touch only src/balance/planned/plannedDefs.ts, src/balance/planned/plannedLevels.ts and, for step 4, src/components/PowerPlanPanel.tsx. Do not change sim.ts, bot.ts, the game's levels, towers, words or save data.

1. In plannedDefs.ts multiply every dmg value (all 3 levels and both specialties) by this factor, rounded to 1 decimal. Change nothing else: cryo 1.2, rocket 1.3, prism 1.3, plasma 1.5, drone 1.2, arclance 1.35, missile 1.9, starfall 1.4, fortress 1.25, nanite 0.8, nova 0.8, photonspire 0.8. Exact results:
| Tower | Factor | Level 1 / 2 / 3 damage | Specialty a / b damage |
|---|---|---|---|
| cryo | x1.2 | 33.8 to 40.6 / 48.7 to 58.4 / 67.7 to 81.2 | 72.9 to 87.5 / 123.6 to 148.3 |
| rocket | x1.3 | 24 to 31.2 / 34.6 to 45 / 48.1 to 62.5 | 28.3 to 36.8 / 91.9 to 119.5 |
| prism | x1.3 | 10.4 to 13.5 / 15 to 19.5 / 20.8 to 27 | 22.1 to 28.7 / 29.4 to 38.2 |
| plasma | x1.5 | 36.5 to 54.8 / 52.5 to 78.8 / 73 to 109.5 | 76 to 114 / 139.8 to 209.7 |
| drone | x1.2 | 9.1 to 10.9 / 13 to 15.6 / 18.1 to 21.7 | 17.1 to 20.5 / 35.2 to 42.2 |
| arclance | x1.35 | 28.7 to 38.7 / 41.3 to 55.8 / 57.3 to 77.4 | 62.5 to 84.4 / 93.8 to 126.6 |
| missile | x1.9 | 37.9 to 72 / 54.6 to 103.7 / 75.8 to 144 | 75.8 to 144 / 142.7 to 271.1 |
| starfall | x1.4 | 25.5 to 35.7 / 36.7 to 51.4 / 50.9 to 71.3 | 53.8 to 75.3 / 107.5 to 150.5 |
| fortress | x1.25 | 127.2 to 159 / 183.2 to 229 / 254.4 to 318 | 271.4 to 339.2 / 466.4 to 583 |
| nanite | x0.8 | 25.2 to 20.2 / 36.3 to 29 / 50.5 to 40.4 | 55.5 to 44.4 / 88.3 to 70.6 |
| nova | x0.8 | 193.6 to 154.9 / 278.8 to 223 / 387.2 to 309.8 | 424.1 to 339.3 / 645.4 to 516.3 |
| photonspire | x0.8 | 25.3 to 20.2 / 36.4 to 29.1 / 50.5 to 40.4 | 52 to 41.6 / 79.4 to 63.5 |

2. In plannedLevels.ts change wave groups after they are built, for these levels only. Counts are rounded, never below 1.
   w7-l4: sandwraith x0.4, shadowtwin x0.4, glyphwisp x0.5; every crystalspider group becomes gildedbeetle with count = original count divided by 3, rounded up.
   w8-l1: sandwraith x0.4, riftwraith x0.4, shadowtwin x0.5, vaultdrake x0.5.
   w8-l2: riftwraith x0.5, vaultdrake x0.5, nullswarm x0.5.
   Waves of all other levels must stay exactly as they are now.
3. Set these starting health numbers (Hard / Expert). Leave World 4, Normal and Easy as they are.
   w5-l1 0.206/0.231, w5-l2 0.304/0.328, w5-l3 0.268/0.231, w5-l4 0.253/0.266, w5-l5 0.384/0.40,
   w6-l1 0.244/0.252, w6-l2 0.231/0.251, w6-l3 0.370/0.354, w6-l4 0.300/0.300, w6-l5 0.258/0.254,
   w7-l1 0.37/0.354, w7-l2 0.50/0.45, w7-l3 0.60/0.58, w7-l4 0.12/0.115, w7-l5 0.178/0.155,
   w8-l1 0.38/0.37, w8-l2 0.355/0.33, w8-l3 0.44/0.367, w8-l4 0.493/0.493, w8-l5 0.255/0.265.
4. Saved Power Plan results from before this change must not be reused: change both saved-results storage keys in PowerPlanPanel.tsx (add "_s98") so Run all Worlds 5 to 8 starts fresh.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; the Power Plan tab opens with the new starting health numbers and no old results; the game itself is unchanged; sync to GitHub now.
```

CLAUDE TESTS AFTER: compare plannedDefs and wave counts to this prompt; golden plans unchanged.

---

## S-99: Lab Size Check uses Power Plan rules; Tune gets 6 tries (Lab only)

Status: built and checked in code (Studio 989a9fa, Dec 5)
Goes with: docs/balance-sweeps/2026-12-05-lab-w5-8.md

PASTE INTO AI STUDIO:

```
Task S-99: two Balance Lab fixes. Lab only.

1. src/balance/sizeCheck.ts: when planned towers are included, use buildPowerPlanDefenders(true) from planned/plannedLevels.ts as extraDefenders (instead of PLANNED_DEFENDERS), and pass powerPlanRules: true to every simulateBattle call in this file. When planned towers are not included, behave as now.
2. src/balance/powerPlanRunner.ts: change POWER_PLAN_TUNE_MAX_TRIES from 4 to 6. Keep the early stop.
3. Do not change sim.ts, bot.ts or any level or tower numbers. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Done when: lint and build pass; Size Check with "Include planned towers" on runs; Tune can show up to 6 tries.
```

CLAUDE TESTS AFTER: Size Check on w3-l1 Deep Lurker matches Claude's scratch run.

---

## S-97: Power Plan robot, Worlds 5 to 8 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 "Worlds 5 to 8 on the robot"

Why: same as S-96 for the rest of the game, so the whole 8-world curve can be checked in the Lab.

PASTE INTO AI STUDIO:

```
Task S-97: add Worlds 5 to 8 stand-in levels to the Power Plan Lab tab from S-96. Lab only; nothing new appears in the game.

1. Read tools/power-plan/power_plan_spec.py (LEVELS, NEW_DEF, NEW_CR) in the jimmaoscott-lang/rift-runners repo. For every World 5 to 8 level, build a stand-in level in src/balance/planned/plannedLevels.ts the same way S-96 built World 4: today's built maps as stand-ins (reuse each map no more than twice per world), the towers available by that level, its creatures, start crystals and economy (reading pay x1.15 per world after World 3, kill cap 40 x the same factor).
2. Waves: 7 waves per level. Use the creature mix that power_plan_spec.py lists for the level; wave health climbs 1.0, 1.18, 1.4, 1.65, 1.95, 2.25, 2.6 (the World 1 pattern), new creatures scout alone in their first wave.
3. Starting health number per difficulty: 0.30 Expert, 0.30 Hard, 0.40 Normal, 0.25 Easy. The Tune button from S-96 finds the real numbers.
4. In the tab, add a "Run all Worlds 5 to 8" button (Hard and Expert, 4 seeds, tune then alarm) that saves progress after each level, so closing the tab does not lose finished levels. Copy results works as in S-96.
5. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the four worlds show in the tab; each level runs; Run all can be stopped and resumed; nothing changed for students.
```

CLAUDE TESTS AFTER: Mr. Scott pastes the Copy results text into a short Claude chat (Sonnet). Claude reads ramp, alarms and dead towers per world and says which planned towers to resize.

---

## S-96: Power Plan robot, World 4 stand-in levels (Lab only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2 (moves Claude's scratch robot runs into the Lab, Dec 5)

Why: the robot runs Claude did on its own computer (about an hour of Claude time each) can run in the Lab in Mr. Scott's browser for free.

PASTE INTO AI STUDIO:

```
Task S-96: add World 4 stand-in levels and a Power Plan tab to the Balance Lab. Lab only: students never see these levels, and the real level list, LEVEL_ORDER, title page and save data do not change.

Read these files in the jimmaoscott-lang/rift-runners repo first: tools/power-plan/w4_patch.py, w4_waves.json, second_answers_patch.py, robot_knows_patch.py, fix.ts, rerun.py, w4x.ts, and docs/balance-sweeps/2026-12-05-step2-size-check.md.

1. In src/balance/planned/plannedLevels.ts, build levels w4-l1 to w4-l5 exactly as w4_patch.py does: the map each borrows, defenders available, waves and start crystals from w4_waves.json, lockedSpecs (harpoon a, laser a, mortar a), the World 4 economy (reading pay x1.15, kill cap 46 a wave).
2. Model the second answers from second_answers_patch.py: Overcharge Beam (Tesla specialty b) pierces armor; Grounding Nets pull a flier inside the Net Launcher's reach to the ground for 2.5 seconds, at most once every 5 seconds; while grounded it counts as a ground creature for every tower. Teach the robot to pick them (robot_knows_patch.py). Lab sim only.
3. Fix D (fix.ts): for these Lab runs, built towers with range over 8.6 have damage divided by the reach ratio in fix.ts. Planned towers are not cut again.
4. Add a "Power Plan" tab to BalanceLabScreen (builder access only). For a chosen W4 level and difficulty: Run (4 seeds: 101, 202, 303, 404) showing best plan, 75th-percentile plan win % and Anchor %, the ramp target, and the towers in each best plan. Buttons: "Without newest tower", "Without Rail Turret", "Without Flamethrower" (the leave-one-out alarm), and "Tune to ramp" (the search in rerun.py, up to 4 tries). "Copy results" copies everything as text.
5. Run it in a Web Worker so the screen does not freeze. Save each finished run so a refresh does not lose it.
6. Kill report for the robot: in the Lab sim (src/balance/sim.ts), count kills per weapon and creatures that got past, the same way S-90 counts them in CanvasBattleEngine.ts (reuse the S-90 counting rules and names from src/lib/metrics.ts). Add them to the sim result. For each Run, show the best plan's kills by weapon and what got past (average over its seeds), in the same short format as the student Level Report, and include them in Copy results. Kills alone mislead (a tower near the Anchor gets last hits on creatures others wore down), so also show, per weapon: damage dealt (count the health each hit removes, inside damageCreature) and its share of all damage, damage per crystal spent on that weapon, and where each tower stands along the trail (0 = rift, 1 = Anchor, from the nearest trail point to its spot). Support towers (Frost, Net, Gravity, Golem) show creatures slowed or held, as in S-90. Sort the list by damage share. Lab only; the game's own tracking and the student Level Report do not change.
7. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: W4-L1 Expert at health 0.311 on 4 seeds shows about 100 win / 87 Anchor for all towers and about 60 / 50 without Rail Turrets (Claude's numbers; within 8 points is fine); the best plan's kills, damage share, damage per crystal and trail position by weapon, and what got past, show for each Run and in Copy results; the five W4 levels never show outside the Lab; golden plans for Worlds 1 to 3 unchanged.
```

CLAUDE TESTS AFTER: compare a few cells with docs/balance-sweeps/2026-12-05-step2-size-check.md.

---

## S-95: Planned towers and creatures for the Lab only (Worlds 4 to 8)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2

Why: the Lab needs the planned towers and creatures to test them. They must never show in the game until their level is built.

PASTE INTO AI STUDIO:

```
Task S-95: add the planned towers and creatures as Lab-only data.

1. Read tools/power-plan/power_plan_spec.py (NEW_DEF, NEW_CR), tools/power-plan/scale.json and tools/power-plan/w4_patch.py in the jimmaoscott-lang/rift-runners repo.
2. Create src/balance/planned/plannedDefs.ts with every planned defender. Numbers: power_plan_spec.py values times its scale.json factor (dmg, dps, burnDps), the same way w4_patch.py does. Each reuses a built defender's code through a "behavior" field (flak, flame, mortar use the Ember code; harpoon the Rail code; laser the Tesla code; fog the Spike Pit code; net the Frost code), keeps its own damage type and air rules (Flak hits fliers only; Flamethrower, Mortar, Fog hit ground only; Harpoon x1.6 on fliers). Net Launcher prices: 88, upgrades 62 and 92, specialties 145.
3. Create src/balance/planned/plannedCreatures.ts the same way from NEW_CR.
4. These files are imported only by the Balance Lab and its worker. The game's DEFENDERS, CREATURES, Loadout, Arsenal and Rift Intel must not list them.
5. Add a checkbox "Include planned towers" to the S-94 Size Check. When on, planned towers and creatures appear in its lists.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: Size Check with planned towers shows Flak about 1.9 damage per crystal on Gull Swarm-type fliers and Mortar about 2.4 on ground streams (Claude's numbers, within 20%); no planned tower or creature appears anywhere students can reach.
```

CLAUDE TESTS AFTER: grep the built game bundle for planned tower names outside the Lab chunk.

---

## S-94: Tower Size Check in the Balance Lab (builder only)

Status: built (Studio d263322, Dec 5). Quick check passed: lint and build pass, planned towers and creatures only in Lab files, golden plans unchanged except the 2 S-89 cells. Lab numbers not yet compared with Claude's.
Goes with: CHECKLIST Power Plan step 2; docs/balance-sweeps/2026-12-05-step2-size-check.md

Why: Claude's size check (one tower alone against a stream of creatures) found Flak and Mortar at half strength. It runs in seconds. In the Lab, Mr. Scott can rerun it any time without Claude credits.

PASTE INTO AI STUDIO:

```
Task S-94: add a "Size Check" tab to the Balance Lab (BalanceLabScreen.tsx), visible only with builder access like the other Lab tools.

Read tools/power-plan/size.ts and tools/power-plan/net.ts in the jimmaoscott-lang/rift-runners repo; copy their method exactly.

1. Damage check: pick a level (map), a creature, a count (default 12) and a gap in seconds (default 1.2), and tick the towers to test. For each tower and each form (Level 3, specialty a, specialty b): place one tower alone at each legal spot from samplePlacementSpots(level, 70), fully upgraded before Wave 1 (start crystals 5000), one wave of that creature with health x200 (overrideBalanceScale 200) and Anchor damage 0, so the whole stream walks the trail. Count all damage dealt (wrap damageCreature). Keep the best spot. Show damage, crystals spent, and damage per crystal.
2. Support check (for Frost Totem and slow towers): partner tower at its best spot, then the support tower at each spot; show extra partner damage per support crystal.
3. A "Run all maps" button repeats the check on every built map and shows the average per tower.
4. "Copy results" copies the table as text.
5. Run it in the Lab Web Worker so the screen does not freeze. Change nothing in sim.ts behavior, the robot or any level numbers.
6. npm run lint and npm run build pass. Add a docs/SESSION-LOG.md entry.

Done when: the tab runs a 12-tower check on one map in under a minute; Copy results works; students cannot reach it; Lab golden plans unchanged.
```

CLAUDE TESTS AFTER: run size.ts on the same map and compare a few rows.

---

## S-93: Report how progress is saved (look only, no changes)

Status: ready
Goes with: CHECKLIST "Features still to come", student Chromebook login test (Dec 5)

Why: Mr. Scott asked (Dec 5) whether saved progress can hit browser limits. Kill counts are tiny, so no. The real risk is school Chromebooks clearing browser data at sign-out, and progress needs to carry between devices anyway. This prompt only asks AI Studio to explain the current save system.

PASTE INTO AI STUDIO:

```
Task S-93: report only. Do not change any code.

Tell me exactly how Rift Runners saves student progress today:
1. Where is it stored (localStorage, IndexedDB, a cloud database, or something else)? Name the file(s) and function(s).
2. What is saved (levels, badges, settings, kill totals, word history), and about how many bytes per student after a lot of play?
3. Does anything in the save grow without limit (for example, a log of every word attempt)?
4. Does progress carry to a different device today? If not, what would be needed?
5. What happens to progress if the Chromebook clears browsing data at sign-out?
Write the answer in docs/SAVE-REPORT.md and add one line to docs/SESSION-LOG.md. Change nothing else.
```

CLAUDE TESTS AFTER:
- Read docs/SAVE-REPORT.md; confirm no code files changed.
- If progress is browser-only, plan the cloud save with Mr. Scott before anything else on saves.

---

## S-92: Level report hide and show setting, side panel totals

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"; mockups approved Dec 5 (Design canvas "Rift Runners Wave Report Mockups")

PASTE INTO AI STUDIO:

```
Add a large, easy-to-see "Hide report" button at the top right of the Level Report. Tapping it hides the report and saves the choice with the student's progress, so later levels skip it too. The default is on. When the report is hidden, show a "Show level report" button at the bottom of the end screen; tapping it opens the report and turns the setting back on. Also show each weapon's all-time count as "Total" plus the number in the weapons side panel, and when a student taps a placed tower during a level, show "Kills" plus that tower's count for this level.
```

CLAUDE TESTS AFTER:
- Setting saved with progress, default on; Show level report turns it back on.
- No balance, timing or crystal values changed.

---

## S-91: Level report screen (win and loss, before the cutscene)

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"; mockups approved Dec 5

PASTE INTO AI STUDIO:

```
Using the counts from the last change, show a Level Report after every level ends, win or loss, before the cutscene. It never appears during a wave. Keep the battlefield frozen with all placed towers and put one dark see-through layer over it (about 70% dark). Show the report cards solid on top. Short words for low readers, no sentences. Title "You win!" or "Try again!" plus the world, level and difficulty. Left card "This level": one row per weapon used, icon first, small name, then a big number labeled "Kills", "Slow" or "Stop", sorted most to least. Right card "Got past", only if something got through: creature icon, name, big number; tapping a row opens that creature's existing intel card. No hints or tower suggestions. Keep the existing mastery summary on this screen. Buttons: on a win "Next" (goes to the cutscene); on a loss "Map" (opens the level select: the title page level cards for now, the world map once it is built) and "Play again". No narrator audio.

While the Level Report or end screen is showing, stop the battle animation loop and show the battlefield as a frozen still image. Free any creature and effect objects from the finished level before the cutscene starts.
```

CLAUDE TESTS AFTER:
- Report only at level end; battle loop stopped behind it; no change to wave timing.

---

## S-90: Kill and leak tracking (data only)

Status: built (Mr. Scott built it directly, Studio 0b59a4f and dccbb86, Dec 5). Do not run again.
Goes with: CHECKLIST "Level report"

PASTE INTO AI STUDIO:

```
Add kill tracking to Rift Runners. Count kills per weapon type for the current level and all time per student. Save the all-time counts with the student's progress so they carry between devices. For support towers that slow or hold creatures (Frost Totem, Golem, and any future slow or block tower), count creatures slowed or held instead, since they rarely land the final hit. Also count which creature types get through to the anchor during the level, and how many of each. Do not change any balance, damage, timing, or crystal values. No visible changes yet except a debug log of the counts at the end of each level.
```

CLAUDE TESTS AFTER:
- git diff: counting only; Balance Lab results unchanged on one known level.

---

## S-89: World 3 Expert harder, two health numbers (robot fix plan step 7, first part)

Status: built and synced (Studio c997ad9; diff checked: only the two numbers, BUILD.md and the log)
Goes with: docs/BOT-FIX-PLAN.md step 7; Mr. Scott's Expert playtests Dec 4; data in docs/balance-sweeps/2026-12-04-step7-w3-expert.md

Why: Mr. Scott won every World 3 Expert level on the first try (Skyreach Bridge with 17 of 20 Anchor). World 1 and 2 Expert feel good and stay as they are. Claude ran the fixed robot (v2.8) on 8 Lab seeds per health number. Skyreach Bridge Expert has room: 0.35 to 0.38 drops the robot's best plan from 91 to 78 Anchor on fresh rolls (ramp target 80) and it still wins 99%. Stonewatch Pass Expert has little room: 0.30 to 0.31 drops it from 81 to 72 Anchor and it still wins 93%; 0.32 falls to 75% wins. Dawnbreak Terrace (W3-L1) Expert has no room on the robot (best plan already wins only 86% at 0.40), so it stays until Mr. Scott plays it again. Game numbers only; no Lab or robot change in this prompt.

PASTE INTO AI STUDIO:

```
Task S-89: make World 3 Expert a little harder. Do only this task.

Files to change: src/data/level1.ts (two numbers), BUILD.md, docs/SESSION-LOG.md. Leave every other file alone.

1. In src/data/level1.ts, level 'w3-l2' (Stonewatch Pass): change balance.expert from 0.30 to 0.31. Leave easy, normal and hard as they are.
2. In src/data/level1.ts, level 'w3-l3' (Skyreach Bridge): change balance.expert from 0.35 to 0.38. Leave easy, normal and hard as they are.
3. Change nothing else: no wave lists, no creature or defender numbers, no other level, no Lab or robot code (src/balance/ stays as it is). Level 'w3-l1' keeps expert 0.40.
4. In BUILD.md, "Mr. Scott's decisions", add: "World 1 and 2 Expert stay where they play now (Mr. Scott's playtest, Dec 4). World 3 Expert gets harder: Stonewatch Pass Expert 0.31, Skyreach Bridge Expert 0.38 (S-89). Dawnbreak Terrace Expert stays 0.40 until Mr. Scott plays it again. The robot fix plan step 8 (Rail question) waits until after this playtest."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

Must keep working: speech checking, tap mode, word audio, Spanish supports, save data and win badges, the Rail limit of 3, the 8% health spread, Teacher Mode playtest buttons, Balance Lab (it will now show Stonewatch Pass Expert below the old Expert ceiling line; that is expected).

Done when:
- w3-l2 balance is { easy: 0.20, normal: 0.44, hard: 0.28, expert: 0.31 }.
- w3-l3 balance is { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.38 }.
- No other file in src/ changed.
- Lint and build pass; BUILD.md decision added; session log entry added.
- Sync to GitHub (this is the whole batch).
```

CLAUDE TESTS AFTER:
- git diff of the sync: only the two numbers in src/data/level1.ts plus BUILD.md and the log.
- `golden_plans.ts check golden_9fe0712.json`: only w3-l2 and w3-l3 Expert lines may move.
- `w3x.ts` on w3-l2 Expert 0.31 and w3-l3 Expert 0.38, 8 seeds, matches the table in the step 7 sweep file (W3-L2 93W/72A, W3-L3 99W/78A).
- Mr. Scott plays Stonewatch Pass and Skyreach Bridge Expert (tries to a first win, Anchor left, towers used) and Dawnbreak Terrace Expert once more (Anchor left).

---

## S-88: Small random spread in creature health, game and Lab together (robot fix plan step 6)

Status: tested (passed, Test 50, Studio 9fe0712)
Goes with: docs/BOT-FIX-PLAN.md step 6 (idea 57, Fable R4); data in docs/balance-sweeps/2026-12-04-step6-health-spread.md

Why: Every creature of one type has exactly the same health. When a tower's hit lands right at that number, a 1% health change flips every one of them from one hit to two at once, and the result jumps (37 Anchor points in one 1% step with 3 Piercing Rails on Skyreach Bridge Expert). A spread of 8% either way softens that to 20 points. Claude tested it on a scratch copy of f257463: Lab random plans win moves 0.8 points on average (largest 2.5), so no level needs retuning because of it. One prompt, then sync.

PASTE INTO AI STUDIO:

```
Task S-88: small random spread in creature health, in the game and the Lab together. Do only this task.

Reference code: tools/studio-tests/step6_patch.py in the jimmaoscott-lang/rift-runners repo (read only). Claude ran it on a scratch copy of this repo. Copy its sim.ts logic exactly, in the same order, without the process.env switch; the order of random draws decides the numbers Claude checks.

Files to change: src/data/level1.ts, src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/bot.ts, labRunner.ts, testPlans.ts, labExtras.ts, every level, wave, tower and creature number, the difficulty dials, words, speech, audio, save data, the Spanish supports.

1. src/data/level1.ts: add and export
   export const CREATURE_HEALTH_SPREAD = 0.08;
   with the comment: "Each creature's health is multiplied by a random number from 1 - spread to 1 + spread when it spawns. Bosses and split children get no roll (Mr. Scott's robot fix plan step 6, S-88)."

2. src/game/CanvasBattleEngine.ts, spawnCreature: add a fifth parameter isSplitChild = false. Inside, before scaledHp:
   const spreadRoll = Math.random();
   const spread = (cfg.isBoss || isSplitChild) ? 1 : 1 + (spreadRoll * 2 - 1) * CREATURE_HEALTH_SPREAD;
   Multiply the existing product inside Math.round(...) by spread, as the last factor. hp and maxHp both use the new scaledHp.
   In the split code (cfg.splitsInto, where childHpMult is worked out) pass true as the fifth argument. Do not change childHpMult. Leave the wave spawn and the Cinder Imp summon calls as they are (they get a roll).

3. src/balance/sim.ts, the same change with its own random stream:
   a. Next to "private readonly rng: () => number;" add "private readonly hpRng: () => number;".
   b. Right after "this.rng = createRng(input.seed ?? 1);" add
      this.hpRng = createRng((((input.seed ?? 1) ^ 0x5bd1e995) >>> 0) || 7);
   c. spawnCreature: fifth parameter isSplitChild = false. Draw "const spreadRoll = this.hpRng();" on every call, bosses and split children included, then the same spread line as step 2 and the same last factor inside Math.round. Never use this.rng for the spread; word rolls and lanes must not shift.
   d. Pass true as the fifth argument in the split code.

4. src/balance/labTypes.ts: raise LAB_ROBOT_VERSION to 'v2.8 (S-88, Dec 4 2026)'. The robot did not change, but the battle did, so Lab numbers before and after must not be compared.

5. Health bars still show the share left of each creature's own maxHp. No screen shows health numbers today; do not add any.

6. Expected: Lab numbers move by about 1 point on average, up to about 3. That is correct. Do not change any level, wave, health, crystal or target number because of it.

7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-88: creature health varies 8% either way (bosses and split children excluded), game and Lab; robot v2.8." In BUILD.md add under Mr. Scott's decisions: "Dec 4: each creature's health varies at random by up to 8% either way when it spawns, in the game and the Lab. Bosses and creatures born from a split get no roll (robot fix plan step 6, S-88)."

Done when:
- Lint and build pass.
- In the game, Normal on Level 1 and one World 3 level: creatures of one type no longer all die to the exact same number of hits; health bars look normal; bosses are unchanged.
- The Lab header says Robot v2.8.
- Only the six files above changed.
- Sync now.
```

CLAUDE TESTS AFTER: diff touches only the six files. `s87_cells.ts` on the real Studio at Lab seeds 101 and 202 matches docs/balance-sweeps/step6-raw/sp08_101.txt and sp08_202.txt exactly (any gap means the draw order differs; trace it). Golden plans check: the 21 MOVED lines in step6-raw/golden_08.txt and no others; then re-save the golden set for the new build. In the browser, W1-L1 and W3-L3 at both sizes: read maxHp of 20 creatures of one type from the engine (spread within 0.92 to 1.08 of the base), bosses exact, Rift Splitter children (Wisps) carry the parent's health, health bars full at spawn, no page errors. Then play one level per world (Mr. Scott, by hand).

---

## S-74: Fire Foam coats creatures (look only)

Status: cancelled (replaced by S-78; the coat read as a hat, Mr. Scott Dec 3)
Goes with: Mr. Scott playtest Dec 3 (foam looks like "a flashlight"); STUDIO-TESTS problem 1 of Test 44

Why: Today a foamed creature shows four small dots at a fixed spot, the same size on a wisp and a brute, so it reads as a light, not foam. Mr. Scott wants foam that visibly coats the creature, like the glue in Bloons. This prompt changes only how foam looks. No numbers change, so the Balance Lab stays the same.

PASTE INTO AI STUDIO:

```
Task S-74: make Fire Foam visibly coat the creatures it hits, and leave foam splats on the ground. Look only. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts (drawCreatureSprite foam drawing, the foam projectile hit, a new foamSplats list drawn like craters), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, how foam slows and burns, src/balance/sim.ts, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio, the tutorial, the victory finish, save data.

1. In drawCreatureSprite, delete the block that starts "Sticky white foam blobs while foamed" (the four small blobs and small flames). Replace it with a foam coat drawn while cr.foamTimer is above 0. Everything below is sized from the creature's drawW and drawH, so a Brute gets a big coat and a Wisp a small one. Let coat = Math.min(1, cr.foamTimer / 1.0), so the coat fades out over its last second.
   a. Foam skin: for each creature sprite, build once and cache (a Map keyed by creature type) a cream copy of the sprite: an offscreen canvas the size of sprite.canvas, draw the sprite, then globalCompositeOperation 'source-in' and fill '#fff3dc'. Draw this copy inside the same transform as the sprite (right after the sprite's drawImage, before its ctx.restore), same rectangle, at globalAlpha 0.62 x coat. It must flip, bob and tilt with the creature.
   b. Goo cap: over the top 45% of the body, a lumpy cream cap made of 6 overlapping circles spread across 0.85 x drawW, each radius 0.16 to 0.22 x drawW. Fill '#fff7ed', outline '#fdba74' 2 px, alpha coat.
   c. Drips: 3 rounded drips hang from the lower edge of the cap, each 0.06 x drawW wide. Add a visual-only number to CreatureRuntime, foamAge: it counts up every frame while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. Each drip's length grows from 0.08 x drawH to 0.22 x drawH over the first 1.5 seconds of foamAge.
   d. Two small white shine arcs on the cap.
   e. Foam puddle: a cream ellipse under the creature's feet (drawn with the shadow, before the sprite), width 1.8 x the shadow radius, alpha 0.45 x coat.
   f. Falling drops: every 0.35 seconds while foamed, one cream drop falls from the cap to the creature's feet (reuse pushParticle).
   g. Reduced Motion and Focus Mode: draw the skin, cap, drips (at full length, still) and puddle. Skip the falling drops.
   h. Wildfire Foam keeps its current small flames for now, drawn on top of the cap (S-75 replaces them).
2. Foam splats on the ground: add a foamSplats list that works like craters (at most 18, oldest removed first, drawn on the ground layer where craters are drawn, under creatures, skipped in Focus Mode like craters). When a foam glob lands, add one splat at the landing point: an irregular blob of 7 lobes, radius 0.55 x the glob's splash radius, fill '#fff7ed' at alpha 0.75 with an orange rim '#fb923c' 2 px, life 2.5 seconds, fading over the last 1 second.
3. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam look (S-74): foam coats the creature (cream skin over the sprite, goo cap, drips, puddle) and leaves splats on the ground. Look only; numbers unchanged."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-74: Fire Foam visibly coats creatures and splats the ground (look only)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Skyreach Bridge, a creature hit by foam looks covered in cream goo with drips, not a few dots. A big creature gets a big coat.
3. The coat fades away about a second before the slow ends.
4. Each glob leaves a splat on the road that fades in a couple of seconds.
5. With Reduced Motion on, the coat still shows, without falling drops.

CLAUDE TESTS AFTER: diff touches only CanvasBattleEngine.ts, BUILD.md and the log; no change to sim.ts, bot.ts or DEFENDERS; screenshots of a foamed Brute, Wisp, Rime Hound and Crag Troll at both sizes, normal and Reduced Motion; frame rate with 20 foamed creatures; Lab W3-L3 rows identical.

---

## S-75: Mega Splatter splats, Wildfire bursts into flame after 2 seconds

Status: cancelled (folded into S-78)
Goes with: Mr. Scott playtest Dec 3 (no visible splatter; Wildfire "pretty bleh")

Why: Mega Splatter should look like one huge glob bursting over a crowd. Wildfire Foam should look like foam that catches fire: coat first, then flames burst out. That is a small rule change for Wildfire: the burn starts 2 seconds after a creature is first coated, instead of right away. Claude ran this in the Lab on Skyreach Bridge Normal and Hard: every number matched today's (the robot rarely picks Wildfire), so no balance change is needed.

PASTE INTO AI STUDIO:

```
Task S-75: give Mega Splatter a big splat and make Wildfire Foam burst into flame 2 seconds after it coats a creature. Do only this task. S-74 must be done first.

Files to change: src/game/CanvasBattleEngine.ts (foam projectile drawing and hit, the foam timer, drawCreatureSprite foam drawing), src/balance/sim.ts (the Wildfire burn start only), src/data/level1.ts (Wildfire desc only), src/data/ellSpanish.ts (Wildfire Spanish desc only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every number in DEFENDERS.foam, the slow, maxHits, foam length, Mega Splatter's rules, src/balance/bot.ts, every other defender and creature, waves and balance, words, speech, audio clips, the tutorial, the victory finish, save data.

1. Mega Splatter (foam specialty b), look only:
   a. Its flying glob is twice the size of the normal glob (core 16 px, glow 40 px) and wobbles as it flies.
   b. On landing: one big splat on the ground (the S-74 foamSplats list) with radius equal to the full splash radius and 12 lobes, plus 8 thin streaks flung outward from the center. Screen shake 3. Play sound.sfx('cannon', 80).
   c. For each creature it coats, a foam droplet flies in a short arc from the landing point to that creature over 0.25 seconds. The foam rules still apply at the moment of landing, as now; the droplets are only the look. Skip the droplets in Reduced Motion.
2. Wildfire Foam (foam specialty a), rule change in BOTH the engine and sim.ts, exactly the same:
   a. Use foamAge (S-74) in sim.ts too: it counts up while foamTimer is above 0 and goes back to 0 when foamTimer reaches 0. A new foam hit refreshes foamTimer but does not reset foamAge.
   b. The burn (burnDps damage each second) applies only while foamTimer is above 0 AND foamAge is 2.0 seconds or more. burnDps stays 10.
   c. The glob's own hit stays damage type 'fire', so a Crag Troll still stops healing as soon as it is hit. Do not change that.
3. Wildfire look in drawCreatureSprite:
   a. Before it lights (foamAge under 2.0): the normal cream coat from S-74 with a faint orange glow and 2 thin smoke wisps rising, so the student sees it is about to catch.
   b. The moment it lights (foamAge crosses 2.0): a flame burst on the creature, spawnExplosion at the middle of its body, size 40, 'fire', shake 0, plus a quick orange ring.
   c. While burning: the coat turns dark orange (draw the S-74 skin again tinted '#c2410c' at alpha 0.5), 4 to 5 flames rise from the cap, each 0.35 to 0.6 x drawH tall, flickering, with embers rising. This replaces the small flames from S-70.
   d. Reduced Motion: still show the tint and still flames, no flicker, embers or smoke.
4. New Wildfire text. level1.ts desc: "The foam bursts into flame 2 seconds after it lands. Burning creatures take damage, and fire stops healing." ellSpanish.ts: "La espuma estalla en llamas 2 segundos después de caer. Las criaturas en llamas reciben daño, y el fuego detiene la curación."
5. In BUILD.md, Mr. Scott's decisions, add: "Wildfire Foam (S-75): foam bursts into flame 2 seconds after it first coats a creature; the burn waits for that, the glob's own hit still stops Regen at once. Mega Splatter shows one big splat with droplets flying to each coated creature. Claude's Lab check: no balance change."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-75: Mega Splatter splat; Wildfire Foam bursts into flame after 2 seconds."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Mega Splatter: one huge glob, a big splat on the road, foam droplets flying onto the crowd.
3. Wildfire Foam: creatures look coated and smoking, then about 2 seconds later burst into flames and keep burning while coated.
4. A Crag Troll hit by Wildfire stops showing green healing sparks right away.
5. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: engine and sim foamAge and burn start match line for line; s69_71.py Wildfire timeline (no burn damage before 2.0 s, burn after; troll regen stops at hit); Mega Splatter still coats 12 of 15; Lab W3-L3 rows match docs/balance-sweeps/2026-12-03-rail-foam.md; screenshots before and after ignition.

---

## S-76: Rail Turret trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs more)

Status: cancelled (replaced by S-79, Rail field limit 3; Mr. Scott Dec 4)
Goes with: Mr. Scott playtest Dec 3 (Rail stack "massacres everything" on Expert); docs/balance-sweeps/2026-12-03-rail-foam.md

Why: Claude tested a Rail wall on the Lab robot before changing anything. With today's numbers, six Piercing Rails and nothing else win Skyreach Bridge Expert every time. The piercing is the whole trick: with no pierce, the same wall loses by Wave 4. A higher price alone does not stop it (even 80 more per Rail, the wall still wins every time). Both ideas together do. This is a trial on Skyreach Bridge Expert only, because the whole game leans on the Piercing Rail: making the change everywhere dropped every Expert level with Rails far below target, and World 3 Level 1 Expert became unwinnable. If it feels right, Claude retunes it for every Expert level later.

Lab results (8 rolls, Expert): today, Rail wall wins 100% keeping 63% of the Anchor; best plan 100% wins, 100% Anchor; random plans 26%. With this prompt (health 0.34): Rail wall wins 88% but keeps only 25% of the Anchor; best plan (3 to 4 Rails mixed with other towers) wins 100% keeping 72% (the Expert reference is 100% and 78%); random plans 1%.

PASTE INTO AI STUDIO:

```
Task S-76: on World 3 Level 3 (Skyreach Bridge) Expert only, make Piercing Rail hits weaken as they pass through creatures and make each extra Rail Turret cost more. Do only this task.

Files to change: src/data/level1.ts (LevelConfig, W3_LEVEL3, a new helper), src/game/CanvasBattleEngine.ts (Rail firing, building, the snapshot), src/App.tsx (bottom bar and Loadout prices), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), BUILD.md, docs/SESSION-LOG.md.
Leave alone: DEFENDERS.rail numbers, every other level and difficulty (they must play exactly as now), every other defender and creature, W3_LEVEL3 waves and its easy, normal and hard balance, words, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In LevelConfig add an optional setting:
   railRules?: Partial<Record<DifficultyId, { pierceFalloff: number; extraCostPerRail: number }>>;
   In W3_LEVEL3 add: railRules: { expert: { pierceFalloff: 0.6, extraCostPerRail: 50 } },
   and change W3_LEVEL3 balance expert from 0.35 to 0.34. Easy, normal and hard stay 0.34, 0.49, 0.31.
2. Add a helper in level1.ts, used by the engine, sim.ts and bot.ts:
   getDefenderBuildCost(level, difficulty, type, railsOnField) returns DEFENDERS[type].cost, except for 'rail' when level.railRules?.[difficulty] exists: DEFENDERS.rail.cost + extraCostPerRail x railsOnField (railsOnField = Rail Turrets already on the field). So on Skyreach Bridge Expert the first Rail costs 135, the second 185, the third 235. Selling a Rail lowers the next price again.
3. Building (engine): every place that checks or charges cfg.cost for a build uses the helper. The extra cost goes into def.spent, so selling refunds 70% of what was paid. The build toast reads: "Rail Turret (185 crystals). On Expert here, each extra Rail costs 50 more." Upgrade and specialty prices do not change.
4. Prices on screen: add the current build price for each defender to the battle snapshot, and have the bottom bar and the Loadout in App.tsx show that price (and use it for the can-afford check) instead of def.cost.
5. Pierce (engine and sim.ts, the same): in Rail firing, today the first creature takes full damage and every creature after it takes 85%. When level.railRules?.[difficulty] exists, creature number k after the first (k = 1, 2, 3) takes Math.round(baseDmg x pierceFalloff^k): Piercing Rail 62, then 37, 22, 13. Without railRules, keep 85% exactly as now. Look: the hit flash on each later creature is smaller by the same factor, so the student can see the shot weakening.
6. Balance Lab: sim.ts charges builds with the helper. bot.ts uses the helper wherever it estimates what a plan can afford, counting Rails already planned.
7. In BUILD.md, Mr. Scott's decisions, add: "Rail trial (S-76, Claude, Dec 3): on Skyreach Bridge Expert only, Piercing Rail hits weaken 40% per creature (62, 37, 22, 13) and each extra Rail Turret costs 50 more crystals. Expert balance 0.34. Lab (8 rolls): Rail wall wins 88% keeping 25% Anchor; best plan 100% wins, 72% Anchor; random plans 1%. Mr. Scott and his son judge it by playing. Do not spread it to other levels without Claude."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-76: Rail trial on Skyreach Bridge Expert (pierce weakens, each extra Rail costs 50 more)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge Expert: the Rail button shows 135, then 185 after one Rail is placed, 235 after two. Selling one brings the price back down.
3. Skyreach Bridge Normal, and Stonewatch Pass Expert: Rail always shows 135.
4. A Piercing Rail shot shows smaller hit flashes on the creatures behind the first.
5. Balance Lab, seed 101: only the Skyreach Bridge Expert row changes; every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only the listed files; allcells.ts on every level (all rows except W3-L3 Expert identical to Test 43); diag2.ts W3-L3 Expert 0.34 over 8 rolls matches docs/balance-sweeps/2026-12-03-rail-foam.md; rail_stack.ts wall plans in the real build; headless price check on the bottom bar and Loadout at both sizes, Spanish on and off; Mr. Scott and his son play Expert.

---

## S-73: Skyreach Bridge gets its own waves and balance (Rime Hounds and Spire Wyverns join the fight)

Status: tested (Test 43, passed)
Goes with: CHECKLIST W3-L3; Test 42; docs/balance-sweeps/2026-12-03-w3l3-s73.md

Why: Skyreach Bridge still borrows the Stonewatch Pass waves, so the new creatures never appear. This list follows the wave design rules: a lone Rime Hound scouts Wave 1, a lone Spire Wyvern scouts Wave 2, small hound packs from Wave 2 on, weight in Waves 5 and 6, and a Rime Hound rush closes Wave 7. Cinder Imps and Splitters are out (the hounds are this level's fast creature). Claude tested it on the Lab robot over 8 rolls with S-72 in place; all four difficulties land on target.

PASTE INTO AI STUDIO:

```
Task S-73: give World 3 Level 3 (Skyreach Bridge) its own waves and balance numbers. Do only this task. S-72 must be done first.

Files to change: src/data/level1.ts (W3_LEVEL3 only: waves and balance), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL2 and every other level, W3_LEVEL3 words, runes, map, defenders, startCrystals (stays 520), countScale (stays normal 0.77), every creature and defender, the Balance Lab code, speech, audio, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. In W3_LEVEL3, set its own balance (instead of the one copied from W3_LEVEL2):
   balance: { easy: 0.34, normal: 0.49, hard: 0.31, expert: 0.35 },
2. In W3_LEVEL3, set its own waves (instead of the ones copied from W3_LEVEL2). No wavesByDifficulty. Exactly:
   waves: [
     { hp: 1.12, groups: [ { type: 'shieldbearer', count: 4, gap: 2.7 }, { type: 'galewraith', count: 4, gap: 2.1, delay: 3.5 }, { type: 'rimehound', count: 1, gap: 1, delay: 9 } ] },
     { hp: 1.3, groups: [ { type: 'galewraith', count: 6, gap: 1.75 }, { type: 'shrieker', count: 3, gap: 1.85, delay: 3 }, { type: 'shieldbearer', count: 4, gap: 2.4, delay: 6.5 }, { type: 'wyvern', count: 1, gap: 1, delay: 10 }, { type: 'rimehound', count: 4, gap: 0.8, delay: 13 } ] },
     { hp: 1.5, groups: [ { type: 'galewraith', count: 7, gap: 1.5 }, { type: 'weaver', count: 4, gap: 3, delay: 2.5 }, { type: 'wyvern', count: 3, gap: 2.2, delay: 5.5 }, { type: 'cragtroll', count: 2, gap: 3, delay: 8 }, { type: 'rimehound', count: 5, gap: 0.7, delay: 11 } ] },
     { hp: 1.74, groups: [ { type: 'shieldbearer', count: 6, gap: 1.95 }, { type: 'shellback', count: 2, gap: 2.6, delay: 2.5 }, { type: 'galewraith', count: 8, gap: 1.35, delay: 4.5 }, { type: 'wyvern', count: 4, gap: 1.9, delay: 7 }, { type: 'shrieker', count: 4, gap: 1.4, delay: 9 }, { type: 'rimehound', count: 6, gap: 0.6, delay: 12 } ] },
     { hp: 2.0, groups: [ { type: 'galewraith', count: 9, gap: 1.2 }, { type: 'shellback', count: 3, gap: 2.4, delay: 2.2 }, { type: 'cragtroll', count: 3, gap: 2.6, delay: 5 }, { type: 'weaver', count: 4, gap: 2.5, delay: 7.5 }, { type: 'wyvern', count: 5, gap: 1.7, delay: 9.5 }, { type: 'rimehound', count: 8, gap: 0.55, delay: 12 }, { type: 'brute', count: 3, gap: 2.8, delay: 14 } ] },
     { hp: 2.28, groups: [ { type: 'galewraith', count: 10, gap: 1.1 }, { type: 'shieldbearer', count: 7, gap: 1.7, delay: 2 }, { type: 'shellback', count: 4, gap: 2.2, delay: 4.5 }, { type: 'wyvern', count: 6, gap: 1.5, delay: 7 }, { type: 'shrieker', count: 5, gap: 1.2, delay: 9 }, { type: 'cragtroll', count: 3, gap: 2.2, delay: 11.5 }, { type: 'rimehound', count: 10, gap: 0.5, delay: 14.5 } ] },
     { hp: 2.55, groups: [ { type: 'galewraith', count: 10, gap: 1 }, { type: 'shellback', count: 5, gap: 2, delay: 2 }, { type: 'shieldbearer', count: 7, gap: 1.6, delay: 4 }, { type: 'weaver', count: 5, gap: 2.1, delay: 6.5 }, { type: 'wyvern', count: 7, gap: 1.4, delay: 8.5 }, { type: 'brute', count: 4, gap: 2.35, delay: 11 }, { type: 'rimehound', count: 8, gap: 0.7, delay: 20 } ] },
   ],
   W3_LEVEL2 must keep its own waves and balance exactly as they are now.
3. The Intel button in Skyreach Bridge should now list the Rime Hound and the Spire Wyvern (it lists the creatures in the level's waves). Their card text is already in src/data/intel.ts from S-71; do not change it. Every word on both cards must play in Leda's voice when tapped. If a word has no clip, record it in Leda's voice and run npm run check:audio (0 problem clips).
4. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) has its own waves (S-73): Rime Hound scout in Wave 1, Spire Wyvern scout in Wave 2, hound packs from Wave 2, a Rime Hound rush closes Wave 7; no Cinder Imps or Splitters. Balance easy 0.34, normal 0.49, hard 0.31, expert 0.35 (Claude, Lab robot, 8 rolls). Do not change without Claude."
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-73: Skyreach Bridge has its own waves and balance; Rime Hounds and Spire Wyverns in the fight."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge on Normal: one fast icy hound runs alone near the end of Wave 1; one Spire Wyvern flies alone in Wave 2; Stonewatch Pass still plays its own waves (a lone Crag Troll in its Wave 1).
3. A Frost Totem shows "Frostproof!" once when a hound walks through it, and the hound does not slow; Fire Foam slows it.
4. Intel in Skyreach Bridge shows Rime Hound and Spire Wyvern cards, and tapped words play in Leda's voice.
5. Balance Lab, seed 101, Skyreach Bridge row: random plans win about Easy 92, Normal 61, Hard 54, Expert 22 (Hard is a lucky roll, Normal a slightly unlucky one; the 8-roll averages are 91, 65, 46, 26). Every other row matches its last run.
6. Synced to GitHub (end of batch).

CLAUDE TESTS AFTER: diff touches only W3_LEVEL3 waves and balance; W3_LEVEL2 unchanged; allcells.ts on every level (all other rows identical to Test 42); diag2.ts on W3-L3 over 8 rolls matches docs/balance-sweeps/2026-12-03-w3l3-s73.md; headless Wave 1 and 2 scout timing; s71_intel.py taps every word on both new cards; Mr. Scott plays it once on Normal.

---

## S-72: Lab robot: the "fast pack" rule is for frostproof creatures only

Status: tested (Test 43, passed)
Goes with: Test 42 problem 1

Why: S-71 taught the Lab robot to answer fast packs (speed 2.0 or more) with Fire Foam, a Golem or a Tesla Spire. Claude's prompt set that line at speed 2.0, which also catches Wisps, Bats and Cinder Imps. So the robot now builds differently in every World 1 to World 3 level, and its numbers drifted far from the tuned ones (for example World 1 Level 2 Normal: random plans 66% to 52%, best plan 100% to 70%). The game itself did not change; only the robot's measuring did. Claude tried this fix on a copy: all 48 older rows match the old robot exactly again.

PASTE INTO AI STUDIO:

```
Task S-72: in the Balance Lab robot, the fast-pack rule from S-71 applies only to frostproof creatures (the Rime Hound). Do only this task.

Files to change: src/balance/bot.ts only (two lines), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other line of bot.ts, sim.ts, the game engine, every level, creature and defender, words, speech, audio, save data, EXPERT_CEILING.

1. In analyzeWaveThreats in src/balance/bot.ts, change
     if (cfg.speed >= 2.0) {
   to
     if (cfg.speed >= 2.0 && cfg.frostproof) {
2. In getTowerEffectiveness in src/balance/bot.ts, change
     if (cfg.speed >= 2.0 && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   to
     if (cfg.speed >= 2.0 && cfg.frostproof && (type === 'foam' || type === 'golem' || type === 'tesla')) eff *= 1.35;
   Change nothing else.
3. In BUILD.md, Mr. Scott's decisions, add: "The Lab robot's fast-pack answer (Fire Foam, Golem, Tesla) applies only to fast frostproof creatures, so World 1 to World 3 Level 2 Lab numbers match their tuning (S-72)."
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-72: Lab fast-pack rule limited to frostproof creatures; older Lab rows back to their tuned values."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game plays exactly as before (the Lab robot is the only thing changed).
3. Balance Lab, seed 101: World 1 Level 2 Normal shows random plans 66% and 100W/99A again.

CLAUDE TESTS AFTER: diff is the two lines; allcells.ts on every level matches the pre-S-71 robot exactly (Test 42 table).

---

## S-71: Rime Hound and Spire Wyvern (new creatures for Skyreach Bridge)

Status: tested (passed, Test 42; robot fast-pack rule fixed in S-72)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge)

Why: Skyreach Bridge gets two new creatures that need a mix of defenders. Rime Hounds run in fast packs and shrug off ice, so the Frost Totem stops working on them and the new Fire Foam Tower earns its place. The Spire Wyvern flies over the bridges, so foam and trail defenders cannot touch it. This prompt adds them to the game and the Lab with Intel cards. They do not go into any wave yet; S-72 does that after Claude tests the waves on the Lab robot.

PASTE INTO AI STUDIO:

```
Task S-71: add two new creatures, the Rime Hound and the Spire Wyvern. Do only this task. Do not put them in any wave yet.

Files to change: src/data/level1.ts (CreatureType, CreatureDef, CREATURES), src/game/CanvasBattleEngine.ts (the frostproof rule, drawing), src/balance/sim.ts and src/balance/bot.ts (same rules), src/game/sprites.ts (two new sprites), two new sprite images in src/assets/images, src/data/intel.ts (two cards), BUILD.md, docs/SESSION-LOG.md.
Leave alone: every existing creature and defender, every level's waves and balance numbers, words, speech, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add to CreatureDef an optional field frostproof?: boolean.
2. Frostproof rule (engine and sim.ts, same code). A frostproof creature is never slowed or frozen by:
   - the Frost Totem ring (all levels, Glacier Totem and Blizzard Totem). Blizzard Totem's damage still hurts it.
   - the Glacier Totem's freeze (freezeEvery).
   - the Time Freeze hero power (it keeps running while others are frozen).
   Every other slow still works on it: Fire Foam, Spike Pit slow, Gravity Snare, Gravity Well.
   Look: no frost tint on a frostproof creature inside a Frost ring. The first time one walks into a Frost ring in a battle, show floating text "Frostproof!" over it once.
3. Rime Hound: id 'rimehound', name "Rime Hound", hp 80, speed 2.4, anchor 1, shards 3, hit 8, size 0.9, frostproof true.
   Sprite: a lean wolf-like hound with pale blue frost-crusted fur, icicle spikes along its back and glowing cyan eyes, hand-inked, 1:1 on pure white, facing the same way as the other walking creatures. Under 120 KB.
4. Spire Wyvern: id 'wyvern', name "Spire Wyvern", hp 150, speed 1.35, anchor 2, shards 6, hit 14, size 1.15, flying true, armor 0.3, gravityResist 0.6.
   Sprite: a lean gray-silver wyvern with leathery wings, stone-colored scales and purple rift light in its wing veins, hand-inked, 1:1 on pure white, same facing as the other fliers. Under 120 KB.
5. Intel cards in src/data/intel.ts (exact text):
   rimehound:
     does: "Rime Hounds run in fast packs. Ice cannot slow them, so a Frost Totem and Time Freeze do nothing to them."
     beats: "Sticky foam still slows them down. A Golem can block the pack, and a Tesla Spire can zap the whole group."
     esDoes: "Los Rime Hounds corren en grupos rápidos. El hielo no los frena, así que un Frost Totem y Time Freeze no les hacen nada."
     esBeats: "La espuma pegajosa sí los frena. Un Golem puede bloquear al grupo, y una Tesla Spire puede electrocutar a todos."
   wyvern:
     does: "The Spire Wyvern flies over the bridges, so foam, spikes and Golems cannot touch it. Its scales block some damage."
     beats: "Archers, Tesla Spires and Rail Turrets can hit it in the air, so mix them in with your foam."
     esDoes: "El Spire Wyvern vuela sobre los puentes, así que la espuma, los pinchos y los Golems no lo tocan. Sus escamas bloquean algo de daño."
     esBeats: "Los Archers, las Tesla Spires y las Rail Turrets pueden darle en el aire, así que combínalos con tu espuma."
   World 3 cards use tap-a-word audio. Every word on these cards must play in Leda's voice when tapped. If a word has no clip yet, record it in Leda's voice and run npm run check:audio (0 problem clips).
6. Balance Lab: sim.ts applies the frostproof rule exactly like the game. In bot.ts the counter-aware buyer does not count the Frost Totem as a slow for a level whose creatures are mostly frostproof, and treats Fire Foam, Golem and Tesla as counters for fast packs (speed 2.0 or more). Fliers already need Archer, Tesla or Rail; keep that rule.
7. In BUILD.md, Mr. Scott's decisions, add: "Rime Hound (fast packs, frostproof: Frost Totem, Glacier freeze and Time Freeze do not slow it; foam, spikes and gravity still do) and Spire Wyvern (flier, armor 0.3) are Skyreach Bridge's new creatures (S-71). Starting numbers; Claude tunes them and places them in waves (S-72)."
8. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-71: Rime Hound and Spire Wyvern added (not in waves yet)."
9. This prompt adds art and audio: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass, and npm run check:audio shows 0 problem clips.
2. No level's waves changed: every level plays exactly as before.
3. In Teacher Mode, the Intel card text is correct for both creatures, and every word on the cards plays in Leda's voice when tapped.
4. Both sprites show on a clean background (no white box).
5. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: force-spawn Rime Hounds into a Frost ring, a Glacier freeze and Time Freeze (no slow, "Frostproof!" once), then into foam and a Spike Pit (slowed); Spire Wyvern never targeted by Foam, Spike, Golem or Acid; game and Lab sim match on one fixed setup; card word clips; then design the S-72 waves on the Lab robot over 8 rolls.

---

## S-70: Fire Foam Tower (new defender for Skyreach Bridge)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott's tower idea (Nov 29)

Why: Mr. Scott's own tower idea. It sprays sticky foam that keeps slowing creatures after they walk away, which the Frost Totem cannot do. The Rime Hounds in S-71 shrug off ice, so the foam becomes the student's main slow in this level. Upgrades make the foam last longer; one specialty sets it on fire, the other splatters a whole crowd.

PASTE INTO AI STUDIO:

```
Task S-70: add a new defender, the Fire Foam Tower, unlocked in World 3 Level 3 (Skyreach Bridge). Do only this task.

Files to change: src/data/level1.ts (DefenderType, DEFENDERS, ALL_DEFENDER_ORDER, W3_LEVEL3.defenders), src/game/CanvasBattleEngine.ts (firing, the foam timer, drawing), src/balance/sim.ts and src/balance/bot.ts (the same rules, so the Balance Lab matches the game), src/game/sprites.ts (new sprite), one new sprite image in src/assets/images, src/data/ellSpanish.ts (Spanish name and descriptions), BattleHUD.tsx only if a defender list there needs the new type, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other defender and creature, every level's waves and balance numbers, World 3 Levels 1 and 2 and every earlier level, words, speech, audio clips, the tutorial, the victory finish, save data, EXPERT_CEILING.

1. Add DefenderType 'foam', named "Fire Foam Tower", shortName "Foam", kind 'tower'. Add it to the end of ALL_DEFENDER_ORDER.
   desc: "Sprays sticky foam that keeps slowing creatures even after they walk away. Ground creatures only."
2. Numbers (starting numbers; Claude retunes them after testing):
   - cost 105, up [70, 110]
   - Level 1: dmg 4, range 5.4, rate 0.9, splash 1.5, maxHits 3, foam 2.5, slow 0.45
   - Level 2: dmg 5, range 5.8, rate 0.95, splash 1.6, maxHits 3, foam 3.0, slow 0.48
   - Level 3: dmg 6, range 6.2, rate 1.0, splash 1.7, maxHits 4, foam 3.5, slow 0.5
   - Specialty a, "Wildfire Foam", cost 170: dmg 6, range 6.4, rate 1.0, splash 1.8, maxHits 4, foam 3.5, slow 0.5, burnDps 10. desc: "The foam catches fire. Foamed creatures burn, and burning stops healing."
   - Specialty b, "Mega Splatter", cost 170: dmg 5, range 6.6, rate 0.55, splash 3.2, maxHits 12, foam 3.5, slow 0.5. desc: "One huge glob coats a whole crowd in foam."
3. How it fires: like the Acid Sprayer's lobbed glob (copy that code path), with these differences:
   - It never targets flying creatures.
   - Damage type 'physical'. Wildfire Foam's damage type is 'fire' (so it sets burnTimer and stops Regen, like the Ember Cannon).
   - It hits at most maxHits creatures in the splash, the ones nearest the landing point.
   - Add a new creature timer, foamTimer (in CreatureRuntime in the engine and in sim.ts). Every creature hit gets foamTimer = foam seconds, times (1 - slowResist x 0.5).
   - While foamTimer is above 0 the creature is slowed: slowMult is at most 1 - slow x (1 - slowResist), the same formula the Frost Totem uses. Count foamTimer down every frame. A stronger slow from another defender still wins, the same as today.
   - Wildfire Foam only: while foamTimer is above 0 the creature takes burnDps fire damage per second (damage type 'fire', so burnTimer stays set).
   - Look: a white-orange foam glob and a foam splash. A foamed creature shows white foam blobs on it while foamTimer is above 0, with small flames for Wildfire Foam. No extra effect in Focus Mode or Reduced Motion beyond the blobs.
4. Sprite: a 1:1 hand-inked sprite on a pure white background, matching the other World 3 towers: a stout brass and stone tower with a wide nozzle on top, a glass tank of glowing orange foam, and small vents. Under 120 KB. Same sprite for all levels of the tower, the way the other towers do.
5. Unlock: add 'foam' to the end of W3_LEVEL3.defenders. No other level gets it yet.
6. Spanish (ellSpanish.ts): nameEs "Torre de Espuma de Fuego", descEs "Rocía espuma pegajosa que sigue frenando a las criaturas aunque se alejen. Solo criaturas de tierra." Specialty a: "Espuma Incendiaria", "La espuma se prende fuego. Las criaturas con espuma se queman, y el fuego detiene la curación." Specialty b: "Mega Salpicadura", "Una bola enorme cubre de espuma a todo un grupo."
7. Balance Lab: sim.ts plays the Fire Foam Tower exactly like the game (same targeting, maxHits, foamTimer, slow, Wildfire burn, no fliers). In bot.ts, random plans may pick it whenever the level offers it. The counter-aware buyer treats it as a slow (like Frost) and Wildfire Foam as a counter for regen creatures (like Ember and Acid).
8. In BUILD.md, Mr. Scott's decisions, add: "Fire Foam Tower (S-70): Mr. Scott's tower idea, World 3 Level 3's new defender. Sticky foam slows ground creatures and lasts 2.5 to 3.5 seconds after a hit; Wildfire Foam burns and stops Regen; Mega Splatter coats up to 12. Starting numbers; Claude tunes them."
9. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-70: Fire Foam Tower added to Skyreach Bridge."
10. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the Fire Foam Tower in the Loadout; Stonewatch Pass and earlier levels do not.
3. It shoots foam at ground creatures only. Creatures it hits show foam and stay slow for a couple of seconds after they leave its range.
4. Wildfire Foam makes foamed creatures burn; a Crag Troll stops showing green healing sparks while foamed.
5. Mega Splatter coats a big group with one shot.
6. Spanish captions show the Spanish name and description.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; headless on Skyreach Bridge: place a Foam Tower, force-spawn ground creatures and a flier, check no shots at fliers, maxHits, foamTimer length with and without slowResist, slow lasting after leaving range, Wildfire burn and burnTimer against a Crag Troll, Mega Splatter count; game and Lab sim match on one fixed wave; sprite size and keying; Spanish text.

---

## S-69: Skyreach Bridge gets its own map (three spires, two rope bridges)

Status: tested (passed, Test 42)
Goes with: docs/WORLD3-PLAN.md (Skyreach Bridge), Mr. Scott (Dec 2: no reused maps)

Why: World 3 Level 3 borrows the Stonewatch Pass map. This prompt gives it its own map only. Waves, creatures and balance stay borrowed for now; the new defender (S-70), creatures (S-71) and waves (S-72) come next.

PASTE INTO AI STUDIO:

```
Task S-69: give World 3 Level 3 (Skyreach Bridge) its own battlefield map. Do only this task.

Files to change: src/data/level1.ts (W3_LEVEL3 map fields only), src/game/sprites.ts (the 'w3-l3' map entry only), one new image in src/assets/images, BUILD.md, docs/SESSION-LOG.md.
Leave alone: W3_LEVEL1, W3_LEVEL2 and their maps, every other level, W3_LEVEL3 words, runes, waves, balance, defender list, cutscenes and locks, every creature and defender, speech, audio, the tutorial, the victory finish, save data, the Balance Lab code and EXPERT_CEILING.

1. Make a new battlefield image: src/assets/images/map_w3_l3_skyreach_bridge_<id>.jpg, 1400 x 782, JPG, under 300 KB.
   Style: the same World 3 look as the Dawnbreak Terrace and Stonewatch Pass maps (2.5D top-down hand-inked illustration, sunlit, pale cobblestone road the same width). This level is high above the clouds: three flat-topped stone spires with grass on top, rising out of a sea of white clouds. Open buildable grass on the spire tops, no painted tower pads.
   Layout (positions are fractions of width and height, measured from the top left):
   - Left spire (top roughly x 0.06 to 0.32, y 0.08 to 0.42). The purple rift swirls inside a broken stone arch near its top left (about 0.12, 0.16). The road leaves the arch, curves across the spire top and reaches its right edge (about 0.31, 0.34).
   - First rope-and-plank bridge: from (0.31, 0.34) down and right across the clouds to the center spire (about 0.43, 0.42).
   - Center spire, the biggest (top roughly x 0.42 to 0.70, y 0.28 to 0.66). The road makes a wide loop around it: it arrives at the upper left (about 0.44, 0.40), runs right across the top (about y 0.34), down the right side (about x 0.66), and back left along the bottom (about y 0.60) to the lower left of the spire (about 0.47, 0.62). The open grass inside the loop is wide enough for several towers.
   - Second rope-and-plank bridge: from (0.47, 0.62) down and slightly left across the clouds to the lower spire (about 0.42, 0.72).
   - Lower spire (top roughly x 0.32 to 0.56, y 0.70 to 0.95). The road ends at the Rift Anchor (tall carved dark stone obelisk with a glowing cyan runic orb, on a round stone platform) at about (0.45, 0.85).
   - Both bridges are narrow planks on ropes with clouds below. Nothing but clouds under and beside them.
   - Keep the bottom-left corner (left 28 percent, bottom 18 percent) clouds only, so the Rift Locks bar stays clear. Keep the right 12 percent of the image clouds or a distant spire, with nothing the student needs there.
   - No text, labels or UI in the image.
2. In src/game/sprites.ts point 'w3-l3' at the new image. 'w3-l2' stays on the Stonewatch Pass image.
3. In W3_LEVEL3 (src/data/level1.ts) give the level its own map fields instead of copying W3_LEVEL2:
   - pathUv: trace the center line of the painted road from the rift arch to the Anchor platform, 22 to 30 points, so creatures walk on the road and across both bridges.
   - riftUv at the arch, campUv on the Anchor platform, wardenUv on open ground just right of the Anchor.
   - riverUv: [].
   - noBuildPolys: all the clouds around and between the spires, the spire cliff edges, the rift arch, and the clouds under both bridges. Label each one. Towers may go on all open grass on the three spire tops, including inside the center loop. Towers can never sit on a bridge.
   - backdropImage: the new image.
4. Trail defenders (Spike Pit, Golem, Gravity Snare) must snap to the road, including onto both bridges. The existing rule stays: no trail defenders in the first quarter of the trail.
5. If src/balance/bot.ts has map-specific tower spots for 'w3-l3' (it should not), remove only that. Change nothing else in the Balance Lab.
6. In BUILD.md, Mr. Scott's decisions, add: "Skyreach Bridge (W3-L3) map: three spires above the clouds joined by two rope bridges; the road loops around the center spire; bridges are trail only (S-69)."
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-69: Skyreach Bridge has its own three-spire map; waves and balance unchanged."
8. This prompt adds art: remind Mr. Scott to sync now.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Skyreach Bridge shows the new spire map; Stonewatch Pass still shows its switchbacks.
3. Creatures walk on the painted road the whole way, including across both bridges.
4. Towers cannot go on the clouds or the bridges; they can go on all three spire tops and inside the center loop.
5. A Spike Pit snaps onto a bridge.
6. Nothing important sits under the Rift Locks bar in the bottom-left corner.
7. Synced to GitHub.

CLAUDE TESTS AFTER: diff touches only the listed files; overlay pathUv and noBuildPolys on the image (tools/studio-tests/overlay.py) at both sizes and check the road match; force-spawn creatures and watch them cross both bridges; try towers on every no-build area, both bridges and inside the loop; Spike Pit on each bridge; Lab run on W3-L3 (all four difficulties) to see where the borrowed waves land before S-72.

---

## S-68: Speak mode checks the long u in cube, cute and use

Status: tested (passed, Test 42)
Goes with: Test 41 problem 1; S-65 Azure benchmark (Studio SESSION-LOG, Dec 3)

Why: Azure sends the long u in cube, cute, mule, mute, fuse, fume, use and the runes pume, vune and hube as one combined sound, "ju". The game's vowel list has no "ju", so speak mode skips the vowel check for those words and passes anything Azure scores 40 or more. The S-65 benchmark proved it: "cub" passed for "cube" 4 out of 4 times. A student who drops the silent e still earns the word. Claude tried this one change on a copy of the Studio code: cub, cab and cut now miss, a correct cube still passes, and the 150 saved mic tries from World 1 and 2 score exactly the same.

PASTE INTO AI STUDIO:

```
Task S-68: score Azure's combined "ju" sound as the vowel u, so speak mode checks the long u in cube, cute, mule, mute, fuse, fume, use, pume, vune and hube. Do only this task.

Files to change: src/lib/speech.ts (scoreAzureWord only), BUILD.md (section 4 C only), docs/SESSION-LOG.md.
Leave alone: every word list, the tap-only (noSpeak) list, PATTERN_RULES, audio, the engine, the Balance Lab, every other function in speech.ts.

1. In scoreAzureWord, find this line:
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = w.phonemes || [];
   Replace it with:
     // Azure sends long u after a y sound (cube, use) as one combined 'ju' sound. Score it as the vowel u.
     const juToU = (q: string) => (q === 'ju' ? 'u' : q);
     const ph: Array<{ p: string; score: number; best?: Array<{ p: string; score: number }> }> = (w.phonemes || []).map(
       (q: any) => ({ ...q, p: juToU(q.p), best: Array.isArray(q.best) ? q.best.map((b: any) => ({ ...b, p: juToU(b.p) })) : q.best })
     );
   Change nothing else in speech.ts.

2. Rerun the multi-voice Azure speech benchmark (BUILD.md section 4 B) on cube, cute, mule, mute, fuse, fume, use, pume, vune, hube, tube and rule read correctly, plus these swaps that must miss: cub for cube, cut for cute, mutt for mute, fuzz for fuse, up for use, hub for hube. List every result in the session log. If a correct reading now fails, or a swap still passes, stop and report it to Mr. Scott; do not change anything else to fix it.

3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-68: Azure's combined ju sound is scored as long u; cub for cube now misses." In BUILD.md section 4 C, add to the Silent-E line: "Azure's combined 'ju' sound (cube, use) is scored as the vowel u."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and the session log lists the benchmark results with every swap missing.
2. Speak mode in Skyreach Bridge: say "cube" clearly and it passes; say "cub" for cube and it misses.
3. A World 1 short u word (like "cub" or "sun") still passes when read right.

CLAUDE TESTS AFTER:
- Diff touches only the listed files and only that line in speech.ts.
- tools/studio-tests/s65_ju.mts: cube passes; cub, cab, cut and hub miss.
- mic_replay.mts on all three fixtures in plain, grace and Spanish modes: same results as before S-68.
- s64_speech.mts: all 24 cases as expected.

---

## S-55: Victory finish (watch the last creature fall, earn stars, fade into the cutscene)

Status: tested (passed, Test 36)
Goes with: CHECKLIST victory finish (Mr. Scott, Nov 30)

Why: when the last creature dies, the game jumps away in the same instant. The student never sees the battle end. Wanted: the last creature falls, a short celebration with stars, then a smooth fade into the victory cutscene.

PASTE INTO AI STUDIO:

```
Task S-55: add a victory finish. Do only this task.

Files to change: src/game/CanvasBattleEngine.ts, src/components/BattleHUD.tsx, src/App.tsx (wiring and the new phase only), src/components/CutscenePlayer.tsx (victory fade-in only), src/index.css, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance (the Balance Lab), level data, balance, waves, star thresholds, crystals, words, speech, audio files, cutscene art and narration, the tutorial, ResultsScreen, save data, and everything about losing.

1. In CanvasBattleEngine.ts add a new phase 'victory'. Use it in two places in the wave completion check: (a) the Final Wave is cleared, (b) the last Bonus Surge wave is cleared. Bank the win, stars, anchor and wave bonus exactly as now, but do not show the milestone panel or call finishBattle yet.
2. While the phase is 'victory': keep drawing and keep running effects (stepEffects) so the last death, explosions and sparks finish. Do not run stepSimulation. Clear projectiles still in the air. Clear the selected tower and build selection. Ignore battlefield clicks, hero powers, Send Wave, upgrade, sell and Start Bonus Surge. Set music to calm and play sfx('win') once (remove the second 'win' sound when the milestone panel opens). Add gold and cyan spawnBurst effects at the Anchor, except in Focus Mode or Reduced Motion.
3. Run a victory hold timer of 1.5 real seconds (not affected by game speed; it waits while paused or while Settings is open).
   - After the hold, if this was the Final Wave and the level has Bonus Surge waves: switch to phase 'milestone' (the existing panel).
   - Otherwise (no Bonus Surge on this level, or the last Bonus wave was just cleared): stay in 'victory' and set a snapshot flag victoryReady = true.
4. In BattleHUD.tsx, when phase is 'victory' and victoryReady is true, show a centered panel in the same style as the milestone panel:
   - Three large stars. Earned stars pop in one at a time, 0.45 seconds apart, each with sfx('tap'). Stars not earned stay gray.
   - Title: "Rift Sealed!" and, when Spanish captions are on, "¡Grieta sellada!" under it.
   - One large button: "Continue" (Spanish captions on: "Continue · Continuar"). The panel waits for the button. No countdown.
   - The stars shown are the same number the results screen will show.
5. In the existing milestone panel, pop its earned stars in the same way.
6. Fade out: pressing Continue, or "Seal the Rift & Finish Level" on the milestone panel, fades the battle screen to black over 0.6 seconds, then finishes the level the same way as now (finishBattle with a win). Block double presses. The victory cutscene then fades in from black over 0.6 seconds. The defeat cutscene is unchanged.
7. If the Anchor falls (including during Bonus Surge), behave exactly as now: no victory finish.
8. Reduced Motion or Focus Mode: no pop animation, no bursts, no fades. Stars appear at once. The 1.5 second hold stays.
9. In BUILD.md, Mr. Scott's decisions, add: "Victory finish (Mr. Scott, Nov 30; Claude, S-55): after the last creature falls the battle holds 1.5 seconds, then shows stars, then fades into the victory cutscene when the student continues. No countdown."
10. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-55: victory finish with a short hold, star celebration and fade into the victory cutscene."
11. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass.
- Win a level with Bonus Surge (World 1 Level 1): you see the last creature die, about 1.5 seconds pass, then the milestone panel appears with stars popping in. "Seal the Rift & Finish Level" fades into the victory cutscene, then results with the same stars.
- Choose Bonus Surge and clear all 3 waves: hold, star panel with Continue, fade, cutscene, results.
- Win World 1 Level 5 (no Bonus Surge): hold, star panel with Continue, fade, cutscene, results.
- Losing looks the same as before.
- With Reduced Motion on, the stars and screens appear without animation.
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff touches only the listed files; headless at 1366 x 768 and 1093 x 614, force a win with and without Bonus Surge and a finished Bonus Surge; screenshot the hold and both panels; check the win and stars save once; check a loss, Reduced Motion and the console. Mr. Scott checks by hand: sound and feel.

---

## S-54: Tutorial ends with "keep reading" instead of forcing Wave 1

Status: tested (passed, Test 35)
Goes with: Mr. Scott's tutorial report (Dec 2), Test 33

Why: World 1 Level 1 starts with 105 crystals. The tutorial has the student read 1 word (+12), build an Archer (60) and a Spike Pit (40), which leaves about 17. Step 10 then says the Archer can be made stronger, but an upgrade costs 145. Step 15 is the only way out and it forces Wave 1, so the student starts the first battle broke, with 7 words still left before the wave would normally come. Fix: step 10 says upgrades come later, and step 15 points at the Rune Forge, tells the student to keep reading, and ends the tutorial with a button. Wave 1 then comes the normal way (after the level's words, or when the student taps the wave button).

```
Task S-54: fix the end of the World 1 Level 1 tutorial. Do only this task.

Files to change: src/data/tutorial.ts, src/components/SpotlightTutorial.tsx (button label only), public/assets/audio/tts-cache/Leda_tut_10.mp3, public/assets/audio/tts-cache/Leda_tut_15.mp3, docs/SESSION-LOG.md.
Leave alone: steps 1 to 9 and 11 to 14, src/App.tsx tutorial advance logic, the engine (CanvasBattleEngine.ts), costs, startCrystals, balance, waves, words, speech, the Skip tutorial button, save data.

1. In src/data/tutorial.ts, step tut-10: keep primaryTarget, secondaryTarget and advance ('popupThenNext'). Change the text to exactly:
   en: "Tap your Archer Tower. Later, when you have more crystals, you can make it stronger here. You can also sell it to build somewhere else."
   es: "Toca tu Torre de Arqueros. Más tarde, cuando tengas más cristales, puedes hacerla más fuerte aquí. También puedes venderla para construir en otro lugar."
2. In src/data/tutorial.ts, step tut-15: change primaryTarget to { kind: 'dom', target: 'forge' } and advance to 'next'. Change the text to exactly:
   en: "Keep reading to earn more crystals. The first wave comes after a few more words. You can also tap the wave button when you are ready."
   es: "Sigue leyendo para ganar más cristales. La primera ola llega después de unas palabras más. También puedes tocar el botón de ola cuando estés listo."
3. In src/components/SpotlightTutorial.tsx, on the last step only, the Next button reads "Got it" (Spanish caption mode: "Entendido"). Pressing it ends the tutorial the same way Next on the last step already does (completeTutorial). Do not change the button on other steps.
4. Re-record Leda_tut_10.mp3 and Leda_tut_15.mp3 in Leda's voice with the new English text, the same way as the other tts-cache clips (64 kbps mono mp3), replacing the old files. No live TTS for these steps.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-54: tutorial step 10 says upgrades come later; step 15 points at the Rune Forge and ends with Got it instead of forcing Wave 1."
6. This prompt adds audio: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Play World 1 Level 1 from the start (fresh save or Teacher Mode reset). Step 10 shows and speaks the new text. Step 15 spotlights the Rune Forge, shows the new text, and the voice matches it.
- Tapping Got it closes the tutorial. No wave starts. The wave counter shows 7 words to go (8 minus the 1 tutorial word).
- Reading 7 more words starts Wave 1 the normal way; tapping the wave button before that starts it early.
- Skip tutorial still works at any step.
- Synced to GitHub (Sync now).
```

CLAUDE TESTS AFTER: diff touches only the listed files; play the tutorial headless at 1366 x 768 and 1093 x 614 through Got it; check no wave starts and the counter reads 7; read words until Wave 1 starts; check both clips exist and are new.

---

## S-53: Retune 8 balance numbers (random plans win on target)

Status: tested (passed, Test 34)
Goes with: CHECKLIST "Retune the 8 cells", Test 32, Test 31 problem 1

Why: after S-52 the Lab shows the true random-plans numbers, and 8 cells were 10 or more points off their target. Health alone fixes all 8. Claude checked every new number on the Lab robot over 8 word rolls: random plans win lands within 3 points of target in every cell, and the best plan still wins 98 to 100%. No waves, countScale or other difficulties change.

| Cell | Now | New | Random plans win, 8 rolls (target) | Lab W / A, 8 rolls |
|---|---|---|---|---|
| W1-L2 Normal | 0.95 | 0.87 | 65% (65) | 98W / 94A |
| W1-L3 Normal | 0.75 | 0.81 | 64% (64) | 100W / 92A |
| W1-L3 Hard | 0.65 | 0.59 | 48% (49) | 93W / 81A |
| W1-L5 Normal | 0.70 | 0.74 | 65% (63) | 99W / 91A |
| W2-L1 Hard | 0.50 | 0.45 | 48% (48) | 96W / 91A |
| W2-L2 Hard | 0.35 | 0.39 | 49% (48) | 100W / 85A |
| W2-L3 Normal | 0.50 | 0.57 | 61% (62) | 99W / 89A |
| W2-L5 Hard | 0.30 | 0.33 | 49% (47) | 98W / 75A |

```
Task S-53: change eight balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other number in each balance line, waves, wavesByDifficulty, countScale, creatures, defenders, costs, startCrystals, the Balance Lab code, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change only these numbers in each level's balance line:
   - level w1-l2: balance.normal 0.95 to 0.87. Keep easy 0.60, hard 0.63, expert 0.90.
   - level w1-l3: balance.normal 0.75 to 0.81 and balance.hard 0.65 to 0.59. Keep easy 0.50, expert 0.72.
   - level w1-l5: balance.normal 0.70 to 0.74. Keep easy 0.60, hard 0.48, expert 0.56.
   - level w2-l1: balance.hard 0.50 to 0.45. Keep easy 0.50, normal 0.60, expert 0.57.
   - level w2-l2: balance.hard 0.35 to 0.39. Keep easy 0.20, normal 0.45, expert 0.53.
   - level w2-l3: balance.normal 0.50 to 0.57. Keep easy 0.45, hard 0.45, expert 0.56.
   - level w2-l5: balance.hard 0.30 to 0.33. Keep easy 0.40, normal 0.56, expert 0.39, countScale normal 0.77.
2. In BUILD.md, Mr. Scott's decisions, add this line at the end of the list:
   "- Dec 2 retune (Claude, S-53, from the Lab after S-52): W1-L2 Normal 0.87; W1-L3 Normal 0.81 and Hard 0.59; W1-L5 Normal 0.74; W2-L1 Hard 0.45; W2-L2 Hard 0.39; W2-L3 Normal 0.57; W2-L5 Hard 0.33. These replace the older numbers for those cells. Do not change them without Claude."
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-53: retuned 8 balance numbers from the Balance Lab (W1-L2 Normal, W1-L3 Normal and Hard, W1-L5 Normal, W2-L1 Hard, W2-L2 Hard, W2-L3 Normal, W2-L5 Hard)."
4. This is the only prompt in the batch: remind Mr. Scott to sync.

Done when:
- Lint and build pass. Only the eight numbers above changed in src/data/level1.ts.
- Balance Lab, seed 101, all levels, Plays like Mr. Scott, target reader. Random plans win should read about:
  W1-L2 Normal 66%, W1-L3 Normal 66%, W1-L3 Hard 49%, W1-L5 Normal 64%, W2-L1 Hard 52%, W2-L2 Hard 53%, W2-L3 Normal 60%, W2-L5 Hard 53%.
  Lab W / A about: W1-L2 Normal 100/99, W1-L3 Normal 100/76, W1-L3 Hard 100/96, W1-L5 Normal 100/97, W2-L1 Hard 100/96, W2-L2 Hard 100/84, W2-L3 Normal 100/96, W2-L5 Hard 100/77.
  Every other row the same as before (Test 31 seed 101 column).
- Synced to GitHub.
```

CLAUDE TESTS AFTER: diff of level1.ts shows only the 8 numbers; BUILD.md line and log entry; full Lab run on seeds 101 and 202 (allcells.ts). Seed 101 is an unlucky roll for W1-L3 Normal Anchor (76A; 8-roll average 92A), so do not retune that from seed 101 alone.

---

## S-52: Balance Lab: each random plan gets its own word roll

Status: tested (passed Dec 2, 2c2f9bc: code identical to Claude's tested copy; seed 101 matches all 48 cells)
Goes with: CHECKLIST "Lab fix" (Mr. Scott approved Dec 2), Test 30

Why: the Lab plays all 200 random plans on one shared word roll. A lucky roll (an early Mega Forge) lets most plans win, an unlucky one sinks most of them, so "random plans win" swung from 27% to 79% on W1-L4 Hard depending on the seed, and the Lab's balance suggestions swung with it. Fix: each random plan also plays once on its own word roll, and only that result counts toward "random plans win". Ranking, refining, the best plan, the good plan and Anchor stay on the shared roll, so those numbers do not move at all. Claude tested the exact code: best plan and Anchor match in all 48 cells; random plans win now stays within a few points across Lab seeds (W1-L4 Hard 38 to 49, was 27 to 79). The Lab takes about a third longer.

```
Task S-52: in the Balance Lab, count each random plan's win on its own word roll. Do only this task.

Files to change: src/balance/bot.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/balance/sim.ts, src/balance/labRunner.ts, the Lab screen, every level, wave list, balance number, creature, defender and cost, words, speech, audio, the tutorial, save data.

1. In src/balance/bot.ts, inside runBalanceBot, in "Phase 1: Evaluate counter-aware random plans", find these lines:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    if (entry.evalPlan.result.win) randomWins += 1;
    candidates.push(entry);

   Replace them with exactly:

    const entry = evaluateGenes(genes, 'random', saveHeroPowers);
    allEvaluated.push(entry.evalPlan);
    // S-52: count this plan's win on its own word roll, so "random plans win"
    // averages over 200 different rolls instead of one shared roll.
    // Ranking and refining still use the shared roll above.
    const ownRollSeed = ((seed * 2654435761 + (i + 1) * 2246822519 + 374761393) >>> 0) || i + 7;
    const ownRollResult = runSimWithSeed(entry.evalPlan.plan, ownRollSeed, saveHeroPowers);
    completedEvals += 1;
    if (ownRollResult.win) randomWins += 1;
    candidates.push(entry);

   Do not change evaluateGenes, the shared roll (primarySimSeed), the order plans are made, or anything in Phase 2 or Phase 3.
2. In the same function, in totalPlannedEvals, change "randomPlans +" to "randomPlans * 2 +" so the progress bar stays right.
3. In src/balance/labTypes.ts, the results header has this text twice: "word-roll seeds per cell)". Change both to "word-roll seeds per cell; each random plan on its own word roll)".
4. In BUILD.md, Mr. Scott's decisions, add: "The Balance Lab plays each random plan once on its own word roll and counts only that result for random plans win, so one lucky or unlucky roll cannot swing it. Ranking, the best plan, the good plan and Anchor stay on the shared roll. (Claude, Dec 2, S-52)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-52: Balance Lab counts each random plan on its own word roll."
6. This is the only prompt in this batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass. The game plays the same (this touches only the Lab).
- Balance Lab, seed 101, Plays like Mr. Scott: every W (wins) and A (Anchor) number is the same as before. Only "random plans win" changes. These rows should read about:
  - W1-L4 Hard: random 38% (was 68%), 80%W / 75%A
  - W1-L3 Hard: random 32% (was 49%), 100%W / 83%A
  - W2-L3 Hard: random 38% (was 28%), 100%W / 64%A
  - W2-L4 Normal: random 53% (was 73%), 100%W / 73%A
- The results header says "each random plan on its own word roll".
```

CLAUDE TESTS AFTER: diff touches only the Phase 1 lines and totalPlannedEvals in bot.ts, the two header strings, BUILD.md and the log; tools/studio-tests/allcells.ts on the synced code matches the seed 101 grid in BALANCE-RESULTS.md (Test 30); then rerun 4 Lab seeds on two levels to confirm the spread stays small.

---

## S-51: World 2 Expert: a fair Wave 1 (Levels 2 to 5)

Status: tested (passed Dec 2, d4e3c23: synced code seed 101 matches every prediction)
Goes with: CHECKLIST "Wave redesign", Expert W2-L2, W2-L3, W2-L4, W2-L5

Why: on Expert in World 2, most Anchor loss came in Wave 1, when Cinder Imps (fastest ground creature) arrived before any plan could have towers ready. Every plan paid it, so health could not separate good plans from careless ones. On W2-L5 a heavy Wave 1 also wiped out the best plan on 1 reading roll in 5. Fix: each level's Expert list is its main waves with only Wave 1 changed, then health goes up. Claude's 8-roll checks: W2-L2 0.53 random 27% / Lab 98W/74A; W2-L3 0.56 29% / 99W/79A; W2-L4 0.39 25% / 100W/83A; W2-L5 0.39 28% / 99W/85A (targets about 26% random, Anchor 78 to 83%).

```
Task S-51: give four World 2 levels an Expert wave list that changes only Wave 1, and raise their Expert health. Do only this task. S-46 (wavesByDifficulty) is already built.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's main waves list, Easy, Normal and Hard numbers, every other level, countScale, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, change these Expert balance numbers (keep easy, normal and hard as they are):
   - W2_LEVEL2 (w2-l2): balance.expert 0.50 to 0.53
   - W2_LEVEL3 (w2-l3): balance.expert 0.55 to 0.56
   - W2_LEVEL4 (w2-l4): balance.expert 0.40 to 0.39
   - W2_LEVEL5 (w2-l5): balance.expert 0.35 to 0.39
2. In src/data/level1.ts, right above "export const LEVELS", add these lines exactly. Each Expert list is that level's main waves with a new Wave 1:

// Expert Wave 1 for World 2 (Claude, S-51): main waves with only Wave 1 changed, so early Cinder Imps no longer leak before any plan can build.
W2_LEVEL2.wavesByDifficulty = { ...W2_LEVEL2.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shieldbearer', count: 5, gap: 3.1 },
    { type: 'bat', count: 6, gap: 0.95, delay: 5 },
  ] },
  ...W2_LEVEL2.waves.slice(1),
] };
W2_LEVEL3.wavesByDifficulty = { ...W2_LEVEL3.wavesByDifficulty, expert: [
  { hp: 1.0, groups: [
    { type: 'shrieker', count: 6, gap: 2.3 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL3.waves.slice(1),
] };
W2_LEVEL4.wavesByDifficulty = { ...W2_LEVEL4.wavesByDifficulty, expert: [
  { hp: 1.05, groups: [
    { type: 'shieldbearer', count: 5, gap: 2.6 },
    { type: 'weaver', count: 2, gap: 4.2, delay: 3.0 },
    { type: 'cinderimp', count: 5, gap: 0.78, delay: 10 },
  ] },
  ...W2_LEVEL4.waves.slice(1),
] };
W2_LEVEL5.wavesByDifficulty = { ...W2_LEVEL5.wavesByDifficulty, expert: [
  { hp: 1.08, groups: [
    { type: 'shieldbearer', count: 4, gap: 2.5 },
    { type: 'weaver', count: 1, gap: 3.8, delay: 3.0 },
    { type: 'shrieker', count: 5, gap: 1.95, delay: 5.5 },
    { type: 'cinderimp', count: 4, gap: 0.65, delay: 10 },
  ] },
  ...W2_LEVEL5.waves.slice(1),
] };

3. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line add " W2-L2 Expert 0.53, W2-L3 Expert 0.56, W2-L4 Expert 0.39, W2-L5 Expert 0.39, each with an Expert list that changes only Wave 1 (S-51);". Then add: "World 2 Expert lists (W2-L2 to W2-L5) are the main waves with a lighter Wave 1, so Cinder Imps do not leak before any plan can build. If a main wave changes, Expert follows it except Wave 1. Do not change without Claude. (Claude, Dec 2, S-51)"
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-51: World 2 Expert Wave 1 lists and Expert balance for W2-L2 to W2-L5."
5. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101: Easy, Normal and Hard rows of W2-L2 to W2-L5 are the same as before. Expert, Starts at 100%, shows about:
  - W2-L2: random 32%, 100%W / 85%A
  - W2-L3: random 27%, 100%W / 81%A
  - W2-L4: random 31%, 100%W / 89%A
  - W2-L5: random 31%, 100%W / 81%A
```

CLAUDE TESTS AFTER: diff touches only the four balance.expert numbers, the four assignments above LEVELS, BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-50: Expert health for W1-L5 and W2-L1

Status: tested (passed Dec 2, d4e3c23: Mr. Scott's Lab W1-L5 Expert 90%W / 72%A, random 37%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L5 and W2-L1

Why: both are a little easy on Expert, and an Expert reader reads every word right, so health alone fixes them. Claude's 8-roll checks: W1-L5 0.56 random 25% (target 26), Lab 98W/81A (target 80); W2-L1 0.57 random 25%, Lab 100W/92A.

```
Task S-50: change two Expert balance numbers. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts:
   - level w1-l5: balance.expert 0.55 to 0.56. Keep easy 0.60, normal 0.70, hard 0.48.
   - level w2-l1: balance.expert 0.55 to 0.57. Keep easy 0.50, normal 0.60, hard 0.50.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L3 Expert 0.72 (S-49);" add " W1-L5 Expert 0.56 and W2-L1 Expert 0.57 (S-50);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-50: W1-L5 Expert 0.56, W2-L1 Expert 0.57."
4. S-51 comes next in this batch: no sync yet.

Done when:
- Lint and build pass.
- (Checked after S-51, in one Lab run) Balance Lab, seed 101, Expert, Starts at 100%: W1-L5 random about 37%, 90%W / 72%A; W2-L1 random about 28%, 100%W / 81%A. Other rows the same as before.
```

CLAUDE TESTS AFTER: two numbers changed plus BUILD.md and the log; seed 101 matches.

---

## S-49: World 1 Level 3 Expert a little harder

Status: tested (passed Dec 2: Lab seed 101 Expert 100%W / 85%A, random 30%, as predicted)
Goes with: CHECKLIST "Wave redesign", Expert W1-L3

Why: Expert was a little easy (8 rolls at 0.70: random plans win 32% against 27%, Anchor 90% against 83%). An Expert reader reads every word right, so there is no reading-luck swing, and health alone fixes it. No new waves. 8 rolls at 0.72: random plans win 25% (rolls 21 to 31), best plan 100% wins, Lab Anchor 86%.

```
Task S-49: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, waves, wavesByDifficulty, countScale, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l3, change balance.expert from 0.70 to 0.72. Keep easy 0.50, normal 0.75, hard 0.65.
2. In BUILD.md, Mr. Scott's decisions, in the Dec 2 balance line, after "W1-L2 Hard 0.63 with its own Hard waves (S-48);" add " W1-L3 Expert 0.72 (S-49);".
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-49: W1-L3 Expert balance 0.72."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 3: Easy, Normal and Hard rows are the same as before; Expert, Starts at 100%: random plans win about 30%, best plan 100% wins / 85% Anchor.
```

CLAUDE TESTS AFTER: diff is one number plus BUILD.md and the log; diag2 seed 101 and 8 rolls match.

---

## S-48: World 1 Level 2 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 Hard 100%W / 100%A, random 51%, as predicted; other rows unchanged; BUILD.md sync rule fixed, 72b5c31)
Goes with: CHECKLIST "Wave redesign", W1-L2 Hard (Bramble Stalker)

Why: same cause as W1-L4. Random plans lost in Waves 2 and 3 on unlucky reading rolls, so "random plans win" swung from 28% to 94% between rolls (seed 101 is an unlucky one, 28%). The new list is lighter in Waves 1 to 3, heavier in Waves 4 to 6, and closes Waves 5 and 6 with a Bramble Stalker rush. Random plans now lose in Wave 5, where the plan decides. 8 rolls at 0.63: random plans win 51% (target 50), best plan 100% wins, Lab Anchor 97%.

Also fixes a step S-46 missed: the sync rule in BUILD.md.

```
Task S-48: give World 1 Level 2 (Bramble Crossing) its own Hard wave list, and update the sync rule in BUILD.md. Do only this task.

Files to change: src/data/level1.ts (level w1-l2 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l2 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l2:
   a. Change balance.hard from 0.60 to 0.63. Keep easy 0.60, normal 0.95, expert 0.90.
   b. Add this field after the waves list, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'wisp', count: 10, gap: 1.25 },
        { type: 'thornback', count: 4, gap: 3.1, delay: 6 },
      ] },
      { hp: 1.12, groups: [
        { type: 'bramble', count: 3, gap: 3.1 },
        { type: 'wisp', count: 12, gap: 0.85, delay: 5 },
        { type: 'thornback', count: 4, gap: 2.9, delay: 11 },
      ] },
      { hp: 1.32, groups: [
        { type: 'wisp', count: 16, gap: 0.72 },
        { type: 'bramble', count: 5, gap: 2.5, delay: 4.5 },
        { type: 'thornback', count: 6, gap: 2.5, delay: 10.5 },
      ] },
      { hp: 1.7, groups: [
        { type: 'bramble', count: 10, gap: 2.15 },
        { type: 'thornback', count: 10, gap: 2.2, delay: 4 },
        { type: 'wisp', count: 18, gap: 0.7, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'bramble', count: 12, gap: 1.85 },
        { type: 'wisp', count: 22, gap: 0.62, delay: 4 },
        { type: 'thornback', count: 11, gap: 1.95, delay: 9.5 },
        { type: 'bramble', count: 5, gap: 1.0, delay: 20 },
      ] },
      { hp: 2.3, groups: [
        { type: 'bramble', count: 14, gap: 1.7 },
        { type: 'thornback', count: 13, gap: 1.8, delay: 4 },
        { type: 'wisp', count: 24, gap: 0.55, delay: 9 },
        { type: 'bramble', count: 6, gap: 1.0, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions:
   a. In the Dec 2 balance line, after "W1-L4 Hard 0.66 with its own Hard waves (S-47);" add " W1-L2 Hard 0.63 with its own Hard waves (S-48);".
   b. Add: "W1-L2 Hard has its own wave list: lighter Waves 1 to 3, heavier Waves 4 to 6, and a Bramble Stalker rush closing Waves 5 and 6. Do not change it without Claude. (Claude, Dec 2, S-48)"
   c. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   d. In section 1, change step 5 to: "After every build: if the prompt says Sync now, or it is the last prompt of the batch, remind Mr. Scott to sync."
   e. In section 6, change the Push Reminder Rule to the same wording as step 5.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-48: W1-L2 Hard wave list, balance 0.63; sync rule updated."
4. This is the last prompt of the batch: remind Mr. Scott to sync now.

Done when:
- Lint and build pass.
- BUILD.md has the new sync rule in all three places.
- Balance Lab, seed 101, World 1 Level 2:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 100%A any 97%, Normal 100%W / 100%A any 62%, Expert 100%W / 100%A any 27%).
  - Hard, Starts at 80%: random plans win about 51%, best plan 100% wins / 100% Anchor.
```

CLAUDE TESTS AFTER: diff touches only w1-l2 (balance.hard, wavesByDifficulty.hard matches), BUILD.md (three sync spots plus two balance lines) and the log; diag2 on the synced repo reproduces seed 101 and the 8-roll average.

---

## S-47: World 1 Level 4 Hard gets its own waves

Status: tested (passed Dec 2: Lab seed 101 68% / 80%W / 75%A as predicted; synced code 8 rolls 49% / 91%W / 78%A)
Goes with: CHECKLIST "Wave redesign", first cell (W1-L4 Hard, Rift Splitter)

Why: on Hard, reading luck before Wave 1 decided the level. About 1 roll in 6 gets a Mega Forge (8 clean reads in a row, +115) before Wave 1; without one, most plans fell in Wave 2 no matter how they were built. The new list opens light, ramps smoothly, and ends the Final Wave with a tight Rift Splitter rush that a planned defense handles and a careless one does not. Claude tested it on the Lab robot over 8 rolls (BALANCE-RESULTS.md, Dec 2 wave redesign).

```
Task S-47: give World 1 Level 4 (Sunless Ruins) its own Hard wave list. Do only this task. S-46 must already be built.

Files to change: src/data/level1.ts (level w1-l4 only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the main waves list of w1-l4 and its Easy, Normal and Expert numbers, every other level, creatures, defenders, costs, the Balance Lab code, Intel cards, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w1-l4:
   a. Change balance.hard from 0.60 to 0.66. Keep easy 0.55, normal 0.75, expert 0.65.
   b. Delete the line countScale: { hard: 0.77 }. (Hard counts are now written into the list below.)
   c. Add this field, exactly:

  wavesByDifficulty: {
    hard: [
      { hp: 1.0, groups: [
        { type: 'splitter', count: 2, gap: 3.4 },
        { type: 'bat', count: 5, gap: 1.1, delay: 5.5 },
      ] },
      { hp: 1.05, groups: [
        { type: 'splitter', count: 3, gap: 2.9 },
        { type: 'bramble', count: 2, gap: 2.7, delay: 5 },
        { type: 'bat', count: 5, gap: 0.95, delay: 9.5 },
      ] },
      { hp: 1.3, groups: [
        { type: 'splitter', count: 5, gap: 2.5 },
        { type: 'bat', count: 10, gap: 0.8, delay: 4.5 },
        { type: 'bramble', count: 5, gap: 2.3, delay: 10 },
      ] },
      { hp: 1.5, groups: [
        { type: 'splitter', count: 6, gap: 2.2 },
        { type: 'bramble', count: 6, gap: 2.05, delay: 4.5 },
        { type: 'bat', count: 11, gap: 0.72, delay: 10 },
      ] },
      { hp: 2.0, groups: [
        { type: 'splitter', count: 10, gap: 1.6 },
        { type: 'bat', count: 16, gap: 0.65, delay: 4 },
        { type: 'bramble', count: 9, gap: 1.85, delay: 9.5 },
      ] },
      { hp: 2.3, groups: [
        { type: 'splitter', count: 10, gap: 1.8 },
        { type: 'bramble', count: 11, gap: 1.75, delay: 3.5 },
        { type: 'bat', count: 19, gap: 0.6, delay: 9 },
        { type: 'splitter', count: 6, gap: 1.2, delay: 20 },
      ] },
    ],
  },

2. In BUILD.md, Mr. Scott's decisions: in the Dec 2 balance line, change "W1-L4 Hard 0.60 with countScale 0.77" to "W1-L4 Hard 0.66 with its own Hard waves (S-47)". Then add: "W1-L4 Hard has its own wave list: a light opening so a student without an early Mega Forge can hold, and a Rift Splitter rush at the end of the Final Wave that a planned defense handles. Do not change it without Claude. (Claude, Dec 2, S-47)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-47: W1-L4 Hard wave list, balance 0.66, countScale removed."
4. This is the last prompt of the batch: remind Mr. Scott to sync to GitHub now (one sync covers S-46 and S-47).

Done when:
- Lint and build pass.
- Balance Lab, seed 101, World 1 Level 4:
  - Easy, Normal and Expert rows are the same as before (Easy 100%W / 91%A any 98%, Normal 100%W / 87%A any 61%, Expert 100%W / 89%A any 32%).
  - Hard, Starts at 80%: random plans win about 68%, best plan about 80% wins / 75% Anchor. Seed 101 is a lucky reading roll for this level, so these look easier than the true average; Claude judges the level from 8 rolls (random plans win 50%, Anchor about 78 to 82%).
```

CLAUDE TESTS AFTER: diff touches only w1-l4 (balance.hard, countScale gone, wavesByDifficulty.hard matches the list), BUILD.md and the log. wavevar/diag2 on the synced Studio repo reproduces seed 101 (68 / 80 / 75) and the 8-roll average.

---

## S-46: A level can have its own wave list for one difficulty

Status: tested (passed Dec 2, e9a3378; the BUILD.md sync rule step was missed, carried into S-48)
Goes with: CHECKLIST "Wave redesign" (needed by every cell in it)

Why: waves are shared by all four difficulties. Changing W1-L4's waves for Hard would also make its Expert far too easy (Lab robot: random plans win 49% against a 27% target). Same idea as countScale (S-40): a level can carry one extra setting for one difficulty.

```
Task S-46: let a level have its own wave list for one difficulty. Do only this task. No level gets a new list yet, so the game must play exactly as before.

Files to change: src/data/level1.ts (the LevelConfig type and one new helper only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, src/balance/bot.ts, src/components/RuneForgePanel.tsx, src/App.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers and waves, src/data/intel.ts, creatures, defenders, costs, countScale, words, speech, audio, the tutorial, save data.

1. In the LevelConfig type in src/data/level1.ts, add an optional field next to countScale:
   // Optional wave list for one difficulty. Uses only creature types already in waves. Missing = use waves.
   wavesByDifficulty?: Partial<Record<DifficultyId, WaveDef[]>>;
2. In src/data/level1.ts, add and export:
   export function getLevelWaves(level: LevelConfig, difficulty: DifficultyId): WaveDef[] {
     return level.wavesByDifficulty?.[difficulty] ?? level.waves;
   }
3. Everywhere a battle, the Lab sim or the Lab bot reads level.waves, use getLevelWaves(level, difficulty) instead:
   - CanvasBattleEngine.ts: the wave start code (regular waves, Final Wave and Bonus Surge) and totalWaves in the battle snapshot.
   - sim.ts: startNextWave (regular and Bonus Surge) and chooseDefaultSmartSpec.
   - bot.ts: analyzeWaveThreats (add a difficulty parameter and pass it from every caller), computeWaveShardsEstimate, each planHorizon line, the random buyWave line, and maxPlanWave in runBalanceBot.
   - RuneForgePanel.tsx: estimateAverageWaveSeconds.
   - App.tsx: totalWaves in the starting battle snapshot.
4. Keep src/data/intel.ts reading level.waves. A difficulty's list may use only creature types that are already in level.waves, so the Intel cards stay correct.
5. countScale still applies on top of a difficulty's list (leave that code as it is).
6. In BUILD.md, Mr. Scott's decisions:
   a. Replace the line "Sync to GitHub after every build. (Nov 27)" with: "Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says 'Sync now' (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces 'sync after every build')"
   b. In section 1, change step 5 to: "After every build: if the prompt says Sync now, remind Mr. Scott to sync. Otherwise remind him to sync after the last prompt of the batch."
   c. In section 6, change the Push Reminder Rule the same way.
   d. Add: "A level may give one difficulty its own wave list (wavesByDifficulty). It uses only creatures already in the level's main waves, so Intel cards stay right. Claude designs these lists from the Balance Lab. (Claude, Dec 2, S-46)"
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-46: wavesByDifficulty and getLevelWaves; no level uses it yet."

Done when:
- Lint and build pass.
- No level has wavesByDifficulty yet, and battles look and play as before (wave count on the top bar is the same).
- BUILD.md has the new sync rule.
- No sync needed yet. Go straight on to S-47.
```

CLAUDE TESTS AFTER: BUILD.md sync rule changed in all three places; every battle, sim and bot read of level.waves goes through getLevelWaves (grep); intel.ts unchanged; Lab numbers unchanged on a W1-L4 run.

---

## S-43: World 2 Level 4 Normal a little harder

Status: tested (passed, Dec 2)
Goes with: Test 29 problem 1

```
Task S-43: change one balance number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level and difficulty, countScale, waves, creatures, defenders, costs, the Balance Lab, words, speech, audio, the tutorial, save data.

1. In src/data/level1.ts, in level w2-l4, change balance.normal from 0.49 to 0.51. Keep easy 0.35, hard 0.30, expert 0.40 and countScale normal 0.77.
2. In BUILD.md, in Mr. Scott's decisions section, where the Dec 2 balance numbers list W2-L4 Normal 0.49, change it to 0.51. If that line is not there, add: "W2-L4 Normal balance is 0.51 with countScale 0.77. (Claude, Dec 2)"
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-43: W2-L4 Normal balance 0.51."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, W2-L4 Normal shows about: random plans win 73%, best plan 100% wins / 73% Anchor.
```

CLAUDE TESTS AFTER: diff touches only those files; one balance number changed; that Lab cell matches.

---

## S-35: Teacher setting "Read intel cards aloud"

Status: built (feddb6c). Setting works, but Read all used the robot voice; fixed by S-37
Goes with: ARSENAL.md section 2 item 4 (approved Nov 22); hard rule "Every word can be heard" (intel cards are the approved exception, and this setting keeps the read-aloud accommodation)

Why: students whose IEP lists read-aloud, or whose EB plan calls for it, must still get full audio on intel cards in every world.

```
Task S-35: add the teacher setting "Read intel cards aloud". Do only this task.

Files to change: the settings type and default settings (where spokenRunes or other teacher-only settings live), src/components/SettingsModal.tsx (teacher mode section only), src/components/RiftIntelModal.tsx (audio rule only), docs/SESSION-LOG.md, BUILD.md decisions.
Leave alone: card text, the Intel button, pause behavior, speech checking, words, balance, save data format other than adding this one setting.

1. Add a boolean setting readIntelAloud, default false, saved with the other settings. Old saves without it load as false.
2. In Settings, teacher mode only (behind the teacher lock), add a toggle:
   Label: "Read intel cards aloud"
   Help line: "For students with read-aloud on their IEP or EB plan. Intel cards keep Read all and tap-a-word in every world."
   Spanish help line (when Spanish captions are on): "Para estudiantes con lectura en voz alta en su IEP o plan EB. Las tarjetas de Intel mantienen Leer todo y tocar una palabra en todos los mundos."
3. In RiftIntelModal: when readIntelAloud is true, every world gets Read all plus tap-a-word. When false, keep the S-34 rule (Worlds 1 and 2 both, Worlds 3 and 4 tap only, World 5 and up none).
4. Students cannot see or change this toggle outside teacher mode.
5. Add to "Mr. Scott's decisions" in BUILD.md: "Teacher setting Read intel cards aloud, off by default, gives full card audio in every world (accommodation)."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- The toggle shows only in teacher mode and is off on a fresh save and an old save.
- With it on, a W3 card shows Read all. With it off, a W3 card shows no Read all but words still tap to speak.
- Everything from S-34 still works. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Toggle hidden for students, present in teacher mode, default off, saved across reload; W3 card Read all appears only when on.

---

## S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

Status: built (e063468; Claude checked Nov 30: only listed files, lint and build pass, replay of 78 tries matches expected in plain, grace and Spanish L1 modes; mic-test.html rebuilt; Mr. Scott's mic check pending)
Goes with: Test 22 (Mr. Scott's mic test, Nov 30), problems 1 and 3

Why: In Mr. Scott's mic test he misread Level 3 words on purpose and nearly all passed. Every one had the right vowel and a wrong consonant (let read as "led", dig as "big", pin as "pim"). Azure heard the wrong sound clearly (for "let" it rated d at 100 and t at 22), but the game checks consonants only with a floor of 8 and an average of 35, so the word passed. Claude replayed all 78 of his tries through the game's own scoring code with this change: it catches 10 of his planted errors, still accepts every good reading in the file, and also fixes three good readings that were turned away. Reading call (Claude): a decoding game must catch a wrong consonant as surely as a wrong vowel, but only when Azure is confident, so accents and soft final sounds still pass.

```
S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these four changes inside scoreAzureWord and the Azure result handling. Copy the code as written.

1. Vowel guess ignores a consonant in first place. In scoreAzureWord, replace these two lines:
     const bestList = Array.isArray(v.best) ? v.best : [];
     const top = bestList[0]?.p || null;
   with:
     const rawBest = Array.isArray(v.best) ? v.best : [];
     const vowelOnlyBest = rawBest.filter((b) => VOWELS.includes(b.p));
     const bestList = rawBest[0] && !VOWELS.includes(rawBest[0].p) && vowelOnlyBest.length ? vowelOnlyBest : rawBest;
     const top = bestList[0]?.p || null;
   (Why: a "y" glide at the start made Azure's first guess for the vowel "j", so a correct "mib" failed.)

2. Consonant swap check. Just after the line "const NASAL = ['m', 'n', 'ŋ'];" add:
     const CONS_PLAIN: Record<string, string> = {
       b: 'b', d: 'd', f: 'f', g: 'g', h: 'h', j: 'y', k: 'k', l: 'l', m: 'm', n: 'n', p: 'p', s: 's', t: 't',
       v: 'v', w: 'w', z: 'z', ɹ: 'r', ŋ: 'ng', ʃ: 'sh', tʃ: 'ch', dʒ: 'j', θ: 'th', ð: 'th', ʒ: 'zh',
     };
   Then in scoreAzureWord replace the line:
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss;
   with:
     const CONS_SAME: Record<string, string[]> = spanishL1
       ? { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'], v: ['v', 'b'], b: ['b', 'v'], ð: ['ð', 'd'], d: ['d', 'ð'] }
       : { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'] };
     let consSwap: { want: string; heard: string; score: number } | null = null;
     for (let ci = 0; ci < consPh.length; ci++) {
       const cp = consPh[ci];
       if (cp.p === 'ʃ' || cp.p === 'tʃ') continue;
       const nb = Array.isArray(cp.best) ? cp.best : [];
       const t1 = nb[0];
       if (!t1 || VOWELS.includes(t1.p)) continue;
       const same = CONS_SAME[cp.p] || [cp.p];
       if (same.includes(t1.p)) continue;
       const selfInList = nb.find((b) => same.includes(b.p));
       if ((t1.score || 0) >= 85 && (cp.score || 0) < 60 && !(selfInList && (selfInList.score || 0) >= 60)) {
         consSwap = { want: cp.p, heard: t1.p, score: Math.round(cp.score || 0) };
         break;
       }
     }
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss && !consSwap;
   In the diagnostic chain, add this branch right after the "} else if (digraphSwapMiss) {" branch and before "} else if (!vowelPass) {":
     } else if (consSwap && vowelPass) {
       diagnostic = {
         kind: 'consonant',
         expected: CONS_PLAIN[consSwap.want] || consSwap.want,
         heard: CONS_PLAIN[consSwap.heard] || consSwap.heard,
         score: consSwap.score,
         usedGrace: graceActive,
         usedProfile: Boolean(activeProfile || usedSpanishL1),
         observed: primaryObserved,
       };
   In the note line, put this right after ${digraphDetail}:
     ${consSwap ? `, swap ${CONS_PLAIN[consSwap.want] || consSwap.want}>${CONS_PLAIN[consSwap.heard] || consSwap.heard}` : ''}
   The numbers 85 and 60 are fixed. Voice fits, Mic Grace and voice profiles do not change them.

3. Glitch flag. In scoreAzureWord, just before "const nasalSchwa =", add:
     const tops = ph.map((p) => (Array.isArray(p.best) && p.best[0] ? p.best[0].p : ''));
     const sameTopEverywhere = ph.length >= 2 && tops[0] !== '' && tops.every((x) => x === tops[0]) && !ph.some((p) => p.p === tops[0]);
     const simpleWord = /^[a-z]+$/.test(targetCleanLower) && !/(sh|ch|th|wh|ck|ng|qu|ll|ss|ff|zz|ee|oo|ea|ai|oa|e$)/.test(targetCleanLower);
     const expectedSounds = simpleWord ? targetCleanLower.length + (targetCleanLower.match(/x/g) || []).length : 0;
     const glitchRedo = (sameTopEverywhere && Math.round(w.accuracy || 0) < 50) || (simpleWord && ph.length < expectedSounds);
   Add glitchRedo?: boolean to the return type next to alignmentDrop, and return glitchRedo next to alignmentDrop.

4. Glitch gets a free redo. In the Azure result handling (where scoreAzureWord's result is used, near the "aligner glitch" branch), add a new branch right after the spanishSBlendMatch branch and before the "scored.outcome === 'nothing'" branch:
     } else if (scored.glitchRedo) {
       finish({
         outcome: 'again',
         engine: 'azure',
         heard: heardText,
         note: `azure glitch (${scored.note})`,
       });
   This must never turn into a pass, and never into a miss. Leave the existing alignmentDrop branches as they are.

Leave everything else alone: vowel rules, digraph rules, the soft final sound rule, SPEECH_SCORE_CONFIG numbers, Chrome fallback, warm mic and pre-roll, Mic Grace, voice profiles, word voice fits, Spanish L1 fit, noSpeak runes, tap mode, crystals and save data.

5. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a word when Azure clearly hears a different consonant (its first guess 85 or higher, the right sound under 60 and not a close second at 60 or higher). s and z, and ch and j, count as the same; in Spanish L1 mode b and v, and d and th, also count as the same. When Azure returns noise (every sound guessed the same) or loses part of a simple word, the student gets a free redo. (Claude, Nov 30, from Mr. Scott's mic test)"
6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-29: consonant swap check and Azure glitch redo in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on):
1. Level 3: read "let" as "led", "dig" as "big", "pin" as "pim". Each one misses.
2. Level 3: read every word correctly once. Nothing misses that passed before.
3. Level 1 and 2: read the words correctly. Same results as your test today.
4. Test mode readout on a consonant miss shows "swap" with the two sounds, for example "swap t>d".

CLAUDE TESTS AFTER:
- The diff touches only speech.ts, BUILD.md and the session log.
- Replay all 78 tries in tools/studio-tests/mic-fixtures/2026-11-30.json through the new scoreAzureWord with tools/studio-tests/mic_replay.mts. Expected: 10 planted errors now miss, mib (9:12 pm) passes, map (7:55 pm) and mub (9:21 pm) give a free redo, every other good reading still passes, in plain, grace and Spanish L1 modes.
- Rebuild mic-test.html (tools/mic-test/build.mjs) so the test page uses the new code.

---

## S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

Status: built (c4fc193, Nov 30; diff checked by Claude: only the three noSpeak entries and the rune miss guard; his mic checks pending)
Goes with: B5 (Azure cannot judge "baf"); Mr. Scott's report Nov 29 that baf and yit are read right, miss, and open Voice Check

Why: Azure scores a reading against how it thinks a word sounds. For a made-up word it guesses, and for baf and yit it guesses wrong, so a correct reading fails (B5). Three of those false misses open Voice Check, and a voice fit saved there would loosen that vowel for real words too. Reading call (Claude): voice fits get built only from real-word misses, where the checker knows the right sounds. Runes Azure cannot judge become tap only, like the old build did for baf. Mr. Scott decided Voice Check and voice fits stay on (Nov 29).

```
S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/data/level1.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/data/level1.ts add noSpeak: true to every entry whose w is 'baf' or 'yit' (today: baf near line 507, yit near line 1617, baf near line 1902). Keep every other field on those entries. These runes stay tap only even when the Spoken Runes setting is on.
2. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], count it only when the current word's kind is not 'rune'. A rune miss still shows the normal miss feedback and retry, and still counts as a miss in the stats. It just never moves toward opening Voice Check or the voice check offer.
3. Leave everything else alone: src/lib/speech.ts, QuickVoiceCheckModal.tsx, saved voice fits, Spanish L1 Voice Fit, the Spoken Runes setting, tap mode, crystals and save data all work exactly as now.
4. Add to the Mr. Scott's decisions list in BUILD.md: "Voice Check and voice fits stay on. A student could train a voice fit to accept a wrong reading; Mr. Scott judges the benefit worth that risk. (Nov 29)" and "Made-up runes Azure cannot judge (baf, yit) are tap only. Rune misses never open Voice Check; voice fits come only from real-word misses. (Nov 29)" and "Spoken Runes is on by default. Speech checking was balanced well enough to turn it back on. (Nov 29)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-25: baf and yit tap only; rune misses never open Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Spoken Runes on: baf and yit show no Say it button. Other runes still do.
2. Say three runes wrong on purpose in one level: Voice Check does not open.
3. Say three real short a words wrong on purpose in one level: Voice Check still opens.
4. Write down any other rune you read right that still misses, so Claude can add it to the tap-only list.

CLAUDE TESTS AFTER:
- The diff touches only the three data entries and the miss counter.
- Headless check that baf and yit come up tap only with Spoken Runes on.

---

## S-23: Lab robot buys during waves, tries Rail openings, spends its crystals

Status: built (synced 324e92d, Nov 29; Lab only, behind Builder Mode; waiting on Mr. Scott's Copy results)
Goes with: CHECKLIST Step 8 (World 3 Lab robot); Test 19 (corrected)

Why: the Lab fights like the real game (checked side by side), but the robot does not play like Mr. Scott. It buys only between waves, puts new towers ahead of upgrades, never tries his openings or layout, fires powers as soon as they charge, and stops spending (Tests 19 and 20). Played his way, the Lab wins World 3 Expert, rarely, like his 10 to 12 tries (Test 19). This changes only the Builder Mode Balance Lab. Students and teachers never see it.

PASTE INTO AI STUDIO:

```
Task S-23: make the Balance Lab robot play like Mr. Scott. Do only this task.

Files to change: src/balance/sim.ts, src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data).

Mr. Scott's method: press Fluent, build, start the wave, add towers during the wave with crystals from kills, then Fluent and build again. He does not read during waves.

1. Buying during waves. In sim.ts run(), while a wave runs, check every 0.5 seconds of wave time and buy the robot's next planned builds and upgrades that it can pay for, in plan order. Planned items for the next wave may be bought during the current wave.
2. Spend leftover crystals. Before every wave, after the planned buys, spend what is left on the cheapest upgrade of a defender the robot owns (level 2, then level 3, then the specialization the plan picked, else the Lab's smart choice). Repeat until nothing is affordable.
3. Mr. Scott's openings. In bot.ts generateRandomGenes, make 40 percent of random plans start with one of these two openings (half each), then follow the normal counter-aware rules: (a) one Rail Turret upgraded all the way to Piercing Rail (spec a), target Strong, plus one Archer Tower upgraded as soon as crystals allow; (b) as many Rail Turrets as the start crystals plus one Fluent round can buy (at most 4), plus one Gravity Snare on the trail past the first quarter if crystals are left. Try many spots for the first towers: placement changes wave 1 losses from 1 to 14 Anchor.
3b. Plan order. Today buildActionQueue in sim.ts sorts every new tower ahead of every upgrade in the same wave, so the robot cannot upgrade an Archer while saving for its next Rail. Keep each plan's own order instead (an upgrade may come before a later new tower).
3c. Mr. Scott's layout. Add one more opening template from his W3-L2 Expert win (BUILD.md decisions list, Test 20 in jimmaoscott-lang/rift-runners docs/STUDIO-TESTS.md): Rail Turrets on tower spots beside the first 45 percent of the trail, nearest the Rift, preferring spots whose range covers two passes of the trail; Archer Towers (Volley) beside the last 25 percent near the Anchor; Gravity Snares on the trail between the Rails. On W3-L1 and W3-L2 also try his exact spots (u, v): Rails 0.371 0.429, 0.535 0.372, 0.313 0.290, 0.173 0.403, 0.624 0.385; Archers 0.624 0.618, 0.733 0.668; Snares 0.453 0.309, 0.641 0.221; Tesla 0.696 0.661.
3d. Save hero powers. Add a robot choice that holds Rally, Meteor and Freeze until the Final Wave (and Bonus waves). Try both and report the better.
4. Better budget guess. In estimateCumulativeBudgetAtWave, replace the flat 75 kill crystals per wave with 0.9 times the shards of every creature in the wave before it. Raise maxTowers by 4 in each style (12, 14, 16) and let the spend loop take up to 14 steps per wave instead of 6.
5. Old robot switch. Add a Lab setting "Robot" with "Current" and "Plays like Mr. Scott" (default). "Current" must give exactly the same results as before this task.
6. W1-L1 targets. Green, yellow and red compare every level to W1-L1 measured by the same robot. Measure W1-L1 again with the chosen robot and use those targets (the same way custom dials already recompute them). Show them in the Copy results text, and put "Robot: Plays like Mr. Scott" or "Robot: Current" in its header.
6b. Expert ceiling. Mr. Scott decided W3-L2 Expert as it is now is close to the hardest Expert should be. After the robot changes, run W3-L2 Expert at 100% and save its win rate and Anchor as the "Expert ceiling" in labTypes.ts. Mark any Expert target cell that is harder than the ceiling as red "Too hard", even when W1-L1 says otherwise. Show the ceiling numbers in the Copy results text.
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-23: Lab robot buys during waves, tries Rail openings, spends leftover crystals". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab robot plays like Mr. Scott: Fluent between waves, buys during waves with kill crystals, spends everything. (Nov 29)" and "W3-L2 Expert as it is now is close to the ceiling for Expert. Do not make Expert harder than this; the Lab uses it as the top of the Expert scale. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: the Robot setting shows. Run W3-L2 with the default.
2. Expert at 100% shows at least some wins (today it shows 0).
3. The Copy results text shows the Expert ceiling numbers.
4. Click Copy results and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; nothing the game uses changed.
- "Current" gives the same numbers as Test 13 (W3) and Run 4 (W2).
- Compare W3-L2 and W3-L1 with Test 19; then decide whether World 3 Hard needs retuning (Test 19 problem 2).

---

## S-20: World 3 Level 2, Stonewatch Pass (silent e long o, o_e)

Status: built (synced 8335f7d, Nov 29; word list and new clips checked by Claude)
Goes with: CHECKLIST Step 8 (World 3 Level 2); DESIGN.md section 5, "World 3 Level 2 word list"

Why: next level in the skill sequence. Long o with silent e (o_e) is the new lock; a_e and i_e from Level 1 come back as review locks. Claude wrote and checked the word list (word_check.py: 0 flags). This prompt adds the words, the sound rule and the level shell. The level borrows the Dawnbreak Terrace map and waves for now; its own map and new creatures come in a later prompt, and the Balance Lab sets its numbers.

PASTE INTO AI STUDIO:

```
Task S-20: add World 3 Level 2, "Stonewatch Pass", with the silent e long o (o_e) words below. Do only this task.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/components/QuickVoiceCheckModal.tsx, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips added to the sprite and manifest), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts (it already has an o_e entry), src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Sound rule. In PATTERN_RULES add o_e: label "Long o (o_e)", shortLabel "o_e", show "/ō/", word "home", ruleAudioId "rule.magice.v1", ruleLine "When a silent e sits at the end, it makes the vowel say its long name."

2. Spanish support. In ellSpanish.ts add o_e:
   labelEs: 'Vocal larga "o_e" (e muda)'
   tipEs: 'La "e" al final es muda y hace que la "o" diga su nombre en inglés: "ou".'
   bridgeEs: 'Compara "hop" (o corta) con "hope" (o larga /ou/). Practica con "home", "note" y "rope".'

3. Voice check profile. In QuickVoiceCheckModal.tsx add o_e: label "Long o (o_e)", soundTile "o_e", anchor "hope", contrast "hop", contrastPattern "o", tip "Let the silent e make the vowel say its long name, "oh", and round your lips as you say it.", swapHint "Round the vowel into its name ("oh") instead of the short "o" in hop."

4. Words. Add W3_L2_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). Mark cognate: true on note, code, zone and vote.
   home  o_e  [h,o,m,e]   1  [hum, hike]   casa
   hope  o_e  [h,o,p,e]   1  [hop, hate]   esperanza
   note  o_e  [n,o,t,e]   1  [not, nine]   nota
   rope  o_e  [r,o,p,e]   1  [rap, ride]   cuerda
   robe  o_e  [r,o,b,e]   1  [rob, rib]    bata
   code  o_e  [c,o,d,e]   1  [cod, cake]   código
   zone  o_e  [z,o,n,e]   1  [zip, zap]    zona
   joke  o_e  [j,o,k,e]   1  [jug, jab]    chiste
   vote  o_e  [v,o,t,e]   1  [vat, vet]    votar
   pole  o_e  [p,o,l,e]   1  [pot, pine]   poste
   stone o_e  [st,o,n,e]  1  [stun, stem]  piedra
   spoke o_e  [sp,o,k,e]  1  [spun, spin]  habló
   froze o_e  [fr,o,z,e]  1  [frog, frill] se congeló
   chose o_e  [ch,o,s,e]  1  [chop, chip]  eligió
   gate  a_e  [g,a,t,e]   1  [got, get]    portón
   name  a_e  [n,a,m,e]   1  [nine, nap]   nombre
   tape  a_e  [t,a,p,e]   1  [tap, top]    cinta
   time  i_e  [t,i,m,e]   1  [tame, tin]   tiempo
   kite  i_e  [k,i,t,e]   1  [kit, cat]    cometa
   ride  i_e  [r,i,d,e]   1  [rid, red]    montar
   Add W3_L2_RUNES (kind rune, azureRef = the rune itself):
   zote o_e [z,o,t,e] 1 [zot, zite]
   vope o_e [v,o,p,e] 1 [vop, vipe]
   fobe o_e [f,o,b,e] 1 [fob, fibe]
   jome o_e [j,o,m,e] 1 [jom, jime]
   dobe o_e [d,o,b,e] 1 [dob, dabe]
   tobe o_e [t,o,b,e] 1 [tob, tibe]
   bape a_e [b,a,p,e] 1 [bipe, bap]
   zime i_e [z,i,m,e] 1 [zame, zim]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

5. New clips in Leda's voice, added to the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Sounds (IPA):
   home hoʊm, hope hoʊp, note noʊt, rope roʊp, robe roʊb, code koʊd, zone zoʊn, joke dʒoʊk, vote voʊt, pole poʊl, stone stoʊn, spoke spoʊk, froze froʊz, chose tʃoʊz,
   hop hɑp, not nɑt, rob rɑb, cod kɑd,
   zote zoʊt, vope voʊp, fobe foʊb, jome dʒoʊm, dobe doʊb, tobe toʊb,
   vop vɑp, fob fɑb, jom dʒɑm, dob dɑb, tob tɑb, vipe vaɪp, fibe faɪb, jime dʒaɪm, dabe deɪb.
   Also add snd:o_e: a pure long o sound /oʊ/, no schwa, made the same way as snd:a_e and snd:i_e (BUILD.md section 5).
   Keep every existing clip exactly as it is.

6. Level. Add W3_LEVEL2 by copying W3_LEVEL1, then change only these:
   id 'w3-l2', num 2, name 'Stonewatch Pass'
   headline 'Hold Stonewatch Pass'
   description 'Wind-carved stone towers guard the high pass. Hold the road while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp.'
   wordsSummary 'silent-e long o (o_e), with a_e and i_e review, plus runes'
   rewardSummary 'Long o (o_e) sealed'
   vowels ['o_e', 'a_e', 'i_e'] (o_e first)
   runeRate 0.28
   realWords W3_L2_REAL_WORDS, runes W3_L2_RUNES
   Keep the same map, backdrop, path, no-build areas, waves, defenders, startCrystals 520, minWaves 7 and balance numbers as W3-L1 for now.
   Cutscenes: reuse W3-L1's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Stonewatch Pass. Master silent-e long o (o_e) to seal the pass."
     victory: "Stonewatch Pass is sealed. Long o (o_e) mastered."
     defeat: "The rift creatures broke through the pass. Regroup and try again."
   Spanish for those three lines:
     "Paso de la Atalaya de Piedra. Domina la o larga con e muda ("o_e") para sellar el paso."
     "El Paso de la Atalaya de Piedra está sellado. Dominaste la o larga ("o_e")."
     "Las criaturas del rift cruzaron el paso. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL1.nextLevelId = 'w3-l2'. Add 'w3-l2' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e) · Free Placement'. In MAP_URLS set 'w3-l2' to the W3-L1 map image.
   W3-L2 opens on the world map only after W3-L1 is won, like every other level.

7. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode.

8. Run the multi-voice Azure speech benchmark (BUILD.md section 4) on the o_e words and the six o_e runes. Report any word or rune that fails when read correctly. Do not change speech.ts in this task; just list the failures in the session log.

9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-20: World 3 Level 2, Stonewatch Pass (o_e)". Update docs/DESIGN.md section 7 with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 2 (Stonewatch Pass) teaches silent-e long o (o_e) with a_e and i_e as review locks. Its word list is Claude's and must not change without Claude. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Win W3-L1 (or use Unlock All Levels in Teacher Mode). Stonewatch Pass shows on the World 3 map.
2. In the level, the Forge shows three locks: o_e, a_e, i_e.
3. Tap the speaker on home, hope, stone and a rune like zote. Each sounds right in Leda's voice, long o clearly, not "hop".
4. Miss an o_e word on purpose. The rule card says long o and plays the silent e rule.
5. Spanish on: an o_e word shows its Spanish meaning.
6. Run the Balance Lab on W3-L2 and paste the results to Claude.
7. Sync to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L2 matches this list word for word.
- Every W3-L2 word and choice has a clip; snd:o_e exists.
- W3-L1 plays the same as before. Lint and build pass.
- Read the Azure benchmark results in the Studio session log.
- Next prompt: Stonewatch Pass map, plus new creatures and a defender (Mr. Scott's rule: at least two new creatures and one new defender per level), then balance from the Lab run.

---

## S-19: Kill box robot in the Balance Lab

Status: on hold (Mr. Scott, Nov 28). Do not run unless he asks.
Goes with: CHECKLIST Step 5b; Mr. Scott's report Nov 28

Why: Mr. Scott beat W1-L5 without losing any Anchor using one Golem in front of the bridge and about 4 Tesla Spires and 4 Ember Cannons (difficulty not stated). He expects this to work on nearly every level. The Lab robot clusters defenders in most random plans but does not follow this recipe, and it buys only between waves.

PASTE INTO AI STUDIO:

```
Task: add a "Kill box" robot to the Balance Lab. This is Mr. Scott's strategy. Do only this task.

Files: src/balance/ and the Balance Lab screen only. Do not change the game itself.

1. Add a Lab choice called "Robot style" with "Current" and "Kill box". Current must give the same results as before.
2. Kill box defenders: one Stone Golem blocking the trail, then Tesla Spires and Ember Cannons on legal tower spots that cover the trail closest to that Golem. Up to 4 Tesla Spires and 4 Ember Cannons, built in turns (Tesla, Ember, Tesla, Ember). No other defenders. If a level has only Tesla or only Ember, use the one it has. If it has no Golem, or neither tower, show "not unlocked".
3. Golem position: try every legal spot from 5 percent to 85 percent of the trail, in steps of 5 percent, measured from the Rift. Report the best one. Follow whatever placement limits the game has now.
4. Spend as fast as possible: the Golem comes first. Then buy the next item as soon as it is affordable, at any moment, including during a wave. In Kill box style the simulation must allow building and upgrading during waves, using the same costs and rules as the game. Try three orders and report the best: (a) build all towers, then upgrade; (b) fully upgrade each tower before building the next; (c) build two towers, upgrade both, then repeat. Include specializations, trying both Golem choices and using the Lab's existing smart choice for towers.
5. Hero powers work the same as in the Current robot.
6. Reading: first use the Lab's current reading model unchanged. Then, for each difficulty's target cell only (Easy 40, Normal 60, Hard 80, Expert 100), run the best kill box again with the robot reading fewer words between waves: 5, 3, 1 and 0 (skip any number that is not lower than the level's normal count). The robot starts the next wave right away after those words. Keep all Rift Lock and Final Wave rules. If the locks never fill, stop at the Lab's wave limit and call it "did not finish". Report the lowest number that still wins at least 80 percent of runs, and the total words read.
7. Results: use the same grid for the best kill box. Under each level list the Golem position (percent of trail), the build order, and the fewer-words results. The Copy results header must say "Robot: Kill box". Turn balance suggestions off for this style. Let Mr. Scott run one level or all levels.
8. Do not change levels, creatures, defenders, costs, balance numbers, waves, words, the game engine's rules, speech, voices, Spanish supports, difficulty settings or save data. If the game and the Lab need a shared rule, read it from the game without changing how the game behaves.
9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-19: Kill box robot in the Balance Lab". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab must test Mr. Scott's kill box (one Golem plus Tesla Spires and Ember Cannons, built as fast as possible) before levels are retuned. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Balance Lab, Robot style Kill box, run W1-L5. The copied results say "Robot: Kill box".
2. Run all levels and paste the results to Claude.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- Only src/balance/, the Lab screen, BUILD.md and the session log changed.
- Current robot results are unchanged.
- Kill box buys during waves; compare W1-L5 with Mr. Scott's play.

---

## S-18: Limit trail defenders

Status: parked (Mr. Scott, Nov 28). Do not run unless he asks.

Rules: at most 2 Stone Golems and 2 Spike Pits; no Golem, Spike Pit or Gravity Snare in the first 25 percent of the trail from the Rift; the Lab follows the same rules. Full prompt text was given in chat.

---

## S-17: Words read during a wave count toward the next wave

Status: synced (a6f92b9); code read, lint and build pass; play check from Mr. Scott
Goes with: CHECKLIST Step 5b; Mr. Scott's decision Nov 28

Why: words read during a wave pay full crystals but do not bring the next wave closer, so a fast reader earns far more per wave than the Balance Lab assumes (the Lab models only the words read between waves). Mr. Scott's son won Expert easily this way. With this change, every word still pays in full, crystals per wave stay what the Lab expects, and a fast reader simply gets the next wave sooner.

PASTE INTO AI STUDIO:

```
Task: let words read during a wave count toward the next wave. Do only this task.

Files: src/game/CanvasBattleEngine.ts, and src/components/BattleHUD.tsx only if the wave chip needs it. Leave everything else alone.

1. Add a private counter wordsBankedInWave (starts at 0). While phase is 'wave', every word that would count toward wordsUntilWave between waves (use the exact same rule as the existing code that does this.wordsForgedInWait += 1) adds 1 to wordsBankedInWave, up to a cap of getWordsPerWave(). Words past the cap still pay crystals and everything else as they do now; they just do not bank. Do not start a wave from inside a wave.
2. Every word keeps paying exactly what it pays now, during waves and between waves: crystals, Mega Forge, hero power charge, Rift Lock and mastery credit. Do not reduce any payout.
3. At both places where a cleared wave goes to phase 'between' (the normal wave clear and the bonus wave clear), replace the reset with:
   this.wordsForgedInWait = this.wordsBankedInWave;
   this.wordsUntilWave = Math.max(0, this.getWordsPerWave() - this.wordsBankedInWave);
   this.wordsBankedInWave = 0;
   Keep the wave bonus crystals and the toast as they are.
4. If wordsUntilWave is 0 after step 3, the next wave starts on its own after 3 seconds. Show this toast at the moment of the wave clear: "Next wave words already read! Wave {n} starts in 3 seconds." where {n} is the next wave number. The 3 seconds run on game time: they stop while the game is paused, while the miss instruction card is up, and during Time Freeze, and they follow 2x speed. Students can still build, upgrade and use the Send button during those 3 seconds. If the next wave is the Final Wave, use the same rule.
5. Reset wordsBankedInWave to 0 when a battle starts, when the final wave is cleared, and in startBonusSurge.
6. During a wave, the wave chip in BattleHUD shows the countdown for the next wave the same way it does between waves (for example "W4 · 5w"), going down as words are banked. Only change BattleHUD if it does not already show this.
7. Keep working exactly as now: the Wave 3s and Fluent playtest buttons (still in Teacher Mode only), speech checking, tap mode, voices, Spanish supports, save data, difficulty and dials, the Balance Lab (src/balance/ stays untouched), Expert grace and the miss instruction card.
8. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-17: words read during a wave count toward the next wave (3 second start when already read)". Add this line to the Mr. Scott's decisions list in BUILD.md: "Words read during a wave count toward the next wave; every word still pays in full. A fast reader gets the next wave sooner instead of extra crystals per wave. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Play a World 1 level, keep reading during wave 1: the wave chip counts down during the wave, and after the wave clears, the toast says the next wave starts in 3 seconds and it does.
2. Read nothing during a wave: after it clears, you still need the usual words before the next wave.
3. Teacher Mode, Wave 3s button on an Expert level: it should no longer feel like an easy win.
4. Your son replays an Expert level reading as fast as he can: still winnable, but hard.
5. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only CanvasBattleEngine.ts (and BattleHUD.tsx if needed), BUILD.md and the session log.
- Read the banking code: cap at one wave of words, payouts unchanged, 3 second start uses game time.
- Headless play: read during a wave and check the next wave starts 3 seconds after the clear.

---
