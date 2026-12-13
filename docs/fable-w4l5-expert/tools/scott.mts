const root = process.env.NEW!;
const S: any = await import(`${root}/src/balance/sim.ts`);
const px = (x: number, y: number) => ({ u: +((x - 50) / 1376).toFixed(4), v: +((y + 31) / 823).toFixed(4) });
const up = (w: number, spec?: string, w3?: number, ws?: number) => { const a: any[] = [{ level: 2, buyBeforeWave: w }, { level: 3, buyBeforeWave: w3 ?? w + 1 }]; if (spec) a.push({ spec, buyBeforeWave: ws ?? w + 2 }); return a; };
const PLANS: Record<string, any[]> = {
  // Plan A: first Expert win (screens 1 to 3): Golem and Fog on each road
  A: [
    { type: 'laser', position: px(300, 365), buyBeforeWave: 1, upgrades: up(2, 'b') },
    { type: 'harpoon', position: px(1040, 360), buyBeforeWave: 1, upgrades: up(3, undefined) },
    { type: 'lens', position: px(1180, 322), buyBeforeWave: 1, upgrades: up(5, 'b', 6, 7) },
    { type: 'laser', position: px(1160, 392), buyBeforeWave: 1, upgrades: up(2, 'b') },
    { type: 'harpoon', position: px(418, 335), buyBeforeWave: 1, upgrades: up(3, 'b') },
    { type: 'golem', position: { u: 0.29, v: 0.62 }, buyBeforeWave: 2, upgrades: up(4, 'a') },
    { type: 'golem', position: { u: 0.785, v: 0.63 }, buyBeforeWave: 2, upgrades: up(4, 'a') },
    { type: 'fog', position: { u: 0.276, v: 0.69 }, buyBeforeWave: 3, upgrades: up(5, 'a') },
    { type: 'fog', position: { u: 0.795, v: 0.69 }, buyBeforeWave: 3, upgrades: up(5, 'a') },
    { type: 'rail', position: px(548, 330), buyBeforeWave: 4, upgrades: up(6) },
    { type: 'rail', position: px(920, 410), buyBeforeWave: 5, upgrades: [{ level: 2, buyBeforeWave: 7 }] },
  ],
  // Plan B: second Expert win (Dec 13 screenshot): no Golem, no Fog
  B: [
    { type: 'laser', position: px(428, 335), buyBeforeWave: 1, upgrades: up(2, 'b') },
    { type: 'harpoon', position: px(925, 405), buyBeforeWave: 1, upgrades: up(3, 'b') },
    { type: 'lens', position: px(1160, 300), buyBeforeWave: 1, upgrades: up(5, 'b', 6, 7) },
    { type: 'laser', position: px(1040, 430), buyBeforeWave: 1, upgrades: up(2, 'b') },
    { type: 'harpoon', position: px(308, 365), buyBeforeWave: 1, upgrades: up(3, 'b') },
    { type: 'harpoon', position: px(548, 355), buyBeforeWave: 2, upgrades: up(4, 'b') },
    { type: 'frost', position: px(428, 250), buyBeforeWave: 3, upgrades: up(5, 'a') },
    { type: 'frost', position: px(1155, 420), buyBeforeWave: 4, upgrades: up(6, 'a') },
    { type: 'flak', position: px(1190, 365), buyBeforeWave: 5, upgrades: up(6) },
  ],
};
const [which, diff, hs, flags] = process.argv.slice(2);
// nudge towers the Lab calls invalid to the nearest spot it accepts (my pixel reading of the screenshots is rough)
function probe(plan: any[]) { return S.simulateBattle({ levelId: 'w4-l5', difficulty: 'easy', towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[]; }
for (const name of Object.keys(PLANS)) { const plan = PLANS[name];
  for (let i = 0; i < plan.length; i++) { const t = plan[i]; const base = { ...t.position }; const solo = [{ ...t, buyBeforeWave: 1, upgrades: [] }];
    let ok = probe(solo).length === 0;
    for (let r = 1; r <= 12 && !ok; r++) for (let a = 0; a < 16 && !ok; a++) { const p = { u: +(base.u + r * 0.004 * Math.cos(a * Math.PI / 8)).toFixed(4), v: +(base.v + r * 0.004 * 1.78 * Math.sin(a * Math.PI / 8)).toFixed(4) }; solo[0].position = p; if (probe(solo).length === 0) { ok = true; t.position = p; } }
    if (!ok) console.log('NO VALID SPOT', name, t.type, base);
  }
  const w = probe(plan.map((t: any) => ({ ...t, buyBeforeWave: 1, upgrades: [] }))); if (w.length) console.log('STILL', name, w);
}
if (process.env.DUMP) { const fs = await import('fs'); fs.writeFileSync(process.env.DUMP, JSON.stringify(PLANS)); }
if (process.env.SHOW) console.log(JSON.stringify(PLANS[which].map((t: any) => [t.type, t.position])));
const seeds = (process.env.SEEDS || '11,22,33,44,55,66,77,88,99,111').split(',').map(Number);
for (const h of hs.split(',').map(Number)) {
  let wins = 0, anc = 0, bonus = 0; const leak: Record<string, number> = {}; let warn: string[] = []; let spent = 0, words = 0;
  for (const seed of seeds) {
    const r = S.simulateBattle({ levelId: 'w4-l5', difficulty: diff, towerPlan: JSON.parse(JSON.stringify(PLANS[which])).map((t: any) => (process.env.HFIRST && t.type === 'harpoon' ? { ...t, targetMode: 'first' } : t)), readingAccuracy: Number(process.env.ACC || 1), seed, readMode: 'speak',
      playBonusSurge: process.env.BONUS === '1', strictBuildOrder: false, validatePlacement: true, overrideBalanceScale: h, useHeroPowers: process.env.NOHERO !== '1',
      buyDuringWaves: true, spendLeftoverCrystals: process.env.NOSPEND !== '1', preservePlanOrder: true });
    if (r.win) wins++; anc += r.finalAnchor; bonus += r.bonusWavesCleared; warn = r.placementWarnings; words += r.totalWordsRead;
    for (const [k, v] of Object.entries<any>(r.leakedByType)) leak[k] = (leak[k] || 0) + v.count;
    if (process.env.V) console.log(JSON.stringify({ seed, win: r.win, wc: r.wavesCleared, anchor: r.finalAnchor, kills: r.combatReport.killsByWeapon, spentBy: r.combatReport.crystalsSpentByWeapon, waves: r.waves.map((w: any) => [w.wave, w.crystalsFromReading, w.crystalsSpent, w.anchorAfter, w.defendersBuilt, w.upgradesBought]) }));
  }
  const n = seeds.length;
  console.log(JSON.stringify({ plan: which, diff, h, wins: `${wins}/${n}`, anchorAvg: +(anc / n).toFixed(1), words: Math.round(words / n), leaksPerRun: Object.fromEntries(Object.entries(leak).map(([k, v]) => [k, +(v / n).toFixed(1)])), warn }));
}
