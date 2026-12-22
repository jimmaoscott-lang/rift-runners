# Write studio-code edit files for every file changed in the scratch copy since BASE_REF (a git ref in the scratch
# repo), with tools/power-plan/round3/make_edits.py, then the whole change as one patch.
# Usage: python3 -I mkedits_all.py SCRATCH BASE_REF OUT_DIR "COMMIT LABEL" [PATCH_NAME]
import os, shutil, subprocess, sys
scratch, base, out, label = sys.argv[1:5]
pname = sys.argv[5] if len(sys.argv) > 5 else os.path.basename(out.rstrip('/')) + '.patch'
HERE = os.path.dirname(os.path.abspath(__file__))
MK = os.path.normpath(os.path.join(HERE, '..', '..', 'power-plan', 'round3', 'make_edits.py'))
g = lambda *a: subprocess.run(['git', '-C', scratch, *a], capture_output=True, text=True, check=True).stdout
files = [f for f in g('diff', '--name-only', base, '--', 'src').split() if f]
os.makedirs(out, exist_ok=True)
tmp = os.path.join(out, '.base')
for f in files:
    if not subprocess.run(['git', '-C', scratch, 'ls-tree', '--name-only', base, '--', f], capture_output=True, text=True).stdout.strip():
        shutil.copy(os.path.join(scratch, f), out); print('new file, copied whole:', f); continue  # Dec 22: a file the base does not have
    open(tmp, 'w').write(g('show', f'{base}:{f}'))
    name = os.path.basename(f) + '.edits.txt'
    subprocess.run([sys.executable, '-I', MK, tmp, os.path.join(scratch, f), f, label, os.path.join(out, name)], check=True)
os.remove(tmp)
open(os.path.join(out, pname), 'w').write(g('diff', base, '--', 'src'))
print('patch', pname, len(files), 'files')
