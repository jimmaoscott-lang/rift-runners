"""W8-L2 clip lists (Claude, Dec 26): docs/drafts/w8l2-{word,choice,card,phrase}-ipa.json, and the new keys into docs/word-ipa.json.
A key is listed only when neither sound pack of the Studio has it. S-467 records the word list, S-468 the other three.
Usage: python3 cliplists.py STUDIO_ROOT PATCHED_ROOT [--write]   (PATCHED_ROOT has S-466's src/data/phrases.ts)"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [os.path.dirname(HERE), os.path.join(REPO, 'tools/battle-orders')]
import w8l2_list as W, w8l2_orders as O
ST, PT = sys.argv[1:3]; have = set()
for d in ('words', 'words2'): have |= set(json.load(open(f'{ST}/public/assets/audio/{d}/manifest.json'))['en'])
c = W.clips(*W.rows(), have)
word = {k: v for k, v in c.items() if v[0] in ('real word', 'made up', 'word part')}; choice = {k: v for k, v in c.items() if k not in word}
ps = []
for t, o in re.findall(r"text: '([^']+)', others: \[([^\]]+)\]", open(f'{PT}/src/data/phrases.ts', encoding='utf8').read().split('W8_L2_PHRASES: ')[1].split('];')[0]): ps += [t, *re.findall(r"'([^']+)'", o)]
phrases = list(dict.fromkeys(ps)); cards = set()
def add(t): cards.update(re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower()))
for r in O.orders(): add(r[1]); add(' '.join([r[2], *r[3]]))
doc = open(f'{REPO}/docs/W8-L2-ORDERS.md', encoding='utf8').read()
for sec in ('## Scout reports', '## Intel and tower cards'):
    for l in doc.split(sec)[1].split('\n'):
        if l.startswith('> '): add(l[2:])
for l in doc.split('## Scout reports')[1].split('## ')[0].split('\n'):
    if re.match(r'^\| [1-7] \|', l): add(' '.join(l.split('|')[3:6]))
for p in phrases: add(p)
IP = json.load(open(f'{REPO}/docs/word-ipa.json', encoding='utf8')); p = f'{HERE}/card_ipa.json'; CARD = json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
need = sorted(w for w in cards if w not in have and w not in c)
print(len(word), 'word', len(choice), 'choice', len(need), 'card', len(phrases), 'phrase; card words with no IPA:', [w for w in need if w not in CARD])
print('not needed any more:', [w for w in CARD if w not in need])
def ipa_of(w): return (c[w][2] if w in c else CARD.get(w) or IP.get(w))
print('phrase words with no IPA:', sorted({w for q in phrases for w in q.split() if not ipa_of(w)}))
if '--write' in sys.argv:
    new = {}
    def out(name, note, items):
        d = {'_note': note}
        for k, (g, say, ipa) in items.items():
            d[k] = {'ipa': ipa, **({'say': say} if say else {}), 'kind': g}
            new[k] = ipa  # phrases too: check:audio fails a clip whose key is not in docs/word-ipa.json
        open(f'{REPO}/docs/drafts/w8l2-{name}-ipa.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    out('word', 'S-467: Null Field words, made-up words and word parts. ipa = how it sounds; say = the text to give the voice.', word)
    out('choice', 'S-468: Null Field tap choices and tiles. ipa = how it sounds; say = the text to give the voice.', choice)
    out('card', 'S-468: words on the Null Field cards. All real words.', {w: ('real word', None, CARD[w]) for w in need})
    out('phrase', 'S-468: whole phrases, one clip each. The key is the phrase itself, with its spaces. ipa is word by word; say it as one smooth group.', {q: ('phrase', None, ' '.join(ipa_of(w) for w in q.split())) for q in phrases})
    clash = [(k, IP[k], v) for k, v in new.items() if k in IP and IP[k].replace('ˈ', '') != v.replace('ˈ', '')]; print('already in word-ipa with another sound:', clash)
    s = open(f'{REPO}/docs/word-ipa.json', encoding='utf8').read().rstrip(); assert s.endswith('}'); add_ = {k: v for k, v in new.items() if k not in IP}
    if add_:
        s = s[:-1].rstrip() + ',\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in add_.items()) + '\n}\n'
        json.loads(s); open(f'{REPO}/docs/word-ipa.json', 'w', encoding='utf8').write(s)
    print('added to word-ipa', len(add_))
