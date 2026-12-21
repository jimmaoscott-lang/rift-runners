#!/usr/bin/env python3
"""patch_overlord.py ROOT: Lab-only scratch patch for the W6-L5 brief (Dec 21, 2026, Claude).
1. The Skyport Overlord's Escort Call: under each share in callAt it launches callCount Escort Gunships beside it
   (the Deep Call code with another creature). Env OVL_CALL_AT (default 0.66,0.33), OVL_CALL_COUNT (2), OVL_CALL_OFF=1.
   OVL_SHIELD_S > 0 also gives every creature within 3.4 range a shield for that many seconds at each call (option B).
2. The Orbital Laser's beam hits as light (damageType laser), so it passes a shield and hurts a zap-proof Storm Mech.
   Other beam towers keep their old damage type. Stage 2 writes the real code."""
import sys, pathlib
root = pathlib.Path(sys.argv[1]); p = root / 'src/balance/sim.ts'; s = p.read_text()
anchor = "      } else if (cr.type === 'ironwarden') {"
assert anchor in s and 'OVERLORD_LAB' not in s
add = """      } else if (cr.type === 'overlord' && !(globalThis as any).process?.env?.OVL_CALL_OFF) {
        // OVERLORD_LAB (W6-L5 brief, Lab only): Escort Call.
        const env = (globalThis as any).process.env;
        const at = String(env.OVL_CALL_AT || '0.66,0.33').split(',').map(Number);
        const n = Number(env.OVL_CALL_COUNT || 2);
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, n);
        if (k < at.length && frac < at[k]) {
          cr.summonsUsed += n;
          for (let j = 0; j < n; j++) this.spawnCreature('gunship', 1, Math.max(0.01, cr.s - 0.02), (j - 0.5) * 22);
          const sh = Number(env.OVL_SHIELD_S || 0);
          if (sh > 0) for (const ally of this.creatures) { if (!ally.alive || ally === cr) continue; if (Math.hypot(ally.x - cr.x, ally.y - cr.y) <= 3.4 * RANGE_UNIT_PX) ally.shieldTimer = Math.max(ally.shieldTimer, sh); }
        }
"""
s = s.replace(anchor, add + anchor, 1)
old = """              this.damageCreature(target, hitDmg, {
                damageType: 'electric',
                armorPierce: this.powerPlanRules && def.type === 'tesla',"""
assert old in s
s = s.replace(old, """              this.damageCreature(target, hitDmg, {
                damageType: def.type === 'orbital' ? 'laser' : 'electric',
                armorPierce: this.powerPlanRules && def.type === 'tesla',""", 1)
p.write_text(s); print('patched', p)
