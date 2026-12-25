// S-437 to S-439 test (W7-L5 Keeper Throne World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-435 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), SR = await imp(here, 'src/data/scoutReports.ts');
const SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS['w7-l5'], l4 = L.LEVELS['w7-l4'], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const rd = (f: string) => fs.readFileSync(path.join(REPO, f), 'utf8');
const doc = rd('docs/W7-L5-ORDERS-AND-SEAL.md'), map = JSON.parse(rd('tools/power-plan/step9w7l5/map_traced.json')), wv = JSON.parse(rd('tools/power-plan/step9w7l5/waves_traced.json'));
const smart = (k: string) => JSON.parse(rd(`tools/power-plan/step9w7l5/smart/${k}_traced.json`));
const lists = [lv.waves, lv.wavesByDifficulty?.normal, lv.wavesByDifficulty?.easy];
ok('Phase Sniper: planned cost, reach, damage and rate, true damage, limit 3, Ghost Round opens in World 8, card text, target buttons', () => {
  const d = L.DEFENDERS.phasesniper, p = PD.PLANNED_DEFENDERS.phasesniper;
  for (const k of ['cost', 'up', 'damageType']) assert.deepEqual(J(d[k]), J(p[k]), k);
  d.levels.forEach((x: any, i: number) => { for (const k of ['dmg', 'range', 'rate']) assert.equal(x[k], p.levels[i][k], k + i); assert.equal(x.hitsAir, true); });
  for (const k of ['a', 'b']) { for (const f of ['dmg', 'range', 'rate']) assert.equal(d.spec[k].stats[f], p.spec[k].stats[f], k + f); assert.equal(d.spec[k].cost, p.spec[k].cost); }
  assert.equal(d.seesHidden, true); assert.equal(SIM.DEFENDER_FIELD_LIMITS.phasesniper, 3);
  assert.equal(L.specOpensLabel(lv, 'phasesniper', 'a'), 'Opens in World 8'); assert.equal(L.specOpensLabel(lv, 'phasesniper', 'b'), null);
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes('> ' + t), t);
  assert.ok(fs.readFileSync(path.join(here, 'src/data/ellSpanish.ts'), 'utf8').includes("nameEs: 'Francotirador de Fase'")); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'phasesniper');
  assert.ok(fs.readFileSync(path.join(here, 'src/components/BattleHUD.tsx'), 'utf8').includes("'ion', 'phasesniper'].includes(snap.selectedDef.type)"));
});
ok('Vault Drake and Vault Keeper: planned numbers but the approved health, cards, pictures', () => {
  for (const [id, hp] of [['vaultdrake', 300], ['vaultkeeper', 4400]] as any) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); assert.equal(g.hp, hp); for (const k of ['speed', 'anchor', 'shards', 'hit', 'size', 'flying', 'phase', 'isBoss', 'armor', 'shielded', 'slowResist', 'gravityResist']) assert.deepEqual(g[k], p[k], id + ' ' + k);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${k.does} ${k.beats}`), id);
  }
  assert.equal(L.CREATURES.vaultkeeper.noHold, true); assert.deepEqual(J(L.KEEPER_RULES), { sandAt: [0.66, 0.33], sandSeconds: 3 });
  for (const id of ['phasesniper', 'vaultdrake', 'vaultkeeper']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id); assert.deepEqual(TP.missingIntel('w7-l5'), []);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS['w7-l5'], lv.backdropImage); assert.ok(lv.backdropImage.includes('keeper_throne') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = rd('tools/placement/w7l5/buildGround_w7l5.ts'); assert.deepEqual(J(BG.BUILD_GROUND['w7-l5']), J(new Function('return {' + rows.slice(rows.indexOf("'w7-l5':")) + '}')()['w7-l5']));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lists[0]), clean(wv.waves)); assert.deepEqual(clean(lists[1]), clean(wv.wavesNormal)); assert.deepEqual(clean(lists[2]), clean(wv.wavesEasy));
  assert.deepEqual(lv.balance, { easy: 0.2, normal: 0.32, hard: 0.36, expert: 0.38 }); assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.trapPower, { chrono: 0.4 }); assert.equal(lv.startCrystals, 880);
  assert.deepEqual(lv.lockedSpecs, { ...l4.lockedSpecs, phasesniper: 'a' }); assert.deepEqual(lv.defenders, [...l4.defenders, 'phasesniper']);
  for (const list of lists) { assert.deepEqual(list.flatMap((w: any, i: number) => w.groups.filter((g: any) => g.finalOnly).map((g: any) => [i, g.type, g.count])), [[6, 'vaultkeeper', 1]]); }
});
const order = (groups: any[]) => [...new Set([...groups].sort((a, b) => (a.delay || 0) - (b.delay || 0)).map((g) => g.type))];
ok('scout reports: pictures match the waves on all three lists, and "or two" and plurals are true at every count', () => {
  const rs = SR.SCOUT_REPORTS['w7-l5']; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7, 7]); const all = Object.values<any>(SR.SCOUT_REPORTS).flat(); assert.equal(new Set(all.map((r: any) => r.id)).size, all.length, 'ids');
  const NAMES: any = { sandwraith: ['sand wraith', 'sand wraiths'], shadowtwin: ['shadow twin', 'shadow twins'], vaultdrake: ['vault drake', 'vault drakes'], gildedbeetle: ['gold beetle', 'gold beetles'], runegolem: ['rune golem', 'rune golems'], crystalspider: ['glass spider', 'glass spiders'], vaultguardian: ['stone giant', 'stone giants'], glyphwisp: ['wisp', 'wisps'], gundrone: ['hornet', 'hornets'], jettrooper: ['jet', 'jets'] };
  for (const r of rs) {
    assert.equal(Boolean(r.final), r.id === 'w7f07b'); assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs);
    for (const list of lists) for (const scale of [1, lv.countScale?.expert || 1]) {
      const gs = list[r.wave - 1].groups.filter((g: any) => !g.finalOnly || r.final); assert.deepEqual(order(gs), r.named, r.id);
      for (const [t, [one, many]] of Object.entries<any>(NAMES)) { const c = gs.filter((g: any) => g.type === t).reduce((a: number, g: any) => a + Math.max(1, Math.round(g.count * scale)), 0); if (!c) continue; const low = r.text.toLowerCase();
        if (low.includes(`a ${one} or two`)) assert.ok(c <= 2, `${r.id} ${t} ${c}`); else if (new RegExp(`\\b${many}\\b`).test(low)) assert.ok(c >= 2, `${r.id} ${t} ${c}`); else assert.equal(c, 1, `${r.id} ${t} ${c}`); }
    }
  }
});
const spots = smart('A').filter((t: any) => !['spike', 'shocktrap', 'fog', 'chrono'].includes(t.type));
function fight(type: string, towers: string[], extra: any = {}) {
  const keep = lv.wavesByDifficulty.normal; lv.wavesByDifficulty.normal = [{ hp: 1, groups: [{ type, count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  const plan = towers.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
  try { return SIM.simulateBattle({ levelId: 'w7-l5', difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1, ...extra }).combatReport.damageByWeapon; } finally { lv.wavesByDifficulty.normal = keep; }
}
ok('the Lab: arrows alone do nothing to a drake, the sniper hurts it; the sniper hits a hidden twin and lights nothing for the Archers', () => {
  assert.equal(fight('vaultdrake', ['archer', 'archer', 'archer']).archer || 0, 0); assert.ok(fight('vaultdrake', ['phasesniper']).phasesniper > 0);
  assert.equal(fight('shadowtwin', ['archer', 'archer']).archer || 0, 0); const m = fight('shadowtwin', ['phasesniper', 'archer', 'archer']); assert.ok(m.phasesniper > 0, js(m));
});
ok('the Lab: Sand Form stops the Keeper being hurt by plain hits for a while (less harm than with no Sand Form)', () => {
  const T = ['rail', 'rail', 'missile', 'plasma', 'arclance', 'rail', 'plasma', 'arclance'].slice(0, spots.length), sum = () => Object.values<any>(fight('vaultkeeper', T, { overrideBalanceScale: 1 })).reduce((a, b) => a + b, 0);
  const a = sum(), old = L.KEEPER_RULES.sandAt.slice(); L.KEEPER_RULES.sandAt.length = 0; const b = sum(); L.KEEPER_RULES.sandAt.push(...old); console.log('     Keeper harm with Sand Form', Math.round(a), 'without', Math.round(b)); assert.ok(a < b);
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { if (id === 'w7-l5') continue; assert.equal(js(L.LEVELS[id]), js(LB.LEVELS[id]), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
});
ok('the Lab: smart plans A, C and E legal and win Normal', () => {
  for (const k of ['A', 'C', 'E']) { const r = SIM.simulateBattle({ levelId: 'w7-l5', difficulty: 'normal', towerPlan: smart(k), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false }); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
