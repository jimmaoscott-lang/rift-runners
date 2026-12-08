#!/usr/bin/env python3
"""Fix round 4 (Dec 8, 2026): write the one World 1 to 3 health retune into level1.ts.

Usage: health_patch.py ROOT HEALTH_JSON   (scratch copy only)
HEALTH_JSON maps level id to {easy, normal, hard, expert}. W3-L5 and W3-L6 get their own balance
objects (before this they shared W3-L3's). Fails loudly if an anchor is missing.
"""
import json, re, sys
root, hj = sys.argv[1], sys.argv[2]
H = json.load(open(hj))
p = f'{root}/src/data/level1.ts'; s = open(p).read()
def fmt(v): return {k: (f'{x:.2f}' if round(x, 2) == x else f'{x:g}') for k, x in v.items()}
def lit(v):
    f = fmt(v); return f"balance: {{ easy: {f['easy']}, normal: {f['normal']}, hard: {f['hard']}, expert: {f['expert']} }}"
for lv, v in H.items():
    if lv in ('w3-l5', 'w3-l6'): continue
    m = list(re.finditer(rf"\n  id: '{lv}',", s)); assert len(m) == 1, lv
    i = m[0].start()
    start = s.rfind('\nexport const ', 0, i); end = s.find('\nexport const ', i)
    block = s[start:end]
    bm = re.findall(r"  balance: \{[^}]*\},", block); assert len(bm) == 1, (lv, bm)
    s = s[:start] + block.replace(bm[0], '  ' + lit(v) + ',') + s[end:]
old = "  balance: W3_LEVEL3.balance,\n  id: 'w3-l5',"
assert s.count(old) == 1
s = s.replace(old, "  // Fix round 4 (Dec 8, 2026): own balance after the Rail cut and the kill cap.\n  " + lit(H['w3-l5']) + ",\n  id: 'w3-l5',")
old = "  ...W3_LEVEL5,\n  id: 'w3-l6',"
assert s.count(old) == 1
s = s.replace(old, "  ...W3_LEVEL5,\n  // Fix round 4 (Dec 8, 2026): own balance after the Rail cut and the kill cap.\n  " + lit(H['w3-l6']) + ",\n  id: 'w3-l6',")
open(p, 'w').write(s)
print(f'health written for {len(H)} levels')
