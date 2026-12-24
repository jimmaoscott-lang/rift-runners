"""W7-L4 clip lists (Claude, Dec 24): docs/drafts/w7l4-{word,choice,card}-ipa.json, and the new keys into docs/word-ipa.json.
A key is listed only when neither sound pack of the Studio has it. S-417 records the word list, S-418 the choice and card lists. Usage: python3 cliplists.py STUDIO_ROOT [--write]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [os.path.dirname(HERE), os.path.join(REPO, 'tools/battle-orders')]
import w7l4_list as W, w7l4_orders as O
ST = sys.argv[1]; have = set()
for d in ('words', 'words2'): have |= set(json.load(open(f'{ST}/public/assets/audio/{d}/manifest.json'))['en'])
c = W.clips(*W.rows(), have)
word = {k: v for k, v in c.items() if v[0] in ('real word', 'made up', 'word part')}
choice = {k: v for k, v in c.items() if k not in word}
cards = set()
def add(t): cards.update(re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower()))
for _, t, k, o in O.orders(): add(t); add(' '.join([k, *o]))
doc = open(f'{REPO}/docs/W7-L4-ORDERS.md', encoding='utf8').read()
for l in doc.split('## Scout reports')[1].split('\n'):
    if l.startswith('> '): add(l[2:])
for l in doc.split('## Intel and tower cards')[1].split('\n'):
    if l.startswith('> '): add(l[2:])
CARD_IPA = {}
p = f'{HERE}/card_ipa.json'
if os.path.exists(p): CARD_IPA = json.load(open(p, encoding='utf8'))
need = sorted(w for w in cards if w not in have and w not in c)
print(len(word), 'word', len(choice), 'choice', len(need), 'card; card words with no IPA:', [w for w in need if w not in CARD_IPA])
print('not needed any more:', [w for w in CARD_IPA if w not in need])
if '--write' in sys.argv:
    ip = json.load(open(f'{REPO}/docs/word-ipa.json', encoding='utf8')); new = {}
    def out(name, note, items):
        d = {'_note': note}
        for k, (g, say, ipa) in items.items():
            d[k] = {'ipa': ipa, **({'say': say} if say else {}), 'kind': g}; new[k] = ipa
        open(f'{REPO}/docs/drafts/w7l4-{name}-ipa.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    out('word', 'S-417: Shifting Sands words, made-up words and twenty word parts. ipa = how it sounds; say = the text to give the voice.', word)
    out('choice', 'S-418: Shifting Sands tap choices and base words. ipa = how it sounds; say = the text to give the voice.', choice)
    out('card', 'S-418: words on the Shifting Sands cards. All real words.', {w: ('real word', None, CARD_IPA[w]) for w in need})
    clash = [(k, ip[k], v) for k, v in new.items() if k in ip and ip[k].replace('ˈ', '') != v.replace('ˈ', '')]; print('already in word-ipa with another sound:', clash)
    s = open(f'{REPO}/docs/word-ipa.json', encoding='utf8').read().rstrip(); assert s.endswith('}')
    add_ = {k: v for k, v in new.items() if k not in ip}
    s = s[:-1].rstrip() + ',\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in add_.items()) + '\n}\n'
    json.loads(s); open(f'{REPO}/docs/word-ipa.json', 'w', encoding='utf8').write(s); print('added to word-ipa', len(add_))
