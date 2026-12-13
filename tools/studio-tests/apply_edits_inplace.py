"""Applies every *.edits.txt of studio-code folders, in the order given, to files in a Studio copy (in place).
Usage: python3 -I apply_edits_inplace.py STUDIO_COPY FOLDER [FOLDER ...]. Stops if a FIND is not found exactly once."""
import os, re, sys
root = sys.argv[1]
for folder in sys.argv[2:]:
    for f in sorted(os.listdir(folder)):
        if not f.endswith('.edits.txt'): continue
        t = open(os.path.join(folder, f), encoding='utf-8').read()
        rel = re.match(r'EDITS FOR (\S+)', t).group(1)
        blocks = re.findall(r'----- FIND this exact text[^\n]*\n(.*?)\n----- REPLACE it with this exact text -----\n(.*?)\n----- END(?: EDIT)? -----', t, re.S)
        p = os.path.join(root, rel)
        s = open(p, encoding='utf-8').read()
        for fi, rp in blocks:
            assert s.count(fi) == 1, (folder, f, fi[:80]); s = s.replace(fi, rp)
        open(p, 'w', encoding='utf-8').write(s)
        print('applied', folder, rel, len(blocks))
