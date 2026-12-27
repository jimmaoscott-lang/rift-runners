#!/usr/bin/env python3
"""jamgrid.py OUT PLAN:diff:h ... : each plan on 40 fresh rolls (jamstat on) under each jam setting in JAMS below (None = no
jam). Appends one line a cell to OUT: wins of 40, the Anchor left, the share of all tower time spent stopped, the share while a
Rift Leech is inside reach 8.6 of the tower, and what got through. Env P (processes side by side, default 3), W (waves file),
JAMS (a JSON list that replaces the list below). Expert runs with the 95% reader, the rest with the Lab's reader."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
JAMS = json.loads(os.environ['JAMS']) if os.environ.get('JAMS') else [None, {"range": 5, "every": 3, "seconds": 2.5}, {"range": 4.5, "every": 3, "seconds": 2.5}, {"range": 4.5, "every": 4, "seconds": 2.5},
        {"range": 4.5, "every": 4, "seconds": 2}, {"range": 4.5, "every": 5, "seconds": 2}, {"range": 4.5, "every": 6, "seconds": 2}, {"range": 3.5, "every": 6, "seconds": 2}]
F40 = ','.join(str(3000 + 7 * i) for i in range(40)); out = sys.argv[1]
def cell(a):
    j, (p, d, h) = a; env = dict(os.environ, JAM_JSON=json.dumps(j), JAMSTAT='1', SEEDS=F40)
    if d == 'expert': env['ACC'] = '0.95'
    r = subprocess.run([os.environ['TSX'], 'plan.mts', p, d, h, os.environ.get('W', './waves_draft.json')], env=env, capture_output=True, text=True).stdout
    st = {}; line = None
    for l in r.splitlines():
        if not l.startswith('{'): continue
        x = json.loads(l)
        if 'stoppedShare' in x: st = x
        if 'diff' in x:
            line = 'jam %s | %s %s %s | wins of 40: %s | Anchor left %s | towers stopped %s of all wave time, %s while a leech is near | got through %s' % (
                'none' if j is None else '%s/%s/%s' % (j['range'], j['every'], j['seconds']), os.path.basename(p), d, h, x['wins'].split('/')[0], x['anchorAvg'], st.get('stoppedShare'), st.get('stoppedWhileLeechNear'), dict(list(x['leaksPerRun'].items())[:4]))
    return line or 'NO RESULT %s %s' % (j, p)
cells = [(j, c.split(':')) for c in sys.argv[2:] for j in JAMS]
with ThreadPoolExecutor(int(os.environ.get('P', 3))) as ex:
    for l in ex.map(cell, cells):
        open(out, 'a').write(l + '\n')
