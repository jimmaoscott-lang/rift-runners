import subprocess, os, re, concurrent.futures as cf, json
BAL = {'w4-l1': {'expert': .40, 'hard': .38}, 'w4-l2': {'expert': .37, 'hard': .306}, 'w4-l3': {'expert': .31, 'hard': .316},
       'w4-l4': {'expert': .37, 'hard': .376}, 'w4-l5': {'expert': .30, 'hard': .305}}
NEW = {'w4-l1': 'harpoon', 'w4-l2': 'laser', 'w4-l3': 'mortar', 'w4-l4': 'fog', 'w4-l5': 'net'}
jobs = []
for l, dd in BAL.items():
    for d, b in dd.items():
        for ex in (None, NEW[l], 'rail'):
            jobs.append((l, d, b, ex))
def run(j):
    l, d, b, ex = j; env = {**os.environ, 'V': '1'}
    if ex: env['EXCLUDE'] = ex
    r = subprocess.run(['node_modules/.bin/tsx', 'w4x.ts', l, d, str(b), '101,202'], capture_output=True, text=True, env=env)
    return j, r.stdout.strip()
res = []
with cf.ThreadPoolExecutor(2) as ex:
    for j, out in ex.map(run, jobs):
        print(j, '\n', out, flush=True); res.append((j, out))
json.dump(res, open('alarm_out.json', 'w'))
