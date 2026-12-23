"""S-405: a calmer Gamma Ray hit, one glow number a second, and no burst over the spider's chips. Usage: python3 s405_patch.py STUDIO_COPY
With a second argument (a folder) it also writes CanvasBattleEngine.ts.edits.txt there."""
import os, sys
REL = 'src/game/CanvasBattleEngine.ts'
E = [("""      cr.hp -= rounded;
      cr.hitFlash = 0.14;
""", """      cr.hp -= rounded;
      // S-405: the Gamma Ray's own hit does not blink the creature white; the ray and the steady glow show the hit.
      if (hitBy !== 'gammaray') cr.hitFlash = 0.14;
"""), ("""      if (cr.dotAccum >= 6) {
""", """      // S-405: the Gamma Ray's glow shows one number about once a second, so a glowing crowd stays easy to see.
      if (cr.dotAccum >= (hitBy === 'gammaray' ? Math.max(6, (cr.glowDps || 0) * 0.98) : 6)) {
"""), ("""      } else {
        this.spawnExplosion(cr.x, cr.y - 14, 34, cr.type === 'cinderimp' ? 'fire' : 'plasma', {
""", """      } else if (cr.type !== 'crystalspider') {
        // S-405: a Crystal Spider breaks into its clear chips (S-403), so the light burst does not cover them.
        this.spawnExplosion(cr.x, cr.y - 14, 34, cr.type === 'cinderimp' ? 'fire' : 'plasma', {
""")]
p = os.path.join(sys.argv[1], REL); s = open(p, encoding='utf-8').read()
for a, b in E: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
if len(sys.argv) > 2:
  t = f'EDITS FOR {REL}\n{len(E)} edits. Apply them in order. Each FIND text appears exactly once at the time its edit is applied. Change nothing else.\n'
  for i, (a, b) in enumerate(E, 1): t += f'\n===== EDIT {i} of {len(E)} =====\n----- FIND this exact text (appears once) -----\n{a[:-1]}\n----- REPLACE it with this exact text -----\n{b[:-1]}\n----- END EDIT -----\n'
  open(os.path.join(sys.argv[2], 'CanvasBattleEngine.ts.edits.txt'), 'w', encoding='utf-8').write(t)
print('S-405 applied')
