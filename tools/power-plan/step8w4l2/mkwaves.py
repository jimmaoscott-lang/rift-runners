# mkwaves.py OUT VARIANT: the planned W4-L2 waves (plannedLevels.ts) with roads, labels and the brief's changes.
import json, sys, re, subprocess
raw = json.loads(subprocess.check_output(['/home/claude/tests/node_modules/.bin/tsx', '-e',
  "import('/home/claude/tests/scratch/src/balance/planned/plannedLevels.ts').then(m=>console.log(JSON.stringify(m.PLANNED_LEVELS['w4-l2'].waves)))"], text=True).strip().splitlines()[-1])
var = sys.argv[2] if len(sys.argv) > 2 else 'v1'
labels = ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']
waves = []
for i, w in enumerate(raw):
    g = [dict(x, path='both') for x in w['groups']]
    waves.append({'hp': w['hp'], 'label': labels[i], 'groups': g})
json.dump({'waves': waves}, open(sys.argv[1], 'w'), indent=1)
FLY = {'gullswarm', 'wyvern', 'stormhawk', 'icegargoyle', 'bat', 'shrieker'}
for i, w in enumerate(waves):
    print(i + 1, w['hp'], ', '.join(f"{x['count']} {x['type']}" for x in w['groups']))
