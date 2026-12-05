import subprocess, os, re, json, concurrent.futures as cf, sys
RE = re.compile(r'any (\d+) \| best (\d+)w/(\d+)a \| good (\d+)w/(\d+)a \| lab (\d+)W/(\d+)A \| ramp ([\d.]+)')
BASE = {'CAL': 'flak=2.1,mortar=1.8', 'PRICE': 'net=0.88', 'FIX': 'D', 'K': '1', 'V': '1'}
def run(j):
    tag, l, d, b, extra = j
    env = {**os.environ, **BASE, **extra}
    r = subprocess.run(['node_modules/.bin/tsx', 'w4x.ts', l, d, str(b), os.environ.get('SEEDS', '101,202')], capture_output=True, text=True, env=env)
    m = RE.search(r.stdout)
    return j, (m and tuple(map(float, m.groups()))), r.stdout
jobs = json.load(open(sys.argv[1]))
res = []
with cf.ThreadPoolExecutor(2) as ex:
    for j, v, out in ex.map(run, [tuple(x) for x in jobs]):
        print(j[0], j[1], j[2], j[3], v and f'lab {v[5]:.0f}/{v[6]:.0f} best {v[1]:.0f}/{v[2]:.0f} any {v[0]:.0f} ramp {v[7]}', flush=True)
        res.append({'job': j, 'v': v, 'out': out})
json.dump(res, open(sys.argv[2], 'w'), indent=1)
