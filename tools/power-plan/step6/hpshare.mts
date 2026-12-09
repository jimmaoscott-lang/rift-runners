import { apply } from './setup.mts';
const L: any = await apply('/home/claude/tests/scratch', process.argv[2]);
const fl = Object.values(L.CREATURES).filter((c: any) => c.flying).map((c: any) => `${c.id}:${c.hp}${c.armor ? ' a' + c.armor : ''} s${c.speed}`);
console.log('fliers:', fl.join(', '));
const lv = L.LEVELS['w3-l5']; let tot = 0, air = 0;
lv.waves.forEach((w: any, i: number) => { let t = 0, a = 0; for (const g of w.groups) { const c = L.CREATURES[g.type]; const h = c.hp * g.count * w.hp; t += h; if (c.flying) a += h; } tot += t; air += a; console.log('wave', i + 1, Math.round(t), 'air', Math.round(100 * a / t) + '%'); });
console.log('total air share', Math.round(100 * air / tot) + '%');
