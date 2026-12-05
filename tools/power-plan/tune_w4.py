import subprocess, os, re, json, sys, math, concurrent.futures as cf
SEEDS = os.environ.get('SEEDS', '101,202')
def run(lid, diff, bal, exclude=None):
    env = {**os.environ}
    if exclude: env['EXCLUDE'] = exclude
    r = subprocess.run(['node_modules/.bin/tsx', 'w4x.ts', lid, diff, f'{bal:.3f}', SEEDS], capture_output=True, text=True, env=env)
    m = re.search(r'any (\d+) \| best (\d+)w/(\d+)a \| good (\d+)w/(\d+)a \| lab (\d+)W/(\d+)A \| ramp ([\d.]+)', r.stdout)
    if not m: return None, r.stdout + r.stderr[-300:]
    v = dict(zip(['any', 'bw', 'ba', 'gw', 'ga', 'lw', 'la', 'ramp'], map(float, m.groups())))
    return v, r.stdout.strip()
def tune(cell):
    lid, diff, b = cell
    hist = []
    lo, hi = None, None  # lo: too easy balance, hi: too hard
    for it in range(5):
        v, out = run(lid, diff, b)
        if v is None: return (cell, hist, out)
        score = v['la'] if v['lw'] >= 90 else min(v['la'], v['lw'] - 40)
        hist.append((round(b, 3), v['lw'], v['la'], v['any']))
        t = v['ramp']
        if abs(score - t) <= 4 and v['lw'] >= 90: break
        if score > t: lo = (b, score)
        else: hi = (b, score)
        if lo and hi:
            # interpolate in log balance
            (b1, s1), (b2, s2) = lo, hi
            f = (s1 - t) / max(1e-6, s1 - s2)
            b = math.exp(math.log(b1) + f * (math.log(b2) - math.log(b1)))
        elif lo: b *= 1.18 if score - t > 10 else 1.08
        else: b /= 1.25 if t - score > 25 else 1.1
    return (cell, hist, None)
cells = [tuple(c.split(':')[:2]) + (float(c.split(':')[2]),) for c in sys.argv[1:]]
res = {}
with cf.ThreadPoolExecutor(2) as ex:
    for cell, hist, err in ex.map(tune, cells):
        print(cell[0], cell[1], hist, err or '', flush=True)
        res[f'{cell[0]}:{cell[1]}'] = hist
json.dump(res, open(os.environ.get('OUT', 'tune_out.json'), 'w'))
