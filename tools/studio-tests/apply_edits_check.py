"""Applies every *.edits.txt in a studio-code folder to a pristine Studio copy's files (in memory) and compares with a
tested copy. Usage: python3 -I apply_edits_check.py FOLDER BASE_STUDIO TESTED_STUDIO"""
import os, re, sys
folder, base, tested = sys.argv[1:4]
bad = 0
for f in sorted(os.listdir(folder)):
    if not f.endswith('.edits.txt'): continue
    t = open(os.path.join(folder, f), encoding='utf-8').read()
    rel = re.match(r'EDITS FOR (\S+)', t).group(1)
    blocks = re.findall(r'----- FIND this exact text \(it appears once; keep every space\) -----\n(.*?)\n----- REPLACE it with this exact text -----\n(.*?)\n----- END -----', t, re.S)
    s = open(os.path.join(base, rel), encoding='utf-8').read()
    for fi, rp in blocks:
        assert s.count(fi) == 1, (f, fi[:80]); s = s.replace(fi, rp)
    same = s == open(os.path.join(tested, rel), encoding='utf-8').read()
    print(('OK   ' if same else 'DIFF ') + rel + f' ({len(blocks)} edits)'); bad += (not same)
sys.exit(bad)
