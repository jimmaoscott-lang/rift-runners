"""Lists the clips W5-L3 needs that the Studio does not have, and writes their sound spellings.
Run from the repo root with RR_STUDIO set:  python3 -I tools/studio-tests/w5l3/w5l3_clips.py
Needs pip install cmudict. Writes docs/drafts/w5l3-word-ipa.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(ROOT, 'tools', 'battle-orders'))
import cmudict
import w3l4_list as L4
import w5l1_list as L1
import w5l3_list as L2
STUDIO = os.environ['RR_STUDIO']
man = json.load(open(os.path.join(STUDIO, 'public/assets/audio/words/manifest.json')))['en']
cmu = cmudict.dict()
real, runes = L2.rows()
level = []
for e in real + runes:
    for w in [e['w'], *e['options']]:
        if w not in man and w not in level: level.append(w)
# Orders and scout reports are read from the director's files (they reach the Studio after the clips).
import w5l3_orders as O
doc = open(os.path.join(ROOT, 'docs', 'W5-L3-ORDERS.md'), encoding='utf-8').read()
part = doc.split('## Scout reports')[1].split('<!-- end check -->')[0]
texts = [t for _, t, _, _ in O.orders()] + [re.sub(r'^> (Wave \d\. )?', '', l) for l in part.split('\n') if l.startswith('> ')]
words = [w for t in texts for w in re.findall(r"[a-z']+", t.lower())]
words += [w for _, _, k, o in O.orders() for w in [k, *o]]
words += ['imp', 'drake', 'knight', 'shade', 'mite', 'slug']
words += ['store', 'star', 'board', 'bard', 'wash', 'cash']  # voice fit words
extra = sorted({w for w in words if w not in man and w not in level})
RC = {'oar': 'ɔɹ', 'ore': 'ɔɹ', 'ar': 'ɑɹ'}
def rc_ipa(w):
    for k, v in RC.items(): w = w.replace(k, v)
    return ''.join(p if p in RC.values() else L1.rc_ipa(p) for p in re.split('(ɔɹ|ɑɹ)', w) if p)
# Spellings the dictionary gets wrong for this use.
FIX = {'read': 'ɹiːd', 'chire': 'tʃaɪɹ', 'bire': 'baɪɹ', 'squish': 'skwɪʃ', 'storch': 'stɔɹtʃ', 'heersh': 'hiːɹʃ'}
rune_words = {w for e in runes for w in [e['w'], *e['options']]}
out = {}
for w in level + extra:
    out[w] = FIX.get(w) or (None if w in rune_words and w not in cmu else L4.cmu_ipa(w, cmu)) or rc_ipa(w)
# ee in a made-up word is one long e.
out = {w: v.replace('ɛɛ', 'iː') for w, v in out.items()}
path = os.path.join(ROOT, 'docs', 'drafts', 'w5l3-word-ipa.json')
open(path, 'w', encoding='utf-8').write('{\n' + ',\n'.join('%s: %s' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in out.items()) + '\n}\n')
print('level clips', len(level), 'order and scout words with no clip', len(extra), extra, 'total', len(out))
for k in list(out)[:8] + [w for w in out if w in rune_words][:30]: print(k, out[k], end='; ')
