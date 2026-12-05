import subprocess, sys, concurrent.futures as cf, os
# usage: par.py "LEVEL DIFF BAL SEEDS" ...
jobs = sys.argv[1:]
def run(j):
    a = j.split()
    r = subprocess.run(['node_modules/.bin/tsx','w4x.ts',*a], capture_output=True, text=True, env={**os.environ, 'V':'1'})
    return r.stdout.strip() or r.stderr[-400:]
with cf.ThreadPoolExecutor(int(os.environ.get('J','4'))) as ex:
    for out in ex.map(run, jobs): print(out, flush=True)
