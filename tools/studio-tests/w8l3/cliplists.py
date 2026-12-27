"""W8-L3 clip lists (Claude, Dec 27): docs/drafts/w8l3-{word,choice,card,sentence}-ipa.json, and the new keys into docs/word-ipa.json.
A key is listed only when neither sound pack of the Studio has it. S-481 records the word list, S-482 the other three.
A sentence's key is its words in small letters with no marks (phraseClip in the Studio); "say" is the sentence with its marks.
Usage: python3 cliplists.py STUDIO_ROOT [--write]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [os.path.dirname(HERE), os.path.join(REPO, 'tools/battle-orders')]
import w8l3_list as W, w8l3_orders as O
ST = sys.argv[1]; have = set()
for d in ('words', 'words2'): have |= set(json.load(open(f'{ST}/public/assets/audio/{d}/manifest.json'))['en'])
_, real, runes = W.rows(); c = W.clips(real, runes, have)
word = {k: v for k, v in c.items() if v[0] in ('real word', 'made up', 'word part')}; choice = {k: v for k, v in c.items() if k not in word}
SAY = {'comma': 'a short pause at the comma, then the voice drops at the period', 'question': 'a real question: the voice goes up at the end', 'exclamation': 'a strong feeling, a strong voice', 'quote': 'the words in quotation marks the way that person would say them, then the tag in a plain voice'}
key = lambda t: ' '.join(re.findall('[a-z]+', t.lower())); sent = {}
for _, mark, _, t, o in O.SENTENCES:
    for x in [t, *o]: sent[key(x)] = (x, mark)
assert len(sent) == 48
cards = set()
def add(t): cards.update(re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower()))
for r in O.orders(): add(r[1]); add(' '.join([r[2], *r[3]]))
doc = open(f'{REPO}/docs/W8-L3-ORDERS.md', encoding='utf8').read()
for sec in ('## Scout reports', '## Intel and tower cards'):
    for l in doc.split(sec)[1].split('\n## ')[0].split('\n'):
        if l.startswith('> '): add(l[2:])
for x, _ in sent.values(): add(x)
IP = json.load(open(f'{REPO}/docs/word-ipa.json', encoding='utf8')); p = f'{HERE}/card_ipa.json'; CARD = json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
need = sorted(w for w in cards if w not in have and w not in c)
print(len(word), 'word', len(choice), 'choice', len(need), 'card', len(sent), 'sentence; card words with no IPA:', [w for w in need if w not in CARD])
print('not needed any more:', [w for w in CARD if w not in need])
def ipa_of(w): return (c[w][2] if w in c else CARD.get(w) or IP.get(w))
print('sentence words with no IPA:', sorted({w for q in sent for w in q.split() if not ipa_of(w)}))
if '--write' in sys.argv:
    new = {}
    def out(name, note, items):
        d = {'_note': note}
        for k, (g, say, ipa) in items.items(): d[k] = {'ipa': ipa, **({'say': say} if say else {}), 'kind': g}; new[k] = ipa  # check:audio fails a clip whose key is not in docs/word-ipa.json
        open(f'{REPO}/docs/drafts/w8l3-{name}-ipa.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    out('word', 'S-481: Hydra Pools words, made-up words and word parts. ipa = how it sounds; say = the text to give the voice.', word)
    out('choice', 'S-482: Hydra Pools tap choices and bases. All real words. ipa = how it sounds.', choice)
    out('card', 'S-482: words on the Hydra Pools cards. All real words.', {w: ('real word', None, CARD[w]) for w in need})
    out('sentence', 'S-482: whole sentences, one clip each. The key is the clip name (small letters, no marks). say = the sentence with its marks: give the voice this text. mark = what the marks ask of the voice.', {k: (f'sentence, {m}', x, ' '.join(ipa_of(w) for w in k.split())) for k, (x, m) in sent.items()})
    clash = [(k, IP[k], v) for k, v in new.items() if k in IP and IP[k].replace('ˈ', '') != v.replace('ˈ', '')]; print('already in word-ipa with another sound:', clash)
    s = open(f'{REPO}/docs/word-ipa.json', encoding='utf8').read().rstrip(); assert s.endswith('}'); add_ = {k: v for k, v in new.items() if k not in IP}
    if add_:
        s = s[:-1].rstrip() + ',\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in add_.items()) + '\n}\n'
        json.loads(s); open(f'{REPO}/docs/word-ipa.json', 'w', encoding='utf8').write(s)
    print('added to word-ipa', len(add_), 'total keys', len(word) + len(choice) + len(need) + len(sent))
