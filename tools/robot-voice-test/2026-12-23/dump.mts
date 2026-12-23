(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L = await import(process.cwd() + '/src/data/level1.ts') as any;
const fs = await import('node:fs');
const out: any[] = [];
for (const id of L.LEVEL_ORDER) { const lv = L.LEVELS[id]; for (const e of [...lv.realWords, ...lv.runes]) out.push({ level: id, world: lv.worldId, defPattern: lv.vowels?.[0], ...e }); }
fs.writeFileSync(process.env.OUT!, JSON.stringify(out));
console.log(out.length, L.LEVEL_ORDER.join(' '));
console.log(JSON.stringify(out.filter((e) => e.kind === 'rune').slice(0, 3)), JSON.stringify(out.filter((e) => e.kind === 'rune').slice(-2)), JSON.stringify(out[5]));
