# usage: python3 runv.py LEVEL DIFF FILE  (FILE: blocks separated by lines '=== BAL TAG', JS patch below)
import sys, subprocess, tempfile, concurrent.futures as cf, os
lvl, diff, f = sys.argv[1:4]
jobs=[]; cur=None
for line in open(f):
    if line.startswith('==='):
        _, bal, tag = line.split(None, 2); cur=[bal, tag.strip(), '']; jobs.append(cur)
    elif cur: cur[2]+=line
def run(j):
    bal, tag, patch = j
    pf = tempfile.NamedTemporaryFile('w', delete=False, suffix='.js'); pf.write(patch); pf.close()
    env = dict(os.environ, PATCH_FILE=pf.name, TAG=tag)
    out = subprocess.run(['npx','tsx','../diag2.ts',lvl,diff,bal,os.environ.get('SEEDS','101,202,303,404,505,606')], cwd='/home/claude/tests/scratch', env=env, capture_output=True, text=True)
    lines=[x for x in (out.stdout+out.stderr).splitlines() if x.strip()]
    return '\n'.join(lines[-1:]) if not os.environ.get('V') else '\n'.join(lines)
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(run, jobs): print(r, flush=True)
