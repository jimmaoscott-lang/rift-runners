#!/usr/bin/env python3
"""Fix round 4 (Dec 8, 2026): kill crystal cap in the real game (Mr. Scott's Dec 4 economy: kill cap 40 a wave).

Usage: killcap_patch.py ROOT [CAP]   (scratch copy only; CAP default 40)
- sim.ts: export WAVE_KILL_CAP; levels outside Power Plan rules now cap kill crystals per wave too
  (Power Plan rules keep 40 x the world pay multiplier, unchanged).
- CanvasBattleEngine.ts: counts kill crystals per wave, pays at most waveKillCapForWorld(world) a wave, floating text
  shows what was paid (none once the cap is reached).
Fails loudly if an anchor is missing.
"""
import sys
root = sys.argv[1]; cap = int(sys.argv[2]) if len(sys.argv) > 2 else 40
def edit(path, pairs):
    p = f'{root}/{path}'; s = open(p).read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(p, 'w').write(s)
edit('src/balance/sim.ts', [
    ("export const TRAIL_MIN_PROGRESS = 0.25;",
     f"export const TRAIL_MIN_PROGRESS = 0.25;\n// Fix round 4 (Dec 8, 2026): most crystals a wave's kills can pay (Mr. Scott's Dec 4 economy, by world on Dec 8):\n// {cap} in Worlds 1 to 3, then 15% more each world (46, 53, 61, 70, 80 for Worlds 4 to 8).\nexport const WAVE_KILL_CAP = {cap};\nexport function waveKillCapForWorld(worldId: string): number {{\n  const worldNum = Number(String(worldId).replace('w', '')) || 1;\n  return Math.round(WAVE_KILL_CAP * (worldNum <= 3 ? 1 : Math.pow(1.15, worldNum - 3)));\n}}"),
    ("      this.payMult = 1;\n      this.waveKillCap = Infinity;",
     "      this.payMult = 1;\n      this.waveKillCap = waveKillCapForWorld(level.worldId);"),
    ("      const kp = this.powerPlanRules\n        ? Math.max(0, Math.min(cr.shards, this.waveKillCap - this.waveKillCrystals))\n        : cr.shards;",
     "      const kp = Math.max(0, Math.min(cr.shards, this.waveKillCap - this.waveKillCrystals));"),
])
eng = 'src/game/CanvasBattleEngine.ts'
s = open(f'{root}/{eng}').read()
import re
m = re.search(r"import \{([^}]*)\} from '\.\./balance/sim';", s)
assert m, 'engine does not import from ../balance/sim'
edit(eng, [
    (m.group(0), m.group(0).replace('{' + m.group(1) + '}', '{' + m.group(1).rstrip().rstrip(',') + ', waveKillCapForWorld }')),
    ("  private shards = 0;\n", "  private shards = 0;\n  private waveKillCrystals = 0;\n"),
    ("  private startNextWave() {\n    this.wave += 1;\n", "  private startNextWave() {\n    this.wave += 1;\n    this.waveKillCrystals = 0;\n"),
    ("      this.shards += cr.shards;\n      this.crystals += cr.shards;\n",
     "      const killPay = Math.max(0, Math.min(cr.shards, waveKillCapForWorld(this.level.worldId) - this.waveKillCrystals));\n      this.waveKillCrystals += killPay;\n      this.shards += killPay;\n      this.crystals += killPay;\n"),
    ("      this.spawnFloatingText(cr.x, cr.y - 52, `+${cr.shards}`, '#38e0ff', cfg.isBoss ? 1.35 : 0.95);",
     "      if (killPay > 0) this.spawnFloatingText(cr.x, cr.y - 52, `+${killPay}`, '#38e0ff', cfg.isBoss ? 1.35 : 0.95);"),
    # Numbers the kill gauge reads (Mr. Scott, Dec 8: speedometer gauge on the left side).
    ("  shards: number;\n  powers: Record<HeroPowerId, number>;",
     "  shards: number;\n  /** Fix round 4: kill crystals paid so far this wave, and the most a wave's kills can pay (kill gauge). */\n  waveKillCrystals: number;\n  waveKillCap: number;\n  powers: Record<HeroPowerId, number>;"),
    ("      shards: this.shards,\n      powers: { ...this.powers },",
     "      shards: this.shards,\n      waveKillCrystals: this.waveKillCrystals,\n      waveKillCap: waveKillCapForWorld(this.level.worldId),\n      powers: { ...this.powers },"),
])
edit('src/App.tsx', [
    ("    kills: 0,\n    shards: 0,\n    powers: { rally: 0, meteor: 0, freeze: 0 },",
     f"    kills: 0,\n    shards: 0,\n    waveKillCrystals: 0,\n    waveKillCap: {cap},\n    powers: {{ rally: 0, meteor: 0, freeze: 0 }},"),
])
print(f'kill cap {cap} a wave: sim.ts, CanvasBattleEngine.ts and App.tsx patched')
