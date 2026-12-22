// dump_waves.mts OUT.json: the locked Power Plan's W7-L1 waves as a waves file (for mkwaves.py). Lab only.
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const PL: any = await import(`${root}/src/balance/planned/plannedLevels.ts`);
const P = PL.PLANNED_LEVELS['w7-l1'];
fs.writeFileSync(process.argv[2], JSON.stringify({ waves: P.waves, balance: P.balance, start: P.startCrystals }, null, 1));
