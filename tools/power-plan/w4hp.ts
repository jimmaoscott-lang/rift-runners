import { LEVELS, DIFFICULTIES, CREATURES, getLevelWaves } from './scratch/src/data/level1';
const out: any = {};
for (const id of ['w4-l1','w4-l2','w4-l3','w4-l4','w4-l5']) { const L: any = (LEVELS as any)[id]; out[id] = {};
  for (const diff of ['easy','normal','hard','expert']) { const dc: any = (DIFFICULTIES as any)[diff]; let t = 0;
    const ws = getLevelWaves(L, diff as any); ws.forEach((wv: any, i: number) => { const fb = i === ws.length-1 ? L.finalBoost : 1;
      for (const g of wv.groups) { const c: any = (CREATURES as any)[g.type]; const n = c.isBoss ? g.count : Math.max(1, Math.round(g.count*dc.countMult));
        t += n * c.hp * (wv.hp||1) * fb * dc.hpMult; } }); out[id][diff] = Math.round(t); } }
console.log(JSON.stringify(out));
