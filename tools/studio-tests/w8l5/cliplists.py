"""W8-L5 clip lists (Claude, Dec 29): docs/drafts/w8l5-card-ipa.json (words for words3) and docs/drafts/w8l5-story-ui.json (8 story parts and
2 lines for the ui pack), and the new word keys into docs/word-ipa.json. A word is listed only when no word pack of the Studio has it. S-525
records both. Usage: python3 cliplists.py STUDIO_ROOT [--write]"""
import contextlib, io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..')); ST, WRITE = sys.argv[1], '--write' in sys.argv; sys.argv = sys.argv[:1]; sys.path.insert(0, f'{REPO}/tools/battle-orders')
with contextlib.redirect_stdout(io.StringIO()): import w8l5_text as X
have = set()
for d in ('words', 'words2', 'words3'):
    p = f'{ST}/public/assets/audio/{d}/manifest.json'
    if os.path.exists(p): have |= set(json.load(open(p))['en'])
t = [' '.join([a, b, *o]) for a, b, o in X.ORDERS] + [' '.join([re.sub(r'^Part \d\.', '', s[0]), *s[2], s[4], s[5], *s[6]]) for s in X.STORY] + [' '.join([r[2], r[3], r[4], *r[5]]) for r in X.REPORTS] + [c[1] for c in X.CARDS] + [r[1] for r in X.RULE_LINES] + [' '.join(v) for v in X.SEAL.values()] + [' '.join([k, *o]) for v in X.SEAL_Q.values() for _, k, o in v]
need = sorted({w for w in re.findall(r"[a-z]+(?:'[a-z]+)?", ' '.join(t).lower()) if w not in have})
IPA = dict(aimed='eɪmd', alive='əˈlaɪv', asleep='əˈslip', began='bɪˈgæn', blinked='blɪŋkt', boots='buts', champion='ˈtʃæmpiən', champions='ˈtʃæmpiənz', clouds='klaʊdz', counts='kaʊnts', crossed='kɹɔst', dragon='ˈdɹægən', drowned='dɹaʊnd', famous='ˈfeɪməs', fights='faɪts', glowed='gloʊd', hummed='hʌmd', hums='hʌmz', inland='ˈɪnlənd', jagged='ˈdʒægɪd', lands='lændz', learn='lɝn', morning='ˈmɔɹnɪŋ', picked='pɪkt', rifts='ɹɪfts', runners='ˈɹʌnɚz', slept='slɛpt', story='ˈstɔɹi', stroll='stɹoʊl', sunk='sʌŋk', switched='swɪtʃt', tonight='təˈnaɪt', towns='taʊnz', watched='wɑtʃt')
IPA['break'] = 'bɹeɪk'
print(len(need), 'words', 'no IPA:', [w for w in need if w not in IPA], 'not needed:', [w for w in IPA if w not in need])
if WRITE:
    out = {'_note': 'S-525: words on the Heart of the Rift cards and in its story. All real words, for words3. ipa = how it sounds.'}; out.update({w: {'ipa': IPA[w], 'kind': 'real word'} for w in need})
    open(f'{REPO}/docs/drafts/w8l5-card-ipa.json', 'w', encoding='utf8').write(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    ui = {'_note': 'S-525: 8 whole story parts and 2 lines for the ui pack. The key is the clip id. say = the text to give the voice, with its marks.'}
    for n, s in enumerate(X.STORY, 1): ui['story.w8r%02d.v1' % n] = {'say': ' '.join(s[2]), 'kind': 'story part'}
    for k, r in (('rule.road_so_far.v1', X.RULE_LINES[0]), ('rule.look_back.v1', X.RULE_LINES[1])): ui[k] = {'say': r[1], 'kind': 'card line'}
    open(f'{REPO}/docs/drafts/w8l5-story-ui.json', 'w', encoding='utf8').write(json.dumps(ui, ensure_ascii=False, indent=1) + '\n')
    p = f'{REPO}/docs/word-ipa.json'; old = json.load(open(p, encoding='utf8')); add = {w: IPA[w] for w in need if w not in old}; s = open(p, encoding='utf8').read().rstrip()
    if add:
        s = s[:-1].rstrip() + ',\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in add.items()) + '\n}\n'; json.loads(s); open(p, 'w', encoding='utf8').write(s)
    print('added to word-ipa', len(add), 'ui keys', len(ui) - 1)
