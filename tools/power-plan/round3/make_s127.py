# Fix round 3 (Dec 7, 2026): builds studio-code/S-127 from the scratch copies.
# Usage: python3 -I make_s127.py ORIGINAL_STUDIO FR3_COPY RESULTS_DIR OUT_DIR
# 1. Writes the tuned starting health for every Hard and Expert cell into FR3_COPY's PLANNED_DEFAULT_BALANCE
#    (from the "tune" lines of the .jsonl files; later files win: fr3.jsonl beats hard/expert/w4).
# 2. Writes S-127.patch (unified diff of the Lab files against ORIGINAL_STUDIO) and healths.json.
import json, re, subprocess, sys, os
orig, fr3, res, out = sys.argv[1:5]
order = ['hard.jsonl', 'expert.jsonl', 'w4.jsonl', 'ion_w8l1_hard.jsonl', 'fr3.jsonl']
tuned = {}
for fn in order:
    p = f'{res}/{fn}'
    if not os.path.exists(p):
        continue
    for l in open(p):
        l = l.strip()
        if l.startswith('{'):
            d = json.loads(l)
            if d['mode'] == 'tune':
                tuned[(d['level'], d['diff'])] = d['scale']
path = f'{fr3}/src/balance/planned/plannedLevels.ts'
s = open(path).read()
for (lv, df), sc in sorted(tuned.items()):
    pat = re.compile(r"(  '%s': \{[^\n]*?\b%s: )([0-9.]+)" % (lv, df))
    s, n = pat.subn(lambda m: m.group(1) + f'{sc:g}', s, count=1)
    assert n == 1, (lv, df)
open(path, 'w').write(s)
os.makedirs(out, exist_ok=True)
json.dump({f'{k[0]}:{k[1]}': v for k, v in sorted(tuned.items())}, open(f'{out}/healths.json', 'w'), indent=1)
files = ['src/balance/sim.ts', 'src/balance/bot.ts', 'src/balance/powerPlanRunner.ts', 'src/components/PowerPlanPanel.tsx',
         'src/balance/planned/plannedDefs.ts', 'src/balance/planned/plannedCreatures.ts', 'src/balance/planned/plannedLevels.ts']
patch = ''
for f in files:
    r = subprocess.run(['diff', '-u', '--label', f'a/{f}', '--label', f'b/{f}', f'{orig}/{f}', f'{fr3}/{f}'], capture_output=True, text=True)
    patch += r.stdout
open(f'{out}/S-127.patch', 'w').write(patch)
print('cells', len(tuned), 'patch lines', patch.count('\n'))
