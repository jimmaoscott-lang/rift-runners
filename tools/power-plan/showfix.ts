import { DEFENDERS } from './scratch/src/data/level1';
import { applyFix } from './fix';
const before = JSON.parse(JSON.stringify(DEFENDERS)); applyFix();
for (const k of Object.keys(DEFENDERS)) { const a: any = before[k], b: any = (DEFENDERS as any)[k]; if (JSON.stringify(a) === JSON.stringify(b)) continue;
  const tot = (d: any, s: string) => d.cost + d.up[0] + d.up[1] + d.spec[s].cost;
  const dm = (d: any, s: string) => (d.spec[s].stats.dmg ?? 0).toFixed(1);
  console.log(k.padEnd(8), `full cost A ${tot(a,'a')}->${tot(b,'a')}  B ${tot(a,'b')}->${tot(b,'b')} | spec dmg A ${dm(a,'a')}->${dm(b,'a')} B ${dm(a,'b')}->${dm(b,'b')}`); }
