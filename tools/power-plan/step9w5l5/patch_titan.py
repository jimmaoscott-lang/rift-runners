# patch_titan.py ROOT: W5-L5 brief (Dec 17, Claude). Scratch only. Adds the Ashfall Titan's Eruption to the scratch
# src/balance/sim.ts: under each share in TITAN_CALL_AT it calls TITAN_CALL_COUNT Fire Elementals beside it (the Leviathan's
# Deep Call code with another creature). Env TITAN_CALL_AT (default "0.66,0.33"), TITAN_CALL_COUNT (default 2),
# TITAN_CALL_OFF=1 turns it off. Stage 2 writes the real code.
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'src/balance/sim.ts'
s = p.read_text()
anchor = "      } else if (cr.type === 'ironwarden') {"
assert s.count(anchor) == 1 and 'ashtitan' not in s.split(anchor)[0][-3000:]
add = """      } else if (cr.type === 'ashtitan' && !process.env.TITAN_CALL_OFF) {
        // W5-L5 brief (scratch): Eruption, the Leviathan's Deep Call with Fire Elementals.
        const at = (process.env.TITAN_CALL_AT || '0.66,0.33').split(',').map(Number);
        const n = Number(process.env.TITAN_CALL_COUNT || 2);
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, n);
        if (k < at.length && frac < at[k]) {
          cr.summonsUsed += n;
          for (let j = 0; j < n; j++) this.spawnCreature('fireelemental', 1, Math.max(0.01, cr.s - 0.02), (j - (n - 1) / 2) * 22);
          const slamR = Number(process.env.TITAN_SLAM_R || 3) * RANGE_UNIT_PX, slamT = Number(process.env.TITAN_SLAM_T || 2);
          for (const d of this.defenders) {
            if (this.getBehavior(d.type) === 'spike') continue;
            if (Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y) <= slamR) d.frozenUntil = Math.max(d.frozenUntil || 0, this.simClock + slamT);
          }
        }
"""
p.write_text(s.replace(anchor, add + anchor))
print('patched')
# Dec 17 (Mr. Scott's answer): the slam also freezes towers (not traps) within TITAN_SLAM_R (default 3) of the Titan for
# TITAN_SLAM_T seconds (default 2). Part of this patch since stage 1b (Dec 17; before it was added by hand).
