"""W8-L3 Hydra Pools battle orders with keys, and the 16 sentence cards (Claude, Dec 27, W8-L3 brief). The text is
docs/W8-L3-ORDERS.md word for word. Each order: (key, [two wrong choices]). The key is in the order once; neither choice is.
All three choices fit the words next to the blank (DESIGN.md, S-413 rule). The key of every order is a pool word of the
lock the order belongs to (orders 1 to 12 latin_a, 13 to 24 latin_b, 25 to 36 greek_a, 37 to 48 greek_b), and no key is
used twice; the tool checks both against docs/word-plan.json.
Sentence cards: one whole sentence of 4 to 6 words with its capital letter and marks. Each lock has one comma card, one
question, one exclamation and one quote with a speaker tag. A wrong choice changes exactly one word and keeps every mark:
the first changes word 1 or 2, the second changes the last word.
--ts prints the TypeScript banks; --check OUT.md writes a check file of the keys, choices and sentences for
tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w8l3_orders.py [--ts | --check OUT.md]
"""
import json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('complain', ['compose', 'subtract']), ('command', ['impact', 'photon']), ('convince', ['inspect', 'compose']),
    ('conclude', ['complain', 'transmit']), ('inspect', ['submerge', 'explode']), ('invisible', ['impossible', 'incomplete']),
    ('impossible', ['invisible', 'automatic']), ('impact', ['imbalance', 'autograph']), ('confirm', ['command', 'compose']),
    ('confess', ['inspect', 'subtract']), ('comment', ['imbalance', 'photon']), ('insist', ['comment', 'confess']),
    ('exclaim', ['subtract', 'submerge']), ('explode', ['exclaim', 'interpret']), ('submerge', ['exclaim', 'subtract']),
    ('subtract', ['submerge', 'intercept']), ('interrupt', ['submerge', 'explode']), ('intercept', ['interpret', 'subtract']),
    ('transmit', ['explode', 'submerge']), ('transport', ['transmit', 'interpret']), ('explain', ['intercept', 'subtract']),
    ('extinct', ['invisible', 'incomplete']), ('subside', ['exclaim', 'transmit']), ('interval', ['translation', 'imbalance']),
    ('telescope', ['microscope', 'thermometer']), ('telephone', ['photograph', 'autograph']), ('automatic', ['extinct', 'invisible']),
    ('autograph', ['photograph', 'submerge']), ('photograph', ['telephone', 'autograph']), ('photon', ['microbe', 'telescope']),
    ('microscope', ['radar', 'sniper']), ('microphone', ['telescope', 'microscope']), ('telescopic', ['microscopic', 'geographic']),
    ('telethon', ['telephone', 'telescope']), ('automated', ['impossible', 'incomplete']), ('autonomy', ['microphone', 'autograph']),
    ('biology', ['geology', 'geography']), ('biography', ['geometry', 'thermometer']), ('geology', ['zoology', 'geometry']),
    ('geometry', ['biology', 'zoology']), ('graph', ['biography', 'thermometer']), ('graphic', ['kilometer', 'biography']),
    ('thermometer', ['odometer', 'telescope']), ('kilometer', ['graph', 'geographer']), ('biome', ['graph', 'kilometer']),
    ('geographer', ['thermometer', 'telescope']), ('zoology', ['geometry', 'geology']), ('odometer', ['thermometer', 'autograph']),
]
LOCKS = ['latin_a', 'latin_b', 'greek_a', 'greek_b']
MARKS = ['comma', 'question', 'exclamation', 'quote']
# Sentence cards: (lock, mark, pool word, sentence, [two sentences that change one word and keep the marks]).
SENTENCES = [
    ('latin_a', 'comma', 'inspect', 'Inspect the road, then build.', ['Cross the road, then build.', 'Inspect the road, then rest.']),
    ('latin_a', 'question', 'confirm', 'Will you confirm the report?', ['Can you confirm the report?', 'Will you confirm the impact?']),
    ('latin_a', 'exclamation', 'impossible', 'That jump is impossible!', ['That plan is impossible!', 'That jump is invisible!']),
    ('latin_a', 'quote', 'complain', '"Do not complain," she said.', ['"Can not complain," she said.', '"Do not complain," she joked.']),
    ('latin_b', 'comma', 'transmit', 'Transmit the report, then wait.', ['Translate the report, then wait.', 'Transmit the report, then sleep.']),
    ('latin_b', 'question', 'intercept', 'Can we intercept the swarm?', ['Did we intercept the swarm?', 'Can we intercept the hydra?']),
    ('latin_b', 'exclamation', 'subtract', 'Subtract the cost first!', ['Check the cost first!', 'Subtract the cost now!']),
    ('latin_b', 'quote', 'explain', '"Explain it," the captain said.', ['"Transmit it," the captain said.', '"Explain it," the captain groaned.']),
    ('greek_a', 'comma', 'telephone', 'Telephone the camp, then hide.', ['Photograph the camp, then hide.', 'Telephone the camp, then run.']),
    ('greek_a', 'question', 'photograph', 'Did you take that photograph?', ['Can you take that photograph?', 'Did you take that telescope?']),
    ('greek_a', 'exclamation', 'microscope', 'My microscope is wet!', ['My telescope is wet!', 'My microscope is safe!']),
    ('greek_a', 'quote', 'autograph', '"Autograph this," the scout joked.', ['"Photograph this," the scout joked.', '"Autograph this," the scout said.']),
    ('greek_b', 'comma', 'graph', 'Graph the wave, then plan.', ['Check the wave, then plan.', 'Graph the wave, then eat.']),
    ('greek_b', 'question', 'biography', 'Did you write a biography?', ['Can you write a biography?', 'Did you write a telegram?']),
    ('greek_b', 'exclamation', 'thermometer', 'The thermometer just broke!', ['The odometer just broke!', 'The thermometer just fell!']),
    ('greek_b', 'quote', 'biology', '"I like biology," he said.', ['"We like biology," he said.', '"I like biology," he whispered.']),
]
BAN = (r'\bgun|\bfire|shield|\bmech\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|crystal|spire|mirror|field|armor|'
       r'\barc\b|\bsmall|\bsix\b|starfall|array|meteor|\bas\b|\u2014|\u2013')
WORD = r"[A-Za-z']+"

def low(t): return re.findall(r"[a-z']+", t.lower())
def marks_of(tok): return re.sub(WORD, 'w', tok)          # '"Do' -> '"w', 'complain,"' -> 'w,"'
def mark_kind(s):
    if '"' in s: return 'quote'
    if s.endswith('?'): return 'question'
    if s.endswith('!'): return 'exclamation'
    if ',' in s and s.endswith('.'): return 'comma'
    return 'period'

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W8-L3-ORDERS.md'), encoding='utf-8').read()
    assert not re.search(r'[\u2014\u2013\u201c\u201d\u2018\u2019]', doc), 'a long dash or a curly quote is in the doc'
    blk = doc.split('## Battle orders')[1].split('<!-- check: w8-l3 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS), (len(lines), len(KEYS))
    lv = next(x for x in json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json')))['levels'] if x['id'] == 'w8-l3')
    lock_of = {e['w']: e['pattern'] for e in lv['realWords']}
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
        out.append(('w8c%02d' % i, t, k, o))
    for (lock, mark, w, s, o) in SENTENCES:
        a = s.split()
        assert low(s).count(w) == 1 and lock_of.get(w) == lock, (s, 'the pool word is missing or is not in this lock')
        assert 4 <= len(a) <= 6, (s, len(a))
        assert s.lstrip('"')[0].isupper() and re.search(r'[.?!]$', s), (s, 'capital letter or end mark')
        assert mark_kind(s) == mark, (s, mark_kind(s))
        if mark == 'quote':
            assert s.count('"') == 2 and s.startswith('"') and re.search(r',"( \w+){2,3}\.$', s), (s, 'quote needs a tag')
        else:
            assert '"' not in s, s
        assert not re.search(BAN, s.lower()), s
        for n, x in enumerate(o):
            b = x.split()
            assert len(a) == len(b), (s, x)
            diff = [j for j, (m, q) in enumerate(zip(a, b)) if m != q]
            assert len(diff) == 1, (s, x, 'must change exactly one word')
            j = diff[0]
            assert marks_of(a[j]) == marks_of(b[j]) and low(a[j]) != low(b[j]), (s, x, 'the marks changed')
            assert (j <= 1) if n == 0 else (j == len(a) - 1), (s, x, 'first choice: word 1 or 2; second choice: last word')
            assert x[0:2].lstrip('"')[0].isupper(), x
        assert len({s, *o}) == 3, s
        assert '| %s | %s | %s |' % (s, o[0], o[1]) in doc, (s, 'table row is not in the doc')
        for x in [s, *o]:
            assert '> %s\n' % x in doc, (x, 'check line is not in the doc')
    assert [(l, m) for (l, m, _, _, _) in SENTENCES] == [(l, m) for l in LOCKS for m in MARKS], 'mark mix: one of each kind per lock, in order'
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        q = lambda t: json.dumps(t, ensure_ascii=False)   # double quoted, with \" inside: dialogue orders hold quotation marks
        print('export const W8_L3_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: %s, key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, q(t), k, o[0], o[1]))
        print('];')
        print()
        print('// Sentence cards. text and others carry the capital letter and every mark; the clip of each is named by its text.')
        print('// mark: comma | question | exclamation | quote (PhraseEntry needs an optional mark field for this bank).')
        print('export const W8_L3_SENTENCES: PhraseEntry[] = [')
        for n, (lock, mark, w, s, o) in enumerate(SENTENCES, 1):
            print('  { id: \'w8s%02d\', word: \'%s\', mark: \'%s\', text: %s, others: [%s, %s] },' % (n, w, mark, q(s), q(o[0]), q(o[1])))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        ph = [x for (_, _, _, a, o) in SENTENCES for x in [a, *o]]
        open(p, 'w').write('<!-- check: w8-l3 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws + ph, 1)) + '\n<!-- end check -->\n')
        print(p, len(ws), 'words', len(ph), 'sentences')
    else:
        print(len(os_), 'orders ok', len(SENTENCES), 'sentence cards ok')
