#!/usr/bin/env python3
"""patch_keeper.py ROOT: Lab-only scratch patch for the W7-L5 brief (Dec 24, 2026, Claude). Stage 2 writes the real code.
1. Sees hidden (seesHidden on a tower): that tower alone can aim at a hidden creature anywhere in its reach. It lights
   no ring for the other towers (detects does that). The Phase Sniper uses it.
2. The Vault Keeper's Sand Form: under each share of its health in KPR_AT (default 0.66,0.33) it turns to sand for
   KPR_SAND_S seconds (default 3). While it is sand it follows the Sand Wraith rule: only light or true damage hurts it,
   and an Ion Beam hit makes it solid for the beam's 3 seconds. KPR_SAND_S=0 turns it off.
   KPR_CALL (default 0) also sends that many Vault Drakes out of it at each share (the Escort Call code)."""
import sys, pathlib
root = pathlib.Path(sys.argv[1]); p = root / 'src/balance/sim.ts'; s = p.read_text()
assert 'KEEPER_LAB' not in s
# 1 and 2a: what a tower may aim at
old = """    if (cr.cfg.phase && this.aimingDef && phaseStops(cr.cfg, this.getDefenderDef(this.aimingDef.type)?.damageType, cr.phaseBrokenUntil > this.simClock)) return false;
    // S-204: on Easy a Pirate Wraith is plainly visible (camoEasyVisible), as in the game.
    if ((cr.cfg as any).camoEasyVisible && this.difficulty === 'easy') return true;"""
assert old in s
s = s.replace(old, """    // KEEPER_LAB: a boss in Sand Form counts as sand.
    const sand = cr.cfg.phase || ((cr as any).sandUntil || 0) > this.simClock;
    if (sand && this.aimingDef && phaseStops({ phase: true }, this.getDefenderDef(this.aimingDef.type)?.damageType, cr.phaseBrokenUntil > this.simClock)) return false;
    // S-204: on Easy a Pirate Wraith is plainly visible (camoEasyVisible), as in the game.
    if ((cr.cfg as any).camoEasyVisible && this.difficulty === 'easy') return true;
    if (this.aimingDef && (this.getDefenderDef(this.aimingDef.type) as any)?.seesHidden) return true; // KEEPER_LAB""", 1)
old = """    if (phaseStops(cfg, dType, cr.phaseBrokenUntil > this.simClock)) return;
    // Fix round 3: an Ion Beam hit makes a phase creature solid for a few seconds (Phase Break).
    if (cfg.phase && ownerCfg?.breaksPhase) {"""
assert old in s
s = s.replace(old, """    const sandNow = Boolean(cfg.phase) || ((cr as any).sandUntil || 0) > this.simClock; // KEEPER_LAB
    if (phaseStops({ phase: sandNow }, dType, cr.phaseBrokenUntil > this.simClock)) return;
    // Fix round 3: an Ion Beam hit makes a phase creature solid for a few seconds (Phase Break).
    if (sandNow && ownerCfg?.breaksPhase) {""", 1)
old = "              if (phaseStops(cr.cfg, 'acid', cr.phaseBrokenUntil > this.simClock)) continue; // S-420: no glow on sand"
assert old in s
s = s.replace(old, "              if (phaseStops({ phase: Boolean(cr.cfg.phase) || ((cr as any).sandUntil || 0) > this.simClock }, 'acid', cr.phaseBrokenUntil > this.simClock)) continue; // S-420: no glow on sand", 1)
anchor = "      } else if (cr.type === 'ironwarden') {"
assert anchor in s
s = s.replace(anchor, """      } else if (cr.type === 'vaultkeeper') {
        // KEEPER_LAB (W7-L5 brief, Lab only): Sand Form, and an optional call of Vault Drakes.
        const env = (globalThis as any).process.env;
        const at = String(env.KPR_AT || '0.66,0.33').split(',').map(Number);
        const secs = Number(env.KPR_SAND_S ?? 3), n = Number(env.KPR_CALL || 0);
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed;
        if (k < at.length && frac < at[k]) {
          cr.summonsUsed += 1;
          if (secs > 0) (cr as any).sandUntil = this.simClock + secs;
          for (let j = 0; j < n; j++) this.spawnCreature('vaultdrake', 1, Math.max(0.01, cr.s - 0.02), (j - 0.5) * 22);
        }
""" + anchor, 1)
p.write_text(s); print('patched', p)
