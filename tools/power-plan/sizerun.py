import subprocess, json, os, sys, concurrent.futures as cf
TOW = 'archer,ember,tesla,rail,acid,spike,flak,flame,harpoon,laser,mortar,fog'
STREAMS = [('reefcrab', 12, 1.2), ('tiderunner', 16, 0.6), ('deeplurker', 6, 3.0), ('mirrorcrab', 12, 1.2),
           ('gullswarm', 20, 0.5), ('stormhawk', 12, 1.0), ('icegargoyle', 8, 1.5), ('jellydrifter', 10, 1.2)]
MAPS = ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4', 'w4-l5']
OUT = os.environ.get('OUT', 'size_base.jsonl')
def run(j):
    l, (c, n, g) = j
    r = subprocess.run(['node_modules/.bin/tsx', 'size.ts', l, c, str(n), str(g), TOW], capture_output=True, text=True, env={**os.environ, 'FIX': 'D', 'K': '1'})
    return r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]
jobs = [(l, s) for l in MAPS for s in STREAMS]
with cf.ThreadPoolExecutor(4) as ex, open(OUT, 'w') as f:
    for o in ex.map(run, jobs): f.write(o + '\n'); f.flush()
print('done')
