# Power Plan step 2 range fixes: retune W4 Hard/Expert to the ramp under a fix, then leave-one-out alarm.
import subprocess, os, re, json, sys, math, concurrent.futures as cf
FIX = os.environ['FIX']; K = os.environ.get('K', '1'); OUT = os.environ.get('TAG','') + f'fix_{FIX.replace(",", "")}_{K}.json'
BAL0 = {'w4-l1': {'expert': .40, 'hard': .38}, 'w4-l2': {'expert': .37, 'hard': .306}, 'w4-l3': {'expert': .31, 'hard': .316},
       'w4-l4': {'expert': .37, 'hard': .376}, 'w4-l5': {'expert': .30, 'hard': .305}}
BAL = BAL0
if os.environ.get('CELLS'):
    BAL = {}
    for c in os.environ['CELLS'].split():
        l, d, b = c.split(':'); BAL.setdefault(l, {})[d] = float(b)
NEW = {'w4-l1': 'harpoon', 'w4-l2': 'laser', 'w4-l3': 'mortar', 'w4-l4': 'fog', 'w4-l5': 'net'}
RE = re.compile(r'any (\d+) \| best (\d+)w/(\d+)a \| good (\d+)w/(\d+)a \| lab (\d+)W/(\d+)A \| ramp ([\d.]+)')
def run(l, d, b, ex=None):
    env = {**os.environ, 'V': '1', 'FIX': FIX, 'K': K}
    if ex: env['EXCLUDE'] = ex
    r = subprocess.run(['node_modules/.bin/tsx', 'w4x.ts', l, d, f'{b:.3f}', '101,202'], capture_output=True, text=True, env=env)
    m = RE.search(r.stdout)
    if not m: return None, r.stdout + r.stderr[-300:]
    return dict(zip(['any', 'bw', 'ba', 'gw', 'ga', 'lw', 'la', 'ramp'], map(float, m.groups()))), r.stdout
def tune(cell):
    l, d = cell; b = BAL[l][d]; lo = hi = None; hist = []
    for it in range(4):
        v, out = run(l, d, b)
        if v is None: return cell, b, hist, out
        score = v['la'] if v['lw'] >= 90 else min(v['la'], v['lw'] - 40); t = v['ramp']
        hist.append((round(b, 3), v['lw'], v['la'], out))
        if abs(score - t) <= 5 and v['lw'] >= 90: break
        if score > t: lo = (b, score)
        else: hi = (b, score)
        if lo and hi:
            (b1, s1), (b2, s2) = lo, hi; f = (s1 - t) / max(1e-6, s1 - s2)
            b = math.exp(math.log(b1) + f * (math.log(b2) - math.log(b1)))
        elif lo: b *= 1.18 if score - t > 10 else 1.08
        else: b /= 1.3 if t - score > 25 else 1.12
    # keep the closest tried balance
    best = min(hist, key=lambda h: abs((h[2] if h[1] >= 90 else min(h[2], h[1] - 40)) - v['ramp']))
    return cell, best[0], hist, None
cells = [(l, d) for l in BAL for d in BAL[l]]
res = {}
with cf.ThreadPoolExecutor(2) as ex:
    tuned = list(ex.map(tune, cells))
for cell, b, hist, err in tuned:
    print(cell, b, [(h[0], h[1], h[2]) for h in hist], err or '', flush=True)
    res[f'{cell[0]}:{cell[1]}'] = {'bal': b, 'tune': [(h[0], h[1], h[2]) for h in hist]}
jobs = [(c[0], c[1], b, ex) for c, b, h, e in tuned for ex in ((NEW[c[0]], 'rail') if c[0] in NEW else ('rail',))]
def alarm(j):
    v, out = run(*j); return j, v, out
with cf.ThreadPoolExecutor(2) as ex:
    for j, v, out in ex.map(alarm, jobs):
        key = f'{j[0]}:{j[1]}'; res[key]['no_' + ('rail' if j[3] == 'rail' else 'newest')] = v and (v['lw'], v['la'])
        res[key].setdefault('plans', []).append(out); print(j, v and (v['lw'], v['la']), flush=True)
for c, b, hist, e in tuned:
    res[f'{c[0]}:{c[1]}']['plans'].insert(0, hist[[h[0] for h in hist].index(b)][3])
json.dump(res, open(OUT, 'w'), indent=1)
print('done', OUT)
