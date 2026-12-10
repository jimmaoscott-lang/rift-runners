# python3 tune.py WAVES DIFF TARGET START  -> bisects the W3-L6 health scale to the target mix score (TOL 0.06)
import subprocess, json, sys, os
waves, diff, target, start = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
def sc(h):
    out = subprocess.run(['/home/claude/tests/node_modules/.bin/tsx', 'score8.mts', 'w3-l6', diff, str(h), waves], capture_output=True, text=True, env=os.environ).stdout.strip().splitlines()[-1]
    return json.loads(out)
tries = []; lo, hi = start * 0.4, start * 2.2
h = start; best = None
for i in range(8):
    r = sc(round(h, 3)); tries.append(r)
    if best is None or abs(r['s'] - target) < abs(best['s'] - target): best = r
    if abs(r['s'] - target) <= 0.06: break
    if r['s'] < target: hi = h   # too hard: lower health
    else: lo = h
    h = (lo + hi) / 2
print(json.dumps({'diff': diff, 'target': target, 'pick': best, 'tries': [(t['bal'], t['s']) for t in tries]}))
