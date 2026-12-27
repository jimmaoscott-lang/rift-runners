# ground.py SCRATCH: adds the traced Hydra Pools tower ground to the SCRATCH copy, so the Lab allows the same spots as the game will.
import sys, os
f = sys.argv[1] + '/src/data/buildGround.ts'; t = open(f).read()
rows = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../placement/w8l3/buildGround_w8l3.ts')).read()
if "'w8-l3'" not in t:
    body = rows[rows.index('['):].rstrip().rstrip(',')
    open(f, 'w').write(t.rstrip() + "\n\nBUILD_GROUND['w8-l3'] = " + body + ";\n")
print('ground in', "'w8-l3'" in open(f).read())
