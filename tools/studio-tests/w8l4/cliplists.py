"""W8-L4 clip lists (Claude, Dec 27): docs/drafts/w8l4-{word,choice,card,passage}-ipa.json, and the new word keys into docs/word-ipa.json.
A word key is listed only when neither word pack of the Studio has it. S-503 records the word list, S-504 the choice and card words (words2)
and the passage list (ui pack: 8 passages and 4 lines). Usage: python3 cliplists.py STUDIO_ROOT [--write]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [os.path.dirname(HERE), os.path.join(REPO, 'tools/battle-orders')]
import w8l4_list as W, w8l4_orders as O
ST = sys.argv[1]; have = set()
for d in ('words', 'words2'): have |= set(json.load(open(f'{ST}/public/assets/audio/{d}/manifest.json'))['en'])
_, real, runes = W.rows(); c = W.clips(real, runes, have)
word = {k: v for k, v in c.items() if v[0] in ('real word', 'made up', 'word part')}; choice = {k: v for k, v in c.items() if k not in word}
cards = set()
def add(t): cards.update(re.findall(r"[a-z]+(?:'[a-z]+)?", t.lower()))
for r in O.orders(): add(r[1]); add(' '.join([r[2], *r[3]]))
doc = open(f'{REPO}/docs/W8-L4-ORDERS.md', encoding='utf8').read()
for sec in ('## Passage cards', '## Scout reports', '## Intel and tower cards'):
    for l in doc.split(sec)[1].split('\n## ')[0].split('\n'):
        if l.startswith('> '): add(l[2:])
IP = json.load(open(f'{REPO}/docs/word-ipa.json', encoding='utf8')); p = f'{HERE}/card_ipa.json'; CARD = json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
need = sorted(w for w in cards if w not in have and w not in c)
print(len(word), 'word', len(choice), 'choice', len(need), 'card; card words with no IPA:', [w for w in need if w not in CARD])
print('not needed any more:', [w for w in CARD if w not in need])
LINES = [('rule.passage_read1.v1', O.READ_LINES[0]), ('rule.passage_read2.v1', O.READ_LINES[1]), ('rule.passage_read3.v1', O.READ_LINES[2]),
         ('rule.read_again.v1', 'Good readers go back. The first read is for the words. The next read is for the sense and the sound.')]
if '--write' in sys.argv:
    new = {}
    def out(name, note, items):
        d = {'_note': note}
        for k, (g, say, ipa) in items.items(): d[k] = {'ipa': ipa, **({'say': say} if say else {}), 'kind': g}; new[k] = ipa
        open(f'{REPO}/docs/drafts/w8l4-{name}-ipa.json', 'w', encoding='utf8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    out('word', 'S-503: Blackout Hollow words, made-up words and word parts. ipa = how it sounds; say = the text to give the voice.', word)
    out('choice', 'S-504: Blackout Hollow tap choices and bases. All real words. ipa = how it sounds.', choice)
    out('card', 'S-504: words on the Blackout Hollow cards. All real words.', {w: ('real word', None, CARD[w]) for w in need})
    ui = {'_note': 'S-504: 8 whole passages and 4 card lines for the ui pack. The key is the clip id. say = the text to give the voice, with its marks.'}
    for n, (_, sents, _) in enumerate(O.PASSAGES, 1): ui['passage.w8h%02d.v1' % n] = {'say': ' '.join(sents), 'kind': 'passage'}
    for k, t in LINES: ui[k] = {'say': t, 'kind': 'card line'}
    open(f'{REPO}/docs/drafts/w8l4-passage-ui.json', 'w', encoding='utf8').write(json.dumps(ui, ensure_ascii=False, indent=1) + '\n')
    print('already in word-ipa with another sound:', [(k, IP[k], v) for k, v in new.items() if k in IP and IP[k].replace('ˈ', '') != v.replace('ˈ', '')])
    s = open(f'{REPO}/docs/word-ipa.json', encoding='utf8').read().rstrip(); assert s.endswith('}'); add_ = {k: v for k, v in new.items() if k not in IP}
    if add_:
        s = s[:-1].rstrip() + ',\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in add_.items()) + '\n}\n'
        json.loads(s); open(f'{REPO}/docs/word-ipa.json', 'w', encoding='utf8').write(s)
    print('added to word-ipa', len(add_), 'word keys', len(word) + len(choice) + len(need), 'ui keys', len(ui) - 1)
