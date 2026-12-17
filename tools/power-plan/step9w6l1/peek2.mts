import { apply } from './setup.mts';
const L: any = await apply(process.env.ROOT || '/home/claude/tests/scratch');
for (const k of ['archer','tesla','harpoon','laser','rail','flak','rocket','prism','plasma','cryo','drone']) {
  const d = L.DEFENDERS[k]; if (!d) continue; const l = d.levels;
  const f = (s: any) => s ? `${s.dmg}x${s.multi||1}@${s.rate} r${s.range} spl${s.splash||0}` : '';
  console.log(k, d.cost, d.up, d.damageType, d.behavior, '|', f(l[0]), '|', f(l[2]), '| A', d.spec?.a?.name, f(d.spec?.a?.stats), '| B', d.spec?.b?.name, f(d.spec?.b?.stats));
}
