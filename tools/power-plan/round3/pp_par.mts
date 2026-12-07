// Fix round 3 (Dec 7, 2026): Power Plan runs spread over worker threads, for the S-112 runPowerPlan(options, getParts).
// Each seed's part is computed by computePowerPlanSeedPart in a worker; runPowerPlan combines them in seed order,
// so every number equals a one-worker run.
// Bundle first:  ../../lab-speed/bundle.sh ROOT pp_par.mts out/pp_par_X.mjs   (from a folder with a node_modules link)
// Usage:
//   WORKERS=4 node pp_par_X.mjs one LEVEL DIFF MODE [SCALE]          (env SEEDS=101,... to override the seeds)
//   WORKERS=4 node pp_par_X.mjs batch LEVEL:DIFF[,LEVEL:DIFF...]     tune (default start health), then no_newest,
//        no_rail, no_flame, control at the tuned health (env MODES to pick alarm modes, TUNESEEDS, ALARMSEEDS,
//        SCALES=LEVEL:DIFF=0.3,... to skip the tune and use a fixed health)
// Prints one JSON line per run (stdout): headline numbers, tune history, plans, damage shares, sha of the whole result.
import { Worker, isMainThread, parentPort } from 'node:worker_threads';
import { createHash } from 'node:crypto';
const ROOT = process.env.ROOT!;
const PP: any = await import(`${ROOT}/src/balance/powerPlanRunner.ts`);

if (!isMainThread) {
  parentPort!.on('message', (m: any) => {
    const out = PP.computePowerPlanSeedPart(m.job, m.baseSeed);
    parentPort!.postMessage({ id: m.id, out });
  });
} else {
  const n = Number(process.env.WORKERS || 4);
  const workers = Array.from({ length: n }, () => new Worker(new URL(import.meta.url)));
  const idle = [...workers]; const queue: any[] = []; const waiting = new Map<number, (v: any) => void>(); let nextId = 1;
  const pump = () => { while (idle.length && queue.length) { const w = idle.pop()!; w.postMessage(queue.shift()); } };
  for (const w of workers) w.on('message', (m: any) => { waiting.get(m.id)!(m.out); waiting.delete(m.id); idle.push(w); pump(); });
  const submit = (job: any, baseSeed: number) => new Promise<any>((res) => { const id = nextId++; waiting.set(id, res); queue.push({ id, job, baseSeed }); pump(); });
  const getParts = async (job: any, seeds: number[], onSeedDone: () => void) =>
    Promise.all(seeds.map((s) => submit(job, s).then((p) => { onSeedDone(); return p; })));
  const seedsFrom = (v?: string) => (v ? v.split(',').map(Number) : undefined);

  async function one(levelId: string, diff: string, mode: string, scale: number, seeds?: number[]) {
    const t0 = performance.now();
    const r: any = await PP.runPowerPlan({ config: { levelId, difficulty: diff, balanceScale: scale, mode, seeds } }, getParts);
    const ms = Math.round(performance.now() - t0);
    delete r.id; delete r.createdAt; delete r.elapsedMs;
    const sha = createHash('sha256').update(JSON.stringify(r)).digest('hex').slice(0, 16);
    const out = { level: levelId, diff, mode, scale: r.balanceScale, ramp: r.rampTargetPct, status: r.rampStatus,
      any: r.anyPlanWinRate, lab: [r.labWinRate, r.labAnchorPct], best: [r.bestWinRate, r.bestAnchorPct],
      good: [r.goodWinRate, r.goodAnchorPct], seeds: r.seeds.length,
      tune: (r.tuneHistory || []).map((t: any) => [t.balanceScale, t.labWinPct, t.labAnchorPct, t.chosen ? 1 : 0]),
      seedLines: r.seedSummaries.map((s: any) => [s.baseSeed, s.bestWinRate, s.bestAnchorPct, s.goodWinRate, s.goodAnchorPct, s.labWinRate, s.labAnchorPct, s.planSummary]),
      weapons: r.combatSummary.weapons.map((w: any) => [w.weaponId, Number(w.damageSharePct.toFixed(1)), w.usedInSeeds]),
      leaked: r.combatSummary.leaked.map((l: any) => [l.creatureId, Number(l.avgLeaked.toFixed(2))]),
      ms, sha };
    console.log(JSON.stringify(out));
    console.error(`${levelId} ${diff} ${mode} ${r.balanceScale} lab ${Math.round(r.labWinRate * 100)}/${Math.round(r.labAnchorPct * 100)} good ${Math.round(r.goodWinRate * 100)} ${ms}ms`);
    return r;
  }

  const [cmd, ...rest] = process.argv.slice(2);
  if (cmd === 'one') {
    const [levelId, diff, mode, scaleArg] = rest;
    await one(levelId, diff, mode, Number(scaleArg || 0), seedsFrom(process.env.SEEDS));
  } else if (cmd === 'batch') {
    const cells = rest[0].split(',');
    const modes = (process.env.MODES ?? 'no_newest,no_rail,no_flame,control').split(',').filter(Boolean);
    const fixed: Record<string, number> = {};
    for (const kv of (process.env.SCALES || '').split(',').filter(Boolean)) { const [k, v] = kv.split('='); fixed[k] = Number(v); }
    for (const cell of cells) {
      const [levelId, diff] = cell.split(':');
      let scale = fixed[cell];
      if (scale === undefined) {
        const t = await one(levelId, diff, 'tune', 0, seedsFrom(process.env.TUNESEEDS));
        scale = t.balanceScale;
      }
      for (const m of modes) await one(levelId, diff, m, scale, seedsFrom(process.env.ALARMSEEDS));
    }
  }
  for (const w of workers) await w.terminate();
}
