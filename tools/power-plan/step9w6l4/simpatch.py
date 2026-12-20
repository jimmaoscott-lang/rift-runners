# simpatch.py ROOT: adds the Gun Drone's rule to a SCRATCH copy's Lab (src/balance/sim.ts). W6-L4 brief (Dec 20, 2026,
# Claude). A creature with `disables` jams the closest tower (kind 'tower', never a road defender) within jamRange for
# jamSeconds, every jamEvery seconds; a jammed tower is not picked again until it is free. It reuses the Frostfang Wyrm's
# frozenUntil field (S-152B), so a jammed tower does nothing. Never run on the Studio repo. Stage 2 prewrites the real code.
import sys
p = sys.argv[1] + '/src/balance/sim.ts'; s = open(p).read()
if 'W6-L4 brief: Gun Drone' in s: print('already patched'); sys.exit()
mark = "      } else if (cr.type === 'frostwyrm') {"
assert s.count(mark) == 1
add = """      } else if ((cr.cfg as any).disables) {
        // W6-L4 brief: Gun Drone (scratch only).
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          const jc: any = cr.cfg;
          const reach = (jc.jamRange ?? 3.5) * RANGE_UNIT_PX;
          let best: DefenderRuntime | null = null;
          let bestD = Infinity;
          for (const d of this.defenders) {
            if (this.getDefenderDef(d.type)?.kind !== 'tower' || (d.frozenUntil || 0) > this.simClock) continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bestD) { bestD = dd; best = d; }
          }
          if (best) {
            best.frozenUntil = this.simClock + (jc.jamSeconds ?? 2);
            cr.abilityCd = jc.jamEvery ?? 6;
            (this as any).jamCount = ((this as any).jamCount || 0) + 1;
          }
        }
"""
s = s.replace(mark, add + mark)
open(p, 'w').write(s); print('patched')
