"""Fix round 2 candidate patch for a scratch copy of Studio 989a9fa.
Env: RAILPHYS=1 (rail damage takes physResist under Power Plan rules), FLAME=0.8, NOVA=1.25, W8L2=1 (extra wave cut)."""
import os, re, sys
root = sys.argv[1]
def sub(path, old, new, count=1):
    p = os.path.join(root, path); s = open(p).read()
    assert old in s, (path, old[:60]); s = s.replace(old, new, count); open(p, 'w').write(s)
if os.environ.get('RAILPHYS', '1') == '1':
    sub('src/balance/sim.ts', "} else if (dType === 'physical' && this.powerPlanRules) {",
        "} else if ((dType === 'physical' || dType === 'rail') && this.powerPlanRules) {")
    sub('src/balance/bot.ts', ": dType === 'physical' && activePowerPlanCtx",
        ": (dType === 'physical' || dType === 'rail') && activePowerPlanCtx")
def scale_tower(tid, f, keys=('dmg', 'burnDps')):
    p = os.path.join(root, 'src/balance/planned/plannedDefs.ts'); s = open(p).read()
    i = s.index(f'"{tid}": {{'); j = s.index('\n  },\n  "', i + 5) if '\n  },\n  "' in s[i+5:] else len(s)
    block = s[i:j]
    for k in keys:
        block = re.sub(rf'"{k}": ([0-9.]+)', lambda m: f'"{k}": {round(float(m.group(1))*f, 1)}', block)
    s = s[:i] + block + s[j:]; open(p, 'w').write(s)
for env, tid in (('FLAME', 'flame'), ('NOVA', 'nova'), ('HARPOON', 'harpoon'), ('SPIRE', 'photonspire'), ('STARFALL', 'starfall')):
    f = float(os.environ.get(env, '1'))
    if f != 1: scale_tower(tid, f)
if os.environ.get('W8L2'):
    a, b = os.environ['W8L2'].split(',')
    sub('src/balance/planned/plannedLevels.ts', "'w8-l2': { riftwraith: 0.5, vaultdrake: 0.5, nullswarm: 0.5 },",
        f"'w8-l2': {{ riftwraith: {a}, vaultdrake: {b}, nullswarm: 0.5 }},")
print('patched', root)
