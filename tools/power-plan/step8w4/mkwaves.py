# mkwaves.py OUT [mode]: planned W4-L1 waves with roads. mode two: W1 road 0, W2 road 1, then both; one: all road 0
import json, sys, subprocess
out, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'two')
src = subprocess.run(['/home/claude/tests/node_modules/.bin/tsx', '-e', "import('/home/claude/tests/scratch/src/balance/planned/plannedLevels.ts').then(m=>console.log(JSON.stringify(m.PLANNED_LEVELS['w4-l1'].waves)))"], capture_output=True, text=True).stdout
waves = json.loads(src)
for i, w in enumerate(waves):
    for g in w['groups']:
        g['path'] = 0 if mode == 'one' else (0 if i == 0 else 1 if i == 1 else 'both')
json.dump({'waves': waves}, open(out, 'w'), indent=1)
print(len(waves))
