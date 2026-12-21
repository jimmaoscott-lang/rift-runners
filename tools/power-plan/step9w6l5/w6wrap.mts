// w6wrap.mts TOOL ARGS...: runs a trap-retune tool (groundhold, search, run) on the scratch W6-L5 (setup.mts applied
// first with WAVES, default ./waves_traced.json; env MAP as for every tool here). Stage 2 (Dec 18, 2026, Opus). Lab only.
// The scratch level copies W5-L5, so it inherits trapPower {spike 0.5, fog 0.5}; set TPOW to try others.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
await apply(root, process.env.WAVES || './waves_traced.json');
const [tool, ...rest] = process.argv.slice(2);
process.argv = [process.argv[0], tool, ...rest];
await import(`../trap-retune/${tool}.mts`);
