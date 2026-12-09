#!/usr/bin/env python3
"""Power Plan step 5 (Dec 9, 2026): write the World 1 to 3 health retune into level1.ts (scratch copy only).

Usage: health_patch.py ROOT HEALTH_JSON
HEALTH_JSON maps level id to {easy, normal, hard, expert}. Every level from W1-L1 to W3-L6 has exactly one
balance line in its own block since S-139. Fails loudly if an anchor is missing.
"""
import json, re, sys
root, hj = sys.argv[1], sys.argv[2]
H = json.load(open(hj))
p = f'{root}/src/data/level1.ts'; s = open(p).read()
def f(x): return f'{x:.2f}' if round(x, 2) == x else f'{x:g}'
def lit(v): return f"balance: {{ easy: {f(v['easy'])}, normal: {f(v['normal'])}, hard: {f(v['hard'])}, expert: {f(v['expert'])} }}"
for lv, v in H.items():
    m = list(re.finditer(rf"\n  id: '{lv}',", s)); assert len(m) == 1, lv
    i = m[0].start()
    start = s.rfind('\nexport const ', 0, i); end = s.find('\nexport const ', i)
    block = s[start:end]
    bm = re.findall(r"  balance: \{[^}]*\},", block); assert len(bm) == 1, (lv, bm)
    s = s[:start] + block.replace(bm[0], '  ' + lit(v) + ',') + s[end:]
open(p, 'w').write(s)
print(f'health written for {len(H)} levels')
