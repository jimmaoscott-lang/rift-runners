# Fix round 3: write new Hard and Expert starting healths into PLANNED_DEFAULT_BALANCE (plannedLevels.ts).
# Usage: python3 -I balance_patch.py STUDIO_ROOT FILE.json      (FILE: {"w5-l1": {"hard": 0.2, "expert": 0.25}, ...})
import json, re, sys
root, f = sys.argv[1], sys.argv[2]
new = json.load(open(f))
p = f'{root}/src/balance/planned/plannedLevels.ts'
s = open(p).read()
s = s.replace("/** Default starting balance scales (W4 from Dec 5 rerun; W5-W8 Hard/Expert updated in S-100). */",
              "/** Default starting balance scales (Hard/Expert for Worlds 4 to 8 from the fix round 3 rerun, S-FR3b). */")
for lid, v in new.items():
    pat = re.compile(r"(  '" + re.escape(lid) + r"': \{ easy: [0-9.]+, normal: [0-9.]+, )hard: [0-9.]+, expert: [0-9.]+ \},")
    s, n = pat.subn(lambda m: f"{m.group(1)}hard: {v['hard']}, expert: {v['expert']} }},", s)
    assert n == 1, lid
open(p, 'w').write(s)
print('balance patch', len(new), 'levels')
