# mkwaves.py OUT: the planned W4-L4 waves (plannedLevels.ts) with path 'both' and labels.
import json, sys, subprocess
raw = json.loads(subprocess.check_output(['/home/claude/tests/node_modules/.bin/tsx', '-e',
  "import('/home/claude/tests/scratch/src/balance/planned/plannedLevels.ts').then(m=>console.log(JSON.stringify(m.PLANNED_LEVELS['w4-l4'].waves)))"], text=True).strip().splitlines()[-1])
labels = ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']
waves = [{'hp': w['hp'], 'label': labels[i], 'groups': [dict(x, path='both') for x in w['groups']]} for i, w in enumerate(raw)]
json.dump({'waves': waves}, open(sys.argv[1], 'w'), indent=1)
for i, w in enumerate(waves): print(i + 1, w['hp'], ', '.join(f"{x['count']} {x['type']}" for x in w['groups']))
