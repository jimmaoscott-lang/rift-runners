# Re-alarm at the tuned health (rerun_w4.json) after robot_knows_patch: all towers, no newest, no Rails, no Flamethrower.
import json, os, concurrent.futures as cf, sys
sys.argv = ['x']; os.environ.setdefault('OUT', 'unused.json')
import importlib.util
spec = importlib.util.spec_from_file_location('rr', 'rerun.py')
src = open('rerun.py').read().split('cells = [')[0]; g = {}; exec(src, g)
R = json.load(open(os.environ.get('IN', 'rerun_w4.json'))); OUT = os.environ.get('OUT2', 'realarm_w4.json')
jobs = [(k.split(':')[0], k.split(':')[1], v['bal'], x) for k, v in R.items() if k.split(':')[1] in ('hard', 'expert') for x in (None, g['NEW'][k.split(':')[0]], 'rail', 'flame')]
res = {}
with cf.ThreadPoolExecutor(2) as ex:
    for j, (v, out) in zip(jobs, ex.map(lambda j: g['run'](*j), jobs)):
        k = f'{j[0]}:{j[1]}'; tag = 'all' if j[3] is None else 'rail' if j[3] == 'rail' else 'flame' if j[3] == 'flame' else 'newest'
        res.setdefault(k, {'bal': j[2]})[tag] = v and (v['lw'], v['la'], v['bw'], v['ba'], v['ramp']); res[k]['plan_' + tag] = out
        print(j, v and (v['lw'], v['la'], v['bw'], v['ba']), flush=True)
json.dump(res, open(OUT, 'w'), indent=1); print('done')
