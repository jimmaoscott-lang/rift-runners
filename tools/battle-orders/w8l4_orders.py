"""W8-L4 Blackout Hollow battle orders with keys, and the 8 passage cards with their 24 questions (Claude, Dec 27, W8-L4 brief).
The order text is docs/W8-L4-ORDERS.md word for word. Each order: (key, [two wrong choices]). The key is in the order once;
neither choice is. All three choices fit the words next to the blank (DESIGN.md, S-413 rule). The key of every order is a
pool word of the lock the order belongs to (orders 1 to 12 con_com, 13 to 24 in_im, 25 to 36 ex_sub, 37 to 48 inter_trans),
and no key is used twice; the tool checks both against docs/word-plan.json.
Passage cards (new on this level; they take the place of the sentence cards): exactly 3 sentences and 18 to 26 words,
at least 3 different pool words of the card's own lock with at least one Latin and one Greek word, and at least two kinds
of mark beyond the period (comma outside a quote, question mark, exclamation mark, a quote with a speaker tag). Over the
8 cards each kind of mark shows the same number of times. Every question sentence opens with a yes or no word.
A passage is read three times. Each read has one tap question: one of the three sentences comes back with one word
missing and three choices. The three questions of a passage blank three different sentences. The answer is in the passage
once. No wrong choice is anywhere in the passage. "a" or "an" never decides.
--ts prints the TypeScript banks; --md prints the passage part of the doc; --check OUT.md writes a check file of the keys
and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w8l4_orders.py [--ts | --md | --check OUT.md]
"""
import json, os, re, sys
from collections import Counter
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('combine', ['compare', 'compose']), ('compare', ['combine', 'confirm']), ('confirm', ['consider', 'compose']),
    ('construct', ['connect', 'confirm']), ('consider', ['compare', 'combine']), ('communicate', ['combine', 'compare']),
    ('telegraph', ['autopilot', 'telethon']), ('teleport', ['combine', 'compose']), ('autocomplete', ['autofocus', 'autopilot']),
    ('autofocus', ['autopilot', 'telepathy']), ('automated', ['impolite', 'extinct']), ('telepathy', ['autopilot', 'autofocus']),
    ('include', ['invent', 'inhabit']), ('invent', ['inhabit', 'imprint']), ('impolite', ['incomplete', 'photogenic']),
    ('incomplete', ['impolite', 'photogenic']), ('photogenic', ['biodegradable', 'automated']), ('photoshoot', ['telethon', 'intersection']),
    ('photocopies', ['microbes', 'intervals']), ('microwave', ['microchip', 'telescope']), ('microplastic', ['telepathy', 'geography']),
    ('inhabit', ['invent', 'import']), ('imprint', ['interval', 'infographic']), ('immigrate', ['import', 'invent']),
    ('expand', ['expect', 'explore']), ('extend', ['expect', 'submit']), ('extinct', ['subzero', 'geothermal']),
    ('subzero', ['geothermal', 'extinct']), ('submit', ['expect', 'explore']), ('biologist', ['biome', 'subtotal']),
    ('explore', ['extend', 'submit']), ('expect', ['expand', 'extend']), ('subtotal', ['biome', 'geography']),
    ('biofuel', ['subtotal', 'geography']), ('biodegradable', ['geothermal', 'subzero']), ('geoscience', ['biofuel', 'subtotal']),
    ('interact', ['transfer', 'translate']), ('internet', ['interval', 'intersection']), ('interval', ['internet', 'interface']),
    ('translate', ['transfer', 'interact']), ('speedometer', ['internet', 'interval']), ('centimeter', ['odometer', 'altimeter']),
    ('intersection', ['interface', 'infographic']), ('interface', ['intersection', 'interval']), ('translucent', ['topographic', 'automated']),
    ('topographic', ['photogenic', 'biodegradable']), ('altimeter', ['intersection', 'centimeter']), ('graphed', ['translated', 'transferred']),
]
LOCKS = ['con_com', 'in_im', 'ex_sub', 'inter_trans']
LOCK_NAME = {'con_com': 'con-, com-, tele-, auto-', 'in_im': 'in-, im-, photo-, micro-',
             'ex_sub': 'ex-, sub-, bio-, geo-', 'inter_trans': 'inter-, trans-, graph, -meter'}
# Passage cards: (lock, [three sentences], [(read, sentence 1 to 3, answer, [two wrong choices])]).
PASSAGES = [
    ('con_com', ['A scout sent a plan by telegraph at dawn.', 'Did the captain confirm it?',
                 'Yes, and the crew will construct a nova by the road.'],
     [(1, 1, 'dawn', ['noon', 'dusk']), (2, 3, 'road', ['camp', 'rift']), (3, 2, 'confirm', ['change', 'drop'])]),
    ('con_com', ['The scouts have no telepathy.', '"Then communicate with a flag!" the captain said.',
                 'Now each scout on the rim can connect with the camp.'],
     [(1, 2, 'flag', ['lamp', 'horn']), (2, 1, 'telepathy', ['telegraph', 'telescope']), (3, 3, 'rim', ['road', 'floor'])]),
    ('in_im', ['Moths inhabit the floor of the hollow, and they jam any tower close by.',
               'One jammed the microchip in my camera!', 'Now my report is incomplete.'],
     [(1, 1, 'floor', ['rim', 'slope']), (2, 3, 'report', ['map', 'plan']), (3, 2, 'camera', ['radar', 'truck'])]),
    ('in_im', ['The scout took up photography on the rim.', '"Did you include the drake?" the captain asked.',
               'The scout held up a print of one impolite drake.'],
     [(1, 2, 'include', ['catch', 'feed']), (2, 1, 'photography', ['geography', 'zoology']), (3, 3, 'impolite', ['sleepy', 'tiny'])]),
    ('ex_sub', ['It is subzero in the hollow at night.', '"Expect moths at dusk," the biologist said.',
                'They wake when the floor cools, and they come in swarms.'],
     [(1, 3, 'swarms', ['pairs', 'waves']), (2, 2, 'biologist', ['captain', 'scout']), (3, 1, 'subzero', ['quiet', 'dark'])]),
    ('ex_sub', ['The camp trucks run on biofuel.', 'Can the scouts explore the hollow and extend the map?',
                'A moth swarm is in the tank!'],
     [(1, 1, 'biofuel', ['steam', 'gas']), (2, 3, 'tank', ['tent', 'cab']), (3, 2, 'map', ['road', 'trail'])]),
    ('inter_trans', ['A glass drake has translucent plates, so no beam can hurt it.', 'Did the altimeter show how high it flies?',
                     'Yes, the scout graphed each trip.'],
     [(1, 1, 'beam', ['dart', 'bolt']), (2, 2, 'high', ['fast', 'far']), (3, 3, 'trip', ['wave', 'pack'])]),
    ('inter_trans', ['The scout drew an infographic of the hollow.', '"Translate it for me!" the captain said.',
                     'The graphics had no words at all.'],
     [(1, 3, 'words', ['lines', 'numbers']), (2, 1, 'hollow', ['camp', 'rift']), (3, 2, 'translate', ['copy', 'hold'])]),
]
READ_LINES = ['First read. Get each word.', 'Second read. Keep the words and follow the marks.',
              'Third read. Make it sound like speaking.']
YES_NO = {'did', 'can', 'is', 'will', 'do', 'does', 'are', 'was', 'were', 'has', 'have', 'could', 'would', 'should'}
BAN = (r'\bgun|\bfire|shield|\bmech\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|crystal|spire|mirror|field|armor|'
       r'\barc\b|\bsmall|\bsix\b|\bbomb|\bread\b|\bas\b|\bput\b|nothing|\u2014|\u2013')
WORD = r"[A-Za-z']+"

def low(t): return re.findall(r"[a-z']+", t.lower())

def kinds(s):
    """The kinds of mark in one sentence, beyond the period."""
    out = set()
    if '"' in s: out.add('quote')
    if '?' in s: out.add('question')
    if '!' in s: out.add('exclamation')
    if ',' in re.sub(r'"[^"]*"', '', s): out.add('comma')
    return out

def blank(s, key):
    """The sentence with its answer taken out. The capital letter and the marks round the word stay."""
    n, out = 0, []
    for tok in s.split(' '):
        if low(tok) == [key]:
            out.append(re.sub(WORD, '___', tok)); n += 1
        else:
            out.append(tok)
    assert n == 1, (s, key)
    return ' '.join(out)

def cap(w, s, key):
    """A choice as the card shows it: with a capital letter when the answer opens the sentence."""
    first = low(s)[0] == key
    return w.capitalize() if first else w

def doc(): return open(os.path.join(ROOT, 'docs', 'W8-L4-ORDERS.md'), encoding='utf-8').read()

def pool():
    lv = next(x for x in json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json')))['levels'] if x['id'] == 'w8-l4')
    return {e['w']: (e['pattern'], 'latin' if e.get('prefix') else 'greek') for e in lv['realWords']}

def orders():
    d = doc()
    assert not re.search(r'[\u2014\u2013\u201c\u201d\u2018\u2019]', d), 'a long dash or a curly quote is in the doc'
    blk = d.split('## Battle orders')[1].split('<!-- check: w8-l4 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS), (len(lines), len(KEYS))
    lock_of = {w: p for w, (p, _) in pool().items()}
    assert len({k for k, _ in KEYS}) == 48, 'a key is used twice'
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        assert lock_of.get(k) == LOCKS[(i - 1) // 12], (i, k, 'is not a pool word of this lock')
        words = low(t)
        assert words.count(k) == 1, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        before = words[words.index(k) - 1] if words.index(k) else ''
        if before in ('a', 'an'):
            assert len({x[0] in 'aeiou' for x in [k, *o]}) == 1, (i, 'a or an gives it away')
        assert not re.search(BAN, t.lower()), (i, t)
        assert t.count('"') % 2 == 0 and t[-1] in '.?!"', (i, t)
        out.append(('w8d%02d' % i, t, k, o))
    return out

def passages():
    d, pw = doc(), pool()
    marks = Counter()
    assert [p[0] for p in PASSAGES] == [l for l in LOCKS for _ in range(2)], 'two passages for each lock, in lock order'
    for n, (lock, sents, qs) in enumerate(PASSAGES, 1):
        text = ' '.join(sents); words = low(text)
        assert len(sents) == 3, n
        assert 18 <= len(words) <= 26, (n, len(words))
        assert not re.search(BAN, text.lower()), (n, text)
        mine = {w for w in words if pw.get(w, ('',))[0] == lock}
        assert len(mine) >= 3 and {pw[w][1] for w in mine} == {'latin', 'greek'}, (n, mine, 'needs 3 pool words of its lock, Latin and Greek')
        ks = set()
        for s in sents:
            assert s.lstrip('"')[0].isupper() and re.search(r'[.?!]"?$', s) and s.count('"') in (0, 2), (n, s)
            if '"' in s:
                assert re.search(r'[,?!]" (\w+ ){1,3}\w+\.$', s), (n, s, 'a quote needs a speaker tag')
            if '?' in s:
                assert low(s)[0] in YES_NO, (n, s, 'a question must be one that yes or no can answer')
            ks |= kinds(s)
        assert len(ks) >= 2, (n, ks, 'needs two kinds of mark beyond the period')
        marks.update(ks)
        assert [q[0] for q in qs] == [1, 2, 3] and sorted(q[1] for q in qs) == [1, 2, 3], (n, 'one question a read, three different sentences')
        for (rd, si, key, wrong) in qs:
            s = sents[si - 1]
            assert words.count(key) == 1 and low(s).count(key) == 1, (n, key, 'the answer must be in the passage once')
            assert len({key, *wrong}) == 3 and not any(x in words for x in wrong), (n, wrong, 'a wrong choice is in the passage')
            sw = low(s); before = sw[sw.index(key) - 1] if sw.index(key) else ''
            if before in ('a', 'an'):
                assert len({x[0] in 'aeiou' for x in [key, *wrong]}) == 1, (n, key, 'a or an gives it away')
            row = '| %d | %d | %s | %s | %s, %s |' % (n, rd, blank(s, key), cap(key, s, key), cap(wrong[0], s, key), cap(wrong[1], s, key))
            assert row in d, (row, 'table row is not in the doc')
        assert '> %s\n' % text in d, (text, 'check line is not in the doc')
    assert len(set(marks.values())) == 1 and set(marks) == {'comma', 'question', 'exclamation', 'quote'}, (marks, 'the marks are not balanced')
    for l in READ_LINES:
        assert '> %s\n' % l in d, (l, 'card line is not in the doc')
    return marks

def md():
    out = ['| Card | Lock | Passage | Words | Marks beyond the period |', '|---|---|---|---|---|']
    for n, (lock, sents, qs) in enumerate(PASSAGES, 1):
        ks = set().union(*[kinds(s) for s in sents])
        out.append('| %d | %s | %s | %d | %s |' % (n, LOCK_NAME[lock], ' '.join(sents), len(low(' '.join(sents))),
                                                 ', '.join(k for k in ['comma', 'question', 'exclamation', 'quote'] if k in ks)))
    out += ['', '| Card | Read | The sentence that comes back | Answer | Wrong choices |', '|---|---|---|---|---|']
    for n, (lock, sents, qs) in enumerate(PASSAGES, 1):
        for (rd, si, key, wrong) in qs:
            s = sents[si - 1]
            out.append('| %d | %d | %s | %s | %s, %s |' % (n, rd, blank(s, key), cap(key, s, key), cap(wrong[0], s, key), cap(wrong[1], s, key)))
    out += ['', '<!-- check: w8-l4 -->'] + ['> ' + ' '.join(s) for (_, s, _) in PASSAGES]
    out += ['> ' + ' '.join(sorted({w for (_, _, qs) in PASSAGES for (_, _, k, o) in qs for w in [k, *o]}))]
    out += ['> ' + l for l in READ_LINES] + ['<!-- end check -->']
    return '\n'.join(out)

if __name__ == '__main__':
    if '--md' in sys.argv:
        print(md()); sys.exit(0)
    os_ = orders(); marks = passages()
    if '--ts' in sys.argv:
        q = lambda t: json.dumps(t, ensure_ascii=False)   # double quoted, with \" inside: dialogue holds quotation marks
        print('export const W8_L4_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: %s, key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, q(t), k, o[0], o[1]))
        print('];')
        print()
        print('// Passage cards. text carries every capital letter and mark; its clip is named by its words (phraseClip).')
        print('// questions: one for each read; sentence counts from 1; the card shows that sentence with the answer taken out.')
        print('export const W8_L4_PASSAGES = [')
        for n, (lock, sents, qs) in enumerate(PASSAGES, 1):
            print('  { id: \'w8p%02d\', lock: \'%s\', sentences: [%s],' % (n, lock, ', '.join(q(s) for s in sents)))
            print('    questions: [%s] },' % ', '.join('{ read: %d, sentence: %d, answer: \'%s\', others: [\'%s\', \'%s\'] }' % (rd, si, k, o[0], o[1])
                                                         for (rd, si, k, o) in qs))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]} | {w for (_, _, qs) in PASSAGES for (_, _, k, o) in qs for w in [k, *o]})
        open(p, 'w').write('<!-- check: w8-l4 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws, 1)) + '\n<!-- end check -->\n')
        print(p, len(ws), 'words')
    else:
        print(len(os_), 'orders ok', len(PASSAGES), 'passage cards ok,', sum(len(q) for (_, _, q) in PASSAGES), 'questions ok, marks', dict(marks))
