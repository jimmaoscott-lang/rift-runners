const root = process.env.NEW!;
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const [diff, h] = process.argv.slice(2);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const seed = BL.getLabCellSeed(Number(process.env.LS || 101), 'w4-l5', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const r = N.runBalanceBot({ levelId: 'w4-l5', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
const ev = r.randomPlansEvaluated;
const top: Record<string, number> = {}; const wv: Record<string, number> = {}; let lost = 0;
const leakTot: Record<string, number> = {};
for (const e of ev) { if (e.result.win) continue; lost++;
  const lk = e.result.leakedByType; let best = '', bd = 0;
  for (const [k, v] of Object.entries<any>(lk)) { leakTot[k] = (leakTot[k]||0) + v.anchorDmg; if (v.anchorDmg > bd) { bd = v.anchorDmg; best = k; } }
  top[best] = (top[best]||0)+1; wv[e.result.wavesCleared] = (wv[e.result.wavesCleared]||0)+1; }
console.log(JSON.stringify({ diff, h, n: ev.length, lost, winAll: r.winRateAll, evaluated: r.evaluatedCount, topLeakerOfLosers: top, wavesClearedOfLosers: wv, anchorDmgByType: leakTot }));
const o = r.optimal; 
console.log('BEST', JSON.stringify({ out: o.result.outcome, anchor: o.result.finalAnchor, words: o.result.totalWordsRead, mega: o.result.megaForges, powers: o.result.powersUsed, leaked: o.result.leakedByType, kills: o.result.combatReport.killsByWeapon, spent: o.result.combatReport.crystalsSpentByWeapon }));
console.log('BESTWAVES', JSON.stringify(o.result.waves.map((w:any)=>[w.wave, w.crystalsBeforeReading, w.crystalsFromReading, w.crystalsFromKills, w.crystalsFromWaveBonus, w.crystalsSpent, w.anchorAfter, Math.round(w.durationSec)])));
console.log('BESTPLAN', JSON.stringify(o.plan.map((p:any)=>[p.type, p.position, p.buyBeforeWave, (p.upgrades||[]).map((u:any)=>(u.spec||u.level)+'@'+u.buyBeforeWave).join(',')])));
// a few random winners and losers
const s = (e:any)=>JSON.stringify({win:e.result.win, wc:e.result.wavesCleared, anchor:e.result.finalAnchor, leaked:Object.fromEntries(Object.entries<any>(e.result.leakedByType).map(([k,v])=>[k,v.count])), towers:e.plan.map((p:any)=>p.type+'@'+p.buyBeforeWave).join(' ')});
ev.slice(0,12).forEach((e:any)=>console.log(s(e)));
