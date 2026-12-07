# Fix round 3 (Dec 7, 2026): multiply one planned tower's damage (every level and both specialties) on a scratch copy.
# Usage: python3 -I tower_dmg_patch.py STUDIO_ROOT TOWER_ID FACTOR [NEXT_TOWER_ID]
# (NEXT_TOWER_ID: the tower that follows it in plannedDefs.ts, to find the end of its block; default: the next "id".)
import sys, re
root, tid, f = sys.argv[1], sys.argv[2], float(sys.argv[3])
p = f'{root}/src/balance/planned/plannedDefs.ts'
s = open(p).read()
i = s.index(f'  "{tid}": {{')
j = s.index('\n  "', i + 5)
while not re.match(r'\n  "[a-z]+": \{', s[j:j + 30]):
    j = s.index('\n  "', j + 3)
seg = re.sub(r'"(dmg|burnDps)": ([0-9.]+)', lambda m: f'"{m.group(1)}": {round(float(m.group(2)) * f, 1)}', s[i:j])
open(p, 'w').write(s[:i] + seg + s[j:])
print('tower dmg', tid, f)
