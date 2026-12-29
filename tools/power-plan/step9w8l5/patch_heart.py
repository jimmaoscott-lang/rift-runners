#!/usr/bin/env python3
"""patch_heart.py ROOT: Lab-only scratch patch for the W8-L5 brief (Dec 28, 2026, Claude). Stage 2 writes the real code.
The Heart's call: under each share of its health in HEART_AT (default 0.66,0.33) one Rift Champion (HEART_N per side, default 1)
steps out of each side rift (roads 0 and 1, west and east), at the start of that road. Fixed Dec 29 (stage 2): every run before that used
roads 1 and 2, the east rift and the PIT, by mistake; HEART_ROADS=1,2 fights the old way. HEART_N=0 turns it off. HEART_CALL names the creature.
Also the Test Plans rows for the new creatures and the Fortress's specialty."""
import sys, pathlib
root = pathlib.Path(sys.argv[1]); p = root / 'src/balance/sim.ts'; s = p.read_text()
if 'HEART_LAB' not in s:
    a = "      } else if (cr.type === 'ironwarden') {"; assert a in s
    s = s.replace(a, """      } else if (cr.type === ('heartrift' as any)) {
        // HEART_LAB (W8-L5 brief, Lab only)
        const env = (globalThis as any).process.env;
        const at = String(env.HEART_AT || '0.66,0.33').split(',').map(Number); const n = Number(env.HEART_N ?? 1);
        const k = cr.summonsUsed;
        if (k < at.length && cr.hp / Math.max(1, cr.maxHp) < at[k]) {
          cr.summonsUsed += 1;
          for (const r of String(env.HEART_ROADS || '0,1').split(',').map(Number)) for (let j = 0; j < n; j++) this.spawnCreature((env.HEART_CALL || 'riftchampion') as any, 1, 0, (j - (n - 1) / 2) * 22, false, r);
        }
""" + a, 1); p.write_text(s)
f = root / 'src/balance/testPlans.ts'; t = f.read_text()
if 'riftchampion' not in t:
    a = "  gloommoth: ['nova', 'chrono', 'mortar'],\n"; assert a in t
    t = t.replace(a, a + "  riftchampion: ['gammaray', 'arclance', 'nova'],\n  heartrift: ['fortress', 'phasesniper', 'arclance'],\n")
    b = "  nova: 'a',\n"; assert b in t
    t = t.replace(b, b + "  fortress: 'b',\n"); f.write_text(t)
print('patched')
