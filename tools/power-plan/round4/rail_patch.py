#!/usr/bin/env python3
"""Fix round 4 (Dec 7, 2026): multiply the Rail Turret's damage in a scratch Studio copy.

Usage: rail_patch.py ROOT FACTOR [PARTS]
  ROOT    scratch copy of rift-runners-studio (never the real clone)
  FACTOR  e.g. 0.85
  PARTS   which damage numbers to scale, comma list of base1,base2,base3,a,b (default: all five)

Edits DEFENDERS.rail in src/data/level1.ts. The real game and the Lab both read it; the Power Plan
copy (plannedLevels.ts) derives from it with fix D, so one edit reaches Worlds 2 to 8.
Rounds to 0.1. Prints the old and new numbers. Fails loudly if the block is not found.
"""
import re, sys
root, factor = sys.argv[1], float(sys.argv[2])
parts = (sys.argv[3] if len(sys.argv) > 3 else 'base1,base2,base3,a,b').split(',')
path = f'{root}/src/data/level1.ts'
src = open(path).read()
start = src.index("  rail: {\n    id: 'rail',")
end = src.index("\n  gravity: {", start)
block = src[start:end]
def fmt(x):
    s = f'{round(x, 1):.1f}'
    return s[:-2] if s.endswith('.0') else s
lines = block.split('\n')
base_i = 0; spec = None; changed = []
for i, ln in enumerate(lines):
    m = re.match(r"\s*(a|b): \{$", ln)
    if m: spec = m.group(1)
    key = None
    if ln.strip().startswith('{ dmg:') and spec is None:
        base_i += 1; key = f'base{base_i}'
    elif ln.strip().startswith('stats: { dmg:') and spec:
        key = spec
    if key and key in parts:
        mm = re.search(r'dmg: ([0-9.]+)', ln)
        old = float(mm.group(1)); new = old * factor
        lines[i] = ln[:mm.start(1)] + fmt(new) + ln[mm.end(1):]
        changed.append(f'{key} {fmt(old)} -> {fmt(new)}')
assert len(changed) == len(parts), changed
open(path, 'w').write(src[:start] + '\n'.join(lines) + src[end:])
print(f'rail x{factor}: ' + ', '.join(changed))
