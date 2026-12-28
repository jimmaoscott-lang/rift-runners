"""apply.py STUDIO: makes the words3 change on a scratch copy (Claude's test tool; AI Studio copies the edit files by hand)."""
import sys, re, os
st = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
for name, path in (('audio.ts.edits.txt', 'src/lib/audio.ts'), ('check-audio.mjs.edits.txt', 'scripts/check-audio.mjs')):
    t = open(f'{st}/{path}').read(); e = open(f'{here}/{name}').read()
    for f, r in re.findall(r'=== FIND\n(.*?)\n=== REPLACE\n(.*?)\n=== END', e, re.S):
        assert t.count(f) == 1, (path, t.count(f), f[:60]); t = t.replace(f, r)
    open(f'{st}/{path}', 'w').write(t); print('edited', path)
