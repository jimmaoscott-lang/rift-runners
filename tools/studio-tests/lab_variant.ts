// Headless Balance Lab what-if runner (Claude, Nov 28). Uses the Studio's own sim and bot.
// Setup: copy the Studio repo to /home/claude/tests/scratch (no .git), npm install --legacy-peer-deps,
// copy this file to /home/claude/tests/, then from scratch run:
//   npx tsx ../lab_variant.ts LEVELS 'CINDER_IMP_PATCH_JSON' COUNT_MULT BALANCE START_CRYSTALS
// Example: npx tsx ../lab_variant.ts w2-l4,w2-l5 '{"slowResist":0.5,"fireResist":null}' 1 0.25 440
// null in the patch deletes a field. BALANCE sets every difficulty (World 3 levels untouched).
// About 70 seconds per level on 2 CPUs. Output matches the in-game Lab's Copy results text.
import { CREATURES, LEVELS } from './scratch/src/data/level1';
import { runBalanceLab } from './scratch/src/balance/labRunner';
import { formatLabResultsPlainText } from './scratch/src/balance/labTypes';
const ids = (process.argv[2] || 'w2-l1').split(',') as any;
const patch = JSON.parse(process.argv[3] || '{}');
const countMult = Number(process.argv[4] || 1);
const bal = process.argv[5] ? Number(process.argv[5]) : null;
const sc = process.argv[6] ? Number(process.argv[6]) : null;
Object.assign(CREATURES.cinderimp, patch);
for (const k of Object.keys(CREATURES.cinderimp)) if ((CREATURES.cinderimp as any)[k] === null) delete (CREATURES.cinderimp as any)[k];
if (bal !== null) for (const id of ids) if (!id.startsWith('w3')) (LEVELS as any)[id].balance = { easy: bal, normal: bal, hard: bal, expert: bal };
if (sc !== null) for (const id of ids) (LEVELS as any)[id].startCrystals = sc;
if (countMult !== 1) for (const id of Object.keys(LEVELS)) for (const w of (LEVELS as any)[id].waves) for (const g of w.groups) if (g.type === 'cinderimp') g.count = Math.max(1, Math.round(g.count * countMult));
console.log('PATCH', JSON.stringify(CREATURES.cinderimp), 'countMult', countMult, 'balance', bal, 'startCrystals', sc);
const out = runBalanceLab({ runId: 1, levelIds: ids });
console.log(formatLabResultsPlainText(ids, out.resultsByLevel, out.targets));
