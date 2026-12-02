# usage: python3 runvars.py LEVEL DIFF FILE   (FILE lines: BAL|TAG|PATCH js)
import sys, subprocess, tempfile, concurrent.futures as cf, os
lvl, diff, f = sys.argv[1:4]
jobs = [l.rstrip('\n').split('|', 2) for l in open(f) if l.strip() and not l.startswith('#')]
def run(j):
    bal, tag, patch = j
    pf = tempfile.NamedTemporaryFile('w', delete=False, suffix='.js'); pf.write(patch); pf.close()
    env = dict(os.environ, PATCH_FILE=pf.name, TAG=tag)
    out = subprocess.run(['npx', 'tsx', '../wavevar.ts', lvl, diff, bal, os.environ.get('SEEDS','101,202,303,404')] + ([os.environ['SC']] if os.environ.get('SC') else []), cwd='/home/claude/tests/scratch', env=env, capture_output=True, text=True)
    lines = [x for x in (out.stdout + out.stderr).splitlines() if x.strip()]
    return lines[-1] if lines else 'ERR'
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(run, jobs): print(r, flush=True)
