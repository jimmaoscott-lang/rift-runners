// patch.mts: Lab-only what-if switches shared by run.mts, robot.mts and search.mts (env):
//   TPOW='spike:0.3,fog:0.3,shocktrap:0.12'  sets level.trapPower on the level being run (the S-284 rule)
//   TS='shocktrap:0.4'                       multiplies a trap's base damage (every level and specialty)
//   STUN='0.5'                               multiplies the Shock Trap's zapStun
//   PATCH=file.json                          tower number overrides {tower:{cost,up,levels:[..],spec:{a:{cost,stats},b:{..}}}}
//   LIMITS='{"spike":1}'                     field limits
//   NOAIR=1                                  fliers are taken out of the waves
//   LEAP='emberhound'                       these creatures leap road traps (the Eel Strike rule, leapsTraps)
//   H4='0.06,0.09,0.12,0.13'                 the level's four health numbers (Easy, Normal, Hard, Expert)
import * as fs from 'fs';
export function applyPatch(L1: any, S: any, levelId: string) {
  if (process.env.PATCH) {
    const P = JSON.parse(fs.readFileSync(process.env.PATCH, 'utf8'));
    for (const [t, d] of Object.entries<any>(P)) {
      const D = L1.DEFENDERS[t];
      if (d.cost != null) D.cost = d.cost;
      if (d.up) D.up = d.up;
      (d.levels || []).forEach((lv: any, i: number) => Object.assign(D.levels[i], lv));
      for (const k of ['a', 'b']) if (d.spec?.[k]) { if (d.spec[k].cost != null) D.spec[k].cost = d.spec[k].cost; Object.assign(D.spec[k].stats, d.spec[k].stats || {}); }
    }
  }
  for (const kv of (process.env.TS || '').split(',').filter(Boolean)) { const [t, m] = kv.split(':'); const D = L1.DEFENDERS[t]; for (const st of [...D.levels, D.spec.a.stats, D.spec.b.stats]) st.dps = +(st.dps * Number(m)).toFixed(1); }
  if (process.env.STUN) { const D = L1.DEFENDERS.shocktrap; for (const st of [...D.levels, D.spec.a.stats, D.spec.b.stats]) st.zapStun = +(st.zapStun * Number(process.env.STUN)).toFixed(2); }
  if (process.env.TPOW) L1.LEVELS[levelId].trapPower = Object.fromEntries(process.env.TPOW.split(',').map((kv) => { const [t, m] = kv.split(':'); return [t, Number(m)]; }));
  for (const c of (process.env.LEAP || '').split(',').filter(Boolean)) L1.CREATURES[c].leapsTraps = true;
  if (process.env.H4) { const [e, n, h, x] = process.env.H4.split(',').map(Number); L1.LEVELS[levelId].balance = { easy: e, normal: n, hard: h, expert: x }; }
  if (process.env.NOAIR) for (const lv of Object.values<any>(L1.LEVELS)) for (const ws of [lv.waves, ...Object.values<any>(lv.wavesByDifficulty || {})]) for (const w of ws || []) w.groups = w.groups.filter((g: any) => !L1.CREATURES[g.type]?.flying);
  if (process.env.LIMITS) Object.assign(S.DEFENDER_FIELD_LIMITS, JSON.parse(process.env.LIMITS));
}
