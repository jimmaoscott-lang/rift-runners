#!/bin/bash
# patch_scratch.sh SCRATCH: the two small edits this brief makes to the SCRATCH copy of the Studio (never the Studio itself).
# 1. src/balance/sim.ts: a chain tower with true damage (the Photon Spire) aims and jumps at every creature. As built, any
#    chain that is not laser light skips what a zap cannot hurt, so the Spire would never touch a Null Swarm.
# 3. src/balance/sim.ts: the Gamma Ray's glow is multiplied by the level's trapPower row 'gammaray' (and by env GAMMAPOW, for
#    what-if runs), the way the 'chrono' row already works. Null Field sets it to 0.5.
# 4. src/balance/sim.ts, a what-if that the brief did NOT keep: a creature with glowProof takes no ray and no glow.
# 2. src/balance/testPlans.ts: Intel lines for the two new creatures, and the Spire's best specialty for the fixed plans.
S=$1
python3 - "$S" <<'P'
import sys,re
s=sys.argv[1]
f=s+'/src/balance/sim.ts'; t=open(f).read()
old="const cannot = this.getDefenderDef(def.type)?.damageType === 'laser' ? laserCannotHurt : zapCannotHurt;"
new="const chainDt = this.getDefenderDef(def.type)?.damageType; const cannot = chainDt === 'true' ? ((_c: any) => false) : chainDt === 'laser' ? laserCannotHurt : zapCannotHurt;"
assert t.count(old)==1 or new in t
open(f,'w').write(t.replace(old,new))
f=s+'/src/balance/sim.ts'; t=open(f).read()
c="this.damageCreature(cr, (cr.glowDps || 0) * dt, { damageType: 'true', isDot: true, source: cr.glowOwner });"
if c in t:
    t=t.replace(c,"this.damageCreature(cr, (cr.glowDps || 0) * trapPowerFor(this.level, 'gammaray') * Number(process.env.GAMMAPOW || 1) * dt, { damageType: 'true', isDot: true, source: cr.glowOwner });")
    a="                (Boolean(st.glowDps) || !this.isCreatureFlying(cr)) &&\n"; assert t.count(a)==1
    t=t.replace(a,a+"                !(st.glowDps && (cr.cfg as any).glowProof) &&\n")
    b="              if (phaseStops({ phase: this.isSand(cr) }, 'acid', cr.phaseBrokenUntil > this.simClock)) continue; // S-420: no glow on sand\n"; assert t.count(b)==1
    t=t.replace(b,b+"              if ((cr.cfg as any).glowProof) continue; // W8-L2 what-if: a glow-proof creature takes no ray and no glow\n")
    open(f,'w').write(t)
f=s+'/src/balance/testPlans.ts'; t=open(f).read()
if 'nullswarm' not in t:
    a="  voidhulk: ['photon', 'phasesniper', 'ion'],\n"; assert a in t
    t=t.replace(a,a+"  nullswarm: ['photonspire', 'prism', 'chrono'],\n  mirrorknight: ['photonspire', 'arclance', 'phasesniper'],\n")
    b="  photon: 'a',\n"; assert b in t
    t=t.replace(b,b+"  photonspire: 'a',\n")
    open(f,'w').write(t)
print('patched')
P
