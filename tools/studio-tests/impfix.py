# impfix.py COUNT DELAY bal1,bal2 -> variant blocks: expert list = main waves with wave 1 imps trimmed
import sys
c, d, bals = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
for b in bals:
    print(f"=== {b} imp{c}@{d}\nconst w=JSON.parse(JSON.stringify(L.waves));const g=w[0].groups.find(x=>x.type==='cinderimp');if(g){{g.count={c};g.delay={d};}}L.wavesByDifficulty=Object.assign({{}},L.wavesByDifficulty||{{}},{{expert:w}});")
