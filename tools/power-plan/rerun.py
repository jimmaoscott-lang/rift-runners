# Power Plan step 2, World 4 rerun (Dec 5, Opus): fix D, Overcharge armor pierce, Grounding Nets, planned towers sized once.
# Tunes all 20 cells to the ramp, then the leave-one-out alarm on Hard and Expert: no newest tower, no Rails, no Flamethrower.
import subprocess, os, re, json, math, concurrent.futures as cf
OUT = os.environ.get('OUT', 'rerun_w4.json')
START = {'w4-l1': {'expert': .316, 'hard': .292, 'normal': .46, 'easy': .28},
         'w4-l2': {'expert': .301, 'hard': .321, 'normal': .35, 'easy': .19},
         'w4-l3': {'expert': .277, 'hard': .316, 'normal': .38, 'easy': .27},
         'w4-l4': {'expert': .301, 'hard': .289, 'normal': .41, 'easy': .30},
         'w4-l5': {'expert': .267, 'hard': .235, 'normal': .29, 'easy': .24}}
if os.environ.get('CELLS'):
    START = {}
    for c in os.environ['CELLS'].split():
        l, d, b = c.split(':'); START.setdefault(l, {})[d] = float(b)
NEW = {'w4-l1': 'harpoon', 'w4-l2': 'laser', 'w4-l3': 'mortar', 'w4-l4': 'fog', 'w4-l5': 'net'}
RE = re.compile(r'any (\d+) \| best (\d+)w/(\d+)a \| good (\d+)w/(\d+)a \| lab (\d+)W/(\d+)A \| ramp ([\d.]+)')
def run(l, d, b, ex=None):
    env = {**os.environ, 'V': '1', 'FIX': 'D', 'K': '1'}
    if ex: env['EXCLUDE'] = ex
    r = subprocess.run(['node_modules/.bin/tsx', 'w4x.ts', l, d, f'{b:.3f}', os.environ.get('SEEDS', '101,202')], capture_output=True, text=True, env=env)
    m = RE.search(r.stdout)
    if not m: return None, r.stdout + r.stderr[-300:]
    return dict(zip(['any', 'bw', 'ba', 'gw', 'ga', 'lw', 'la', 'ramp'], map(float, m.groups()))), r.stdout
def sc(v): return v['la'] if v['lw'] >= 90 else min(v['la'], v['lw'] - 40)
def tune(cell):
    l, d = cell; b = START[l][d]; lo = hi = None; hist = []
    for it in range(4):
        v, out = run(l, d, b)
        if v is None: return cell, b, hist, out
        s, t = sc(v), v['ramp']; hist.append((round(b, 3), v['lw'], v['la'], v['any'], t, out))
        if abs(s - t) <= 5 and v['lw'] >= 90: break
        if s > t: lo = (b, s)
        else: hi = (b, s)
        if lo and hi:
            (b1, s1), (b2, s2) = lo, hi; f = (s1 - t) / max(1e-6, s1 - s2)
            b = math.exp(math.log(b1) + f * (math.log(b2) - math.log(b1)))
        elif lo: b *= 1.18 if s - t > 10 else 1.08
        else: b /= 1.3 if t - s > 25 else 1.12
    best = min(hist, key=lambda h: abs((h[2] if h[1] >= 90 else min(h[2], h[1] - 40)) - h[4]))
    return cell, best[0], hist, None
cells = [(l, d) for l in START for d in START[l]]
res = {}
with cf.ThreadPoolExecutor(2) as ex:
    tuned = list(ex.map(tune, cells))
for cell, b, hist, err in tuned:
    print(cell, b, [h[:5] for h in hist], err or '', flush=True)
    h = [x for x in hist if x[0] == b][0]
    res[f'{cell[0]}:{cell[1]}'] = {'bal': b, 'W': h[1], 'A': h[2], 'any': h[3], 'ramp': h[4], 'tune': [x[:5] for x in hist], 'plans': {'all': h[5]}}
jobs = [(c[0], c[1], b, x) for c, b, h, e in tuned if c[1] in ('hard', 'expert') for x in (NEW[c[0]], 'rail', 'flame')]
def alarm(j):
    v, out = run(*j); return j, v, out
with cf.ThreadPoolExecutor(2) as ex:
    for j, v, out in ex.map(alarm, jobs):
        k = f'{j[0]}:{j[1]}'; tag = 'rail' if j[3] == 'rail' else 'flame' if j[3] == 'flame' else 'newest'
        res[k]['no_' + tag] = v and (v['lw'], v['la']); res[k]['plans']['no_' + tag] = out; print(j, v and (v['lw'], v['la']), flush=True)
json.dump(res, open(OUT, 'w'), indent=1)
print('done', OUT)
