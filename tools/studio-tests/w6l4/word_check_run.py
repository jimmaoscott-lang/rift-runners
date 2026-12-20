"""Planned-level word check for Storm Gantry (Claude, Dec 20). Reads a Studio word dump (dump_words.ts) taken on a
scratch copy with S-327, puts in every word plan level the way tools/word_plan/build.py does (without writing the
docs), gives W6-L4 the S-327 tap choices with every choice checked as a swap set, then runs word_check.py and prints
the W6-L4 flags.
Run: python3 -I tools/studio-tests/w6l4/word_check_run.py /home/claude/tests/studio_words.json"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
import w6l4_list as L
dump = sys.argv[1]
d = json.load(open(dump, encoding='utf-8'))
plan = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
plv = {lv['id']: lv for lv in plan['levels']}
real, runes = L.rows()
# As tools/word_plan/build.py does: every word plan level replaces the dump's level of the same id.
for lv in plan['levels']:
    d['levels'][lv['id']] = dict(worldId=f"w{lv['world']}", num=0, name=lv['name'], vowels=lv['locks'],
                                 teaches=lv['teaches'], plan=True, world=lv['world'], realWords=lv['realWords'],
                                 runes=lv['runes'], swapSets=lv['swapSets'])
    d['order'].append(lv['id'])
# W6-L4: the plan's rows (syllables, keys) with the S-327 tap choices, and every choice checked as a swap set.
mine = {e['w']: e for e in real + runes}
w3 = d['levels']['w6-l4']
for e in w3['realWords'] + w3['runes']:
    e['options'] = mine[e['w']]['options']
w3['swapSets'] = [dict(w=e['w'], options=e['options']) for e in real + runes]
d['heart'] = plan['heart']
out = os.path.join(os.path.dirname(dump), 'studio_words_w6l4.json')
json.dump(d, open(out, 'w'), indent=1)
r = subprocess.run([sys.executable, '-I', os.path.join(HERE, '..', 'word_check.py'), out], capture_output=True, text=True)
lines = [l for l in r.stdout.splitlines() if ' w6-l4 ' in l]
print('\n'.join(lines))
print(len(lines), 'W6-L4 flags')
