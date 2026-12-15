"""Lists the clips W5-L2 needs that the Studio does not have, and writes their sound spellings.
Run from the repo root with RR_STUDIO set:  python3 -I tools/studio-tests/w5l2/w5l2_clips.py
Needs pip install cmudict. Writes docs/drafts/w5l2-word-ipa.json."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(ROOT, 'tools', 'battle-orders'))
import cmudict
import w3l4_list as L4
import w5l1_list as L1
import w5l2_list as L2
STUDIO = os.environ['RR_STUDIO']
man = json.load(open(os.path.join(STUDIO, 'public/assets/audio/words/manifest.json')))['en']
cmu = cmudict.dict()
real, runes, _ = L2.rows()
level = []
for e in real + runes:
    for w in [e['w'], *e['options']]:
        if w not in man and w not in level: level.append(w)
src = open(os.path.join(STUDIO, 'src/data/battleOrders.ts')).read()
i = src.index('export const W5_L2_BATTLE_ORDERS'); block = src[i:src.index('\n];', i)]
rep = open(os.path.join(STUDIO, 'src/data/scoutReports.ts')).read()
texts = re.findall(r'text: "([^"]*)"', block) + re.findall(r"text: '([^']*)'", rep) + ['What will come first?']
words = [w for t in texts for w in re.findall(r"[a-z']+", t.lower())]
words += [w for m in re.findall(r"(?:key|answer): '([a-z]+)'", block + rep) for w in [m]]
words += [w for a, b in re.findall(r"others: \['([a-z]+)', '([a-z]+)'\]", block + rep) for w in (a, b)]
extra = sorted({w for w in words if w not in man and w not in level})
RC = {'er': 'ɝ', 'ir': 'ɝ', 'ur': 'ɝ'}
def rc_ipa(w):
    for k, v in RC.items(): w = w.replace(k, '|')
    return ''.join('ɝ' if p == '|' else L1.rc_ipa(p) for p in re.split(r'(\|)', w) if p)
# Spellings the dictionary gets wrong for this use.
FIX = {'read': 'ɹiːd', 'her': 'hɝ', 'per': 'pɝ', 'mage': 'meɪdʒ', 'squarm': 'skwɑɹm', 'squim': 'skwɪm', 'nuse': 'nus', 'wharl': 'wɑɹl'}
rune_words = {w for e in runes for w in [e['w'], *e['options']]}
out = {}
for w in level + extra:
    out[w] = FIX.get(w) or (None if w in rune_words and w not in cmu else L4.cmu_ipa(w, cmu)) or rc_ipa(w)
path = os.path.join(ROOT, 'docs', 'drafts', 'w5l2-word-ipa.json')
open(path, 'w', encoding='utf-8').write('{\n' + ',\n'.join('%s: %s' % (json.dumps(k), json.dumps(v, ensure_ascii=False)) for k, v in out.items()) + '\n}\n')
print('level clips', len(level), 'order and scout words with no clip', len(extra), extra, 'total', len(out))
for k in list(out)[:8] + [w for w in out if w in rune_words][:30]: print(k, out[k], end='; ')
