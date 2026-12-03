# usage: python3 rund.py LEVEL FILE  (lines: DIFF|BAL|TAG|PATCHFILE)  runs diag2 two at a time
import sys, subprocess, concurrent.futures as cf, os
lvl, f = sys.argv[1:3]
jobs=[l.strip().split('|') for l in open(f) if l.strip() and not l.startswith('#')]
def run(j):
    d,bal,tag,pf=j
    env=dict(os.environ, TAG=tag, **({'PATCH_FILE':pf} if pf else {}))
    o=subprocess.run(['./node_modules/.bin/tsx','diag2.ts',lvl,d,bal,os.environ.get('SEEDS','101,202,303,404,505,606,707,808')],cwd='/home/claude/tests',env=env,capture_output=True,text=True)
    ls=[x for x in (o.stdout+o.stderr).splitlines() if x.strip()]; return '\n'.join(ls[-9:]) if os.environ.get('V') else (ls[-1] if ls else 'ERR')
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(run,jobs): print(r,flush=True)
