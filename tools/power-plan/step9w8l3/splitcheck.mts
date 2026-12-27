// splitcheck.mts PLAN.json: the split question. A level of seven waves with ONE Rift Hydra in each and nothing else (Normal, health
// 0.2), fought by PLAN. Prints kills, crystals paid for kills and the world's kill cap a wave, so one can read off whether the
// three Null Swarm that come out of a Hydra count as kills and pay. Then the same with 12 Hydras a wave, to reach the cap.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
for (const n of [1, 12]) {
  const wf = (process.env.TMPDIR || '/tmp') + `/_split${n}.json`;
  fs.writeFileSync(wf, JSON.stringify({ waves: Array.from({ length: 7 }, () => ({ hp: 1, groups: [{ type: 'rifthydra', count: n, gap: 2.2 }] })), start: 5000, balance: { easy: 0.2, normal: 0.2, hard: 0.2, expert: 0.2 } }));
  const L: any = await apply(root, wf);
  const S: any = await import(`${root}/src/balance/sim.ts`);
  const PLAN = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')).map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: (t.upgrades || []).map((u: any) => ({ ...u, buyBeforeWave: 1 })) }));
  const r = S.simulateBattle({ levelId: 'w8-l3', difficulty: 'normal', towerPlan: PLAN, readingAccuracy: 0, seed: 5, maxWaves: 7, validatePlacement: true, overrideStartCrystals: 50000, useHeroPowers: false });
  const kills = Object.values<number>(r.combatReport.killsByWeapon || {}).reduce((a, b) => a + b, 0);
  console.log(JSON.stringify({ hydrasAWave: n, waves: r.waves.length, win: r.win, anchor: r.finalAnchor, killsByTowers: kills, leaked: r.leakedByType, killCapAWave: S.waveKillCapForWorld('w8'), hydraPays: L.CREATURES.rifthydra.shards, swarmPays: L.CREATURES.nullswarm.shards,
    perWave: r.waves.map((w: any) => Object.fromEntries(Object.entries(w).filter(([k, v]) => typeof v === 'number' && /kill|crystal|shard/i.test(k)))) }));
}
