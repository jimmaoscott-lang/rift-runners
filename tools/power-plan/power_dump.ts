// Power Plan step 1: dump today's built levels (Studio c997ad9) for the power sheet.
// Per level and difficulty: defenders, creatures, wave health totals by trait, and crystal income
// measured by replaying the saved golden best plan at 40, 60, 80 and 100% accuracy (5 rolls each).
import { LEVELS, LEVEL_ORDER, DIFFICULTIES, DIFFICULTY_ORDER, CREATURES, DEFENDERS, getLevelWaves } from './scratch/src/data/level1';
import { simulateBattle } from './scratch/src/balance/sim';
import { getRampTarget } from './scratch/src/balance/labTypes';
import * as fs from 'fs';
const golden: any[] = JSON.parse(fs.readFileSync('/home/claude/rift-runners/tools/studio-tests/golden_9fe0712.json', 'utf8'));
const out: any[] = [];
const seen = new Set<string>(); const seenCr = new Set<string>();
for (const id of LEVEL_ORDER) {
  const L: any = (LEVELS as any)[id];
  const newDef = L.defenders.filter((d: string) => !seen.has(d)); L.defenders.forEach((d: string) => seen.add(d));
  const allCr = new Set<string>();
  for (const w of [L.waves, ...Object.values(L.wavesByDifficulty || {})] as any[]) for (const wv of w) for (const g of wv.groups) allCr.add(g.type);
  const newCr = [...allCr].filter(c => !seenCr.has(c)); allCr.forEach(c => seenCr.add(c));
  for (const diff of DIFFICULTY_ORDER) {
    const dc: any = (DIFFICULTIES as any)[diff];
    const bal = L.balance?.[diff] ?? 1; const lc = L.countScale?.[diff] ?? 1;
    const waves = getLevelWaves(L, diff);
    const hp: any = { total: 0, flier: 0, armored: 0, boss: 0, regen: 0, frostproof: 0, count: 0 };
    waves.forEach((wv: any, i: number) => {
      const fb = i === waves.length - 1 ? L.finalBoost : 1;
      for (const g of wv.groups) {
        const c: any = (CREATURES as any)[g.type];
        const n = c.isBoss ? g.count : Math.max(1, Math.round(g.count * dc.countMult * lc));
        let h = n * c.hp * (wv.hp || 1) * fb * dc.hpMult * bal;
        if (c.splitsInto) h += n * c.splitsInto.count * (CREATURES as any)[c.splitsInto.type].hp * dc.hpMult * bal * (wv.hp || 1);
        hp.total += h; hp.count += n; hp.byType = hp.byType || {}; hp.byType[g.type] = (hp.byType[g.type] || 0) + h;
        if (c.flying) hp.flier += h; if ((c.armor || 0) >= 0.3) hp.armored += h; if (c.isBoss) hp.boss += h;
        if (c.regen) hp.regen += h; if (c.frostproof) hp.frostproof += h;
      }
    });
    const g = golden.find(x => x.levelId === id && x.diff === diff && x.name === 'best');
    const inc: any = {};
    for (const acc of [0.4, 0.6, 0.8, 1.0]) {
      let read = 0, locks = 0, kills = 0, bonus = 0, wavesRun = 0, words = 0, n = 0;
      if (g) for (let s = 1; s <= 5; s++) {
        const r: any = simulateBattle({ levelId: id, difficulty: diff, towerPlan: g.plan, readingAccuracy: acc as any, seed: 9000 + s, readMode: 'speak',
          strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true } as any);
        for (const w of r.waves) { read += w.crystalsFromReading; locks += w.crystalsFromLocks; kills += w.crystalsFromKills; bonus += w.crystalsFromWaveBonus; }
        wavesRun += r.totalWavesRun; words += r.totalWordsRead; n++;
      }
      inc[acc] = { start: L.startCrystals, read: read / n, locks: locks / n, kills: kills / n, bonus: bonus / n, waves: wavesRun / n, words: words / n };
    }
    out.push({ id, name: L.name, world: L.worldId, num: L.num, diff, defenders: L.defenders, newDef, creatures: [...allCr], newCr,
      startCrystals: L.startCrystals, waveEvery: L.waveEvery, minWaves: L.minWaves, listedWaves: waves.length, locks: L.vowels.length,
      runeRate: L.runeRate, finalBoost: L.finalBoost, bal, countScale: lc, hpMult: dc.hpMult, speedMult: dc.speedMult, hp,
      ramp: getRampTarget(id, diff), golden: g ? { wins: g.wins, anchorPct: g.anchorPct, towers: g.plan.map((p: any) => p.type) } : null, inc });
  }
}
fs.writeFileSync('/home/claude/tests/power_dump.json', JSON.stringify({ levels: out, defenders: DEFENDERS, creatures: CREATURES, difficulties: DIFFICULTIES }, null, 1));
console.log('ok', out.length);
