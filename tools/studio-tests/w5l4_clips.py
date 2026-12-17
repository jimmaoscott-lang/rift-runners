"""Lists the clips W5-L4 needs that the Studio does not have, and writes their sound spellings.
Run from the repo root with RR_STUDIO set:  python3 -I tools/studio-tests/w5l4_clips.py
Needs pip install cmudict. Writes docs/drafts/w5l4-word-ipa.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools', 'battle-orders'))
import cmudict
import w3l4_list as L4
import w5l1_list as L1
import w5l4_list as L
STUDIO = os.environ['RR_STUDIO']
man = json.load(open(os.path.join(STUDIO, 'public/assets/audio/words/manifest.json')))['en']
cmu = cmudict.dict()
real, runes = L.rows()
level = []
for w in [x for e in real + runes for x in [e['w'], *e['options']]] + [v[4] for v in L.NEW.values() if v[4]]:
    if w not in man and w not in level: level.append(w)
import w5l4_orders as O
doc = open(os.path.join(ROOT, 'docs', 'W5-L4-ORDERS.md'), encoding='utf-8').read()
part = doc.split('## Scout reports')[1].split('<!-- end check -->')[0]
texts = [t for _, t, _, _ in O.orders()] + [re.sub(r'^> (Wave \d\. )?', '', l) for l in part.split('\n') if l.startswith('> ')]
words = [w for t in texts for w in re.findall(r"[a-z']+", t.lower())]
words += [w for _, _, k, o in O.orders() for w in [k, *o]]
words += ['beast', 'hound', 'imp', 'drake', 'knight', 'shade', 'mite', 'dear', 'dare', 'cheer', 'chair', 'share', 'sheer']  # scout and voice fit words
extra = sorted({w for w in words if w not in man and w not in level})
RC = [('air', 'ɛɹ'), ('are', 'ɛɹ'), ('ear', 'ɪɹ'), ('eer', 'ɪɹ'), ('ar', 'ɑɹ')]
def rc_ipa(w):
    for k, v in RC: w = w.replace(k, v)
    return ''.join(p if p in {v for _, v in RC} else L1.rc_ipa(p) for p in re.split('(ɛɹ|ɪɹ|ɑɹ)', w) if p)
FIX = {'read': 'ɹiːd', 'freer': 'fɹɪɹ', 'squeer': 'skwɪɹ', 'squar': 'skwɑɹ', 'meer': 'mɪɹ', 'nur': 'nɝ'}
rune_words = {w for e in runes for w in [e['w'], *e['options']]}
out = {}
for w in level + extra:
    out[w] = FIX.get(w) or (None if w in rune_words and w not in cmu else L4.cmu_ipa(w, cmu)) or rc_ipa(w)
out = {w: v.replace('ɛɛ', 'iː').replace('iːɹ', 'ɪɹ') for w, v in out.items()}  # ear and eer say one sound, /ɪɹ/
path = os.path.join(ROOT, 'docs', 'drafts', 'w5l4-word-ipa.json')
open(path, 'w', encoding='utf-8').write('{\n' + ',\n'.join('%s: %s' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in out.items()) + '\n}\n')
print('level clips', len(level), 'order and scout words with no clip', len(extra), extra, 'total', len(out))
for w in [w for w in out if w in rune_words]: print(w, out[w], end='; ')
