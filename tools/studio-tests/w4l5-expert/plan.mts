const u = (lv2: number, lv3: number, spec?: string, ws?: number) => { const a: any[] = [{ level: 2, buyBeforeWave: lv2 }, { level: 3, buyBeforeWave: lv3 }]; if (spec) a.push({ spec, buyBeforeWave: ws }); return a; };
const W = Number(process.env.LATE || 7);
export const PLAN: any[] = [
  { type: 'harpoon', position: { u: 0.1875, v: 0.4812 }, buyBeforeWave: 1, upgrades: u(4, 5, 'b', 6) },
  { type: 'harpoon', position: { u: 0.3619, v: 0.469 }, buyBeforeWave: 1, upgrades: u(3, 4, 'b', 5) },
  { type: 'laser', position: { u: 0.8067, v: 0.514 }, buyBeforeWave: 1, upgrades: u(5, 6, 'b', 7) },
  { type: 'harpoon', position: { u: 0.6359, v: 0.5298 }, buyBeforeWave: 1, upgrades: u(3, 4, 'b', 5) },
  { type: 'harpoon', position: { u: 0.7272, v: 0.508 }, buyBeforeWave: 1, upgrades: u(4, 5, 'b', 6) },
  { type: 'lens', position: { u: 0.8067, v: 0.4022 }, buyBeforeWave: 1, upgrades: u(6, 7) },
  { type: 'laser', position: { u: 0.2747, v: 0.4447 }, buyBeforeWave: 2, upgrades: u(5, 6, 'b', 7) },
  { type: 'frost', position: { u: 0.2747, v: 0.3414 }, buyBeforeWave: W, upgrades: [] },
  { type: 'frost', position: { u: Number(process.env.FU || 0.70), v: Number(process.env.FV || 0.40) }, buyBeforeWave: W, upgrades: [] },
  { type: 'mortar', position: { u: Number(process.env.MU || 0.5), v: Number(process.env.MV || 0.36) }, buyBeforeWave: W + 1, upgrades: [] },
];
