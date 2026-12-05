import { DEFENDERS } from './scratch/src/data/level1';
import { reachRatio } from './fix';
for (const k of ['archer','ember','tesla','rail','acid','foam','frost']) { const d: any = (DEFENDERS as any)[k];
  const lv = d.levels.map((l: any, i: number) => l.dmg != null ? `L${i+1} ${l.dmg}->${(l.dmg/reachRatio(l.range)).toFixed(1)} (r${l.range})` : '').filter(Boolean).join(', ');
  const sp = ['a','b'].map(s => { const st = d.spec[s].stats; return st.dmg != null ? `${d.spec[s].name} ${st.dmg}->${(st.dmg/reachRatio(st.range)).toFixed(1)} (r${st.range})` : ''; }).filter(Boolean).join(', ');
  console.log(k, '|', lv, '|', sp); }
