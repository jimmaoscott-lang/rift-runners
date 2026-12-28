// wrap.mts TOOL ARGS...: runs a trap-retune tool (groundhold, search, run) on the scratch W8-L5 (setup.mts applied first
// with WAVES, default ./waves_draft.json; env MAP as for every tool here). TOOL may also be a path to another tool that
// reads the level from ROOT, for example ../../difficulty/headroom/headroom.mts. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l5/scratch';
await apply(root, process.env.WAVES || './waves_draft.json');
const [tool, ...rest] = process.argv.slice(2);
process.argv = [process.argv[0], tool, ...rest];
await import(tool.includes('/') ? new URL(tool, import.meta.url).href : `../trap-retune/${tool}.mts`);
