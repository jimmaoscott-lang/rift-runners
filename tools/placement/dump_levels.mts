// Dumps every built level's placement geometry (roads, rifts, Anchor, Warden, no-build shapes) to JSON.
// Usage (from the Studio folder): node_modules/.bin/tsx <this file (.mts)> OUT.json
import { writeFileSync } from 'node:fs';
const ST = process.env.STUDIO || process.cwd();
const L: any = await import(ST + '/src/data/level1.ts');
const P: any = await import(ST + '/src/data/placement.ts');
const S = await import('node:fs').then((fs) => fs.readFileSync(ST + '/src/game/sprites.ts', 'utf8'));
const urls: Record<string, string> = {};
for (const m of S.matchAll(/^\s*'?([\w-]+)'?: '(\/src\/assets\/images\/map_[^']+)'/gm)) urls[m[1]] = m[2];
const out: any = {};
const all: any = { placement: P.BASIC_TRAINING_LEVEL, ...L.LEVELS };
for (const id of Object.keys(all)) {
  const l = all[id];
  if (l.comingSoon || !l.freePlacement) continue;
  out[id] = { id, world: l.worldId, name: l.name, map: urls[id] || (id === 'w4-l4' ? urls['w4-l3'] : null),
    paths: [l.pathUv, ...(l.extraPathsUv || [])], river: l.riverUv, rifts: [l.riftUv, ...((l.extraPathsUv || []).map((p: any, k: number) => (l.extraRiftsUv || [])[k] || p[0]))],
    camp: l.campUv, warden: l.wardenUv, zones: l.noBuildZones || [], polys: l.noBuildPolys || [] };
}
writeFileSync(process.argv[2], JSON.stringify(out));
console.log(Object.keys(out).length, 'levels:', Object.keys(out).join(' '));
