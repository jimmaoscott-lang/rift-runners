# Fix round 3 (Dec 7, 2026): W8-L4 experiments for a scratch copy of the Studio (8eddb92).
# Usage: python3 -I w8l4_patch.py STUDIO_ROOT drakes FACTOR    (Prism Drake count on W8-L4 times FACTOR, S-98 style)
#        python3 -I w8l4_patch.py STUDIO_ROOT nova FACTOR      (Nova Bomb damage times FACTOR, every level and specialty)
import sys, re
root, what, f = sys.argv[1], sys.argv[2], float(sys.argv[3])
if what == 'drakes':
    p = f'{root}/src/balance/planned/plannedLevels.ts'
    s = open(p).read()
    old = "  'w8-l3': { riftwraith: 0.5, nullswarm: 0.5 },\n};"
    assert s.count(old) == 1
    s = s.replace(old, f"  'w8-l3': {{ riftwraith: 0.5, nullswarm: 0.5 }},\n  'w8-l4': {{ prismdrake: {f} }},\n}};")
    open(p, 'w').write(s)
elif what == 'nova':
    p = f'{root}/src/balance/planned/plannedDefs.ts'
    s = open(p).read()
    i = s.index('  "nova": {'); j = s.index('  "fortress": {')
    seg = re.sub(r'"dmg": ([0-9.]+)', lambda m: f'"dmg": {round(float(m.group(1)) * f, 1)}', s[i:j])
    open(p, 'w').write(s[:i] + seg + s[j:])
print('w8l4 patch', what, f)
