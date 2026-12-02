# build variant blocks: python3 mk.py name bal1,bal2 'wavesjs'
import sys
name, bals, waves = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
for b in bals: print(f"=== {b} {name}\nL.countScale={{}};\nL.waves={waves};")
