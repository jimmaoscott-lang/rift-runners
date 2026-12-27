// score.mts LEVEL DIFF h1,h2 [WAVES]: tools/difficulty/score.mts on the scratch W8-L4 (setup.mts applied first).
// Winning plans (main number), random plans win, best plan [wins, Anchor left]. LABSEEDS env as there.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
await apply(root, process.argv[5]);
process.env.NEW = root;
await import('../../difficulty/score.mts');
