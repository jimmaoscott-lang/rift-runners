"""W8-L1 Rift Edge battle orders with keys, and the 16 phrase cards (Claude, Dec 25, W8-L1 brief). The text is
docs/W8-L1-ORDERS.md word for word. Each order: (key, [two wrong choices]). The key is in the order; neither choice is.
All three choices fit the words next to the blank (DESIGN.md, S-413 rule). --ts prints the TypeScript bank; --check OUT.md
writes a check file of the keys and choices for tools/word_plan/check_passages.py.
Run: python3 -I tools/battle-orders/w8l1_orders.py [--ts | --check OUT.md]
"""
import os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
KEYS = [
    ('connect', ['compare', 'submit']), ('conclude', ['complain', 'exclaim']), ('consult', ['inspect', 'translate']),
    ('confuse', ['convince', 'impress']), ('convince', ['impress', 'include']), ('condense', ['transmit', 'connect']),
    ('concrete', ['broken', 'stone']), ('contain', ['interrupt', 'extend']), ('combine', ['compare', 'replace']),
    ('compare', ['combine', 'connect']), ('complete', ['compare', 'submit']), ('commit', ['connect', 'submit']),
    ('include', ['invent', 'inspect']), ('invent', ['submit', 'include']), ('inspect', ['expand', 'extend']),
    ('inactive', ['invisible', 'imperfect']), ('indirect', ['invisible', 'impossible']), ('invisible', ['inactive', 'safe']),
    ('import', ['export', 'invent']), ('impress', ['confuse', 'convince']), ('impossible', ['sensible', 'possible']),
    ('imperfect', ['impossible', 'indirect']), ('impact', ['sound', 'blast']), ('impulse', ['command', 'impact']),
    ('exhale', ['explode', 'expand']), ('expand', ['inflate', 'share']), ('extend', ['transport', 'submerge']),
    ('explode', ['exhale', 'expand']), ('exclude', ['expect', 'transmit']), ('exclaim', ['submit', 'complain']),
    ('submarine', ['planet', 'subway']), ('submerge', ['intersect', 'transform']), ('subtract', ['transfer', 'report']),
    ('subway', ['interstate', 'power']), ('submit', ['interrupt', 'translate']), ('subset', ['mixture', 'picture']),
    ('intersect', ['compete', 'interact']), ('interlock', ['explode', 'intersect']), ('internet', ['subway', 'interstate']),
    ('intercept', ['inspect', 'transport']), ('interstate', ['ocean', 'island']), ('interrupt', ['complete', 'condense']),
    ('transport', ['connect', 'transplant']), ('transform', ['transport', 'crush']), ('transmit', ['compute', 'translate']),
    ('translate', ['inspect', 'complete']), ('transfer', ['connect', 'compare']), ('transit', ['trouble', 'place']),
]
# Phrase cards: (lock, pool word, phrase, [two phrases that change one word]).
PHRASES = [
    ('con_com', 'connect', 'connect the two roads', ['inspect the two roads', 'connect the two runes']),
    ('con_com', 'concrete', 'a concrete wall', ['a complete wall', 'a concrete well']),
    ('con_com', 'complete', 'complete the last wave', ['compare the last wave', 'complete the lost wave']),
    ('con_com', 'compare', 'compare each scout report', ['prepare each scout report', 'compare each short report']),
    ('in_im', 'invisible', 'an invisible beast', ['an incredible beast', 'an invisible blast']),
    ('in_im', 'inspect', 'inspect the dark crack', ['expect the dark crack', 'inspect the dark track']),
    ('in_im', 'impossible', 'an impossible jump', ['an invisible jump', 'an impossible job']),
    ('in_im', 'impact', 'the impact of a blast', ['the impulse of a blast', 'the impact of a beast']),
    ('ex_sub', 'extend', 'extend the ion beam', ['expand the ion beam', 'extend the iron beam']),
    ('ex_sub', 'explode', 'explode near the camp', ['exhale near the camp', 'explode near the cliff']),
    ('ex_sub', 'subway', 'a subway under the camp', ['a submarine under the camp', 'a subway under the ramp']),
    ('ex_sub', 'submerge', 'submerge the low road', ['submit the low road', 'submerge the long road']),
    ('inter_trans', 'intercept', 'intercept the last wraith', ['interrupt the last wraith', 'intercept the lost wraith']),
    ('inter_trans', 'intersect', 'intersect at the camp', ['interlock at the camp', 'intersect at the lamp']),
    ('inter_trans', 'transport', 'transport a big cannon', ['transform a big cannon', 'transport a bent cannon']),
    ('inter_trans', 'transmit', 'transmit the next report', ['translate the next report', 'transmit the new report']),
]
BAN = r'\bgun|\bfire\b|tower|shield|\bmech\b|\bits\b|\blens\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|phase|photon|crystal'

def orders():
    doc = open(os.path.join(ROOT, 'docs', 'W8-L1-ORDERS.md'), encoding='utf-8').read()
    blk = doc.split('## Battle orders')[1].split('<!-- check: w8-l1 -->')[1].split('<!-- end check -->')[0]
    lines = [re.sub(r'^\d+\. ', '', l.strip()) for l in blk.split('\n') if re.match(r'^\d+\. ', l.strip())]
    assert len(lines) == 48 == len(KEYS), (len(lines), len(KEYS))
    out = []
    for i, (t, (k, o)) in enumerate(zip(lines, KEYS), 1):
        words = re.findall(r"[a-z']+", t.lower())
        assert words.count(k) == 1, (i, k, t)
        assert not any(x in words for x in o), (i, o, t)
        assert len({k, *o}) == 3, i
        before = words[words.index(k) - 1] if words.index(k) else ''
        if before in ('a', 'an'):
            assert len({x[0] in 'aeiou' for x in [k, *o]}) == 1, (i, 'a or an gives it away')
        assert not re.search(BAN, t.lower()), (i, t)
        out.append(('w8a%02d' % i, t, k, o))
    for (lock, w, p, o) in PHRASES:
        assert w in p.split() and len(p.split()) in (3, 4, 5) and '| %s |' % p in doc, p
        for x in o:
            a, b = p.split(), x.split()
            assert len(a) == len(b) and sum(m != n for m, n in zip(a, b)) == 1, (p, x)
            assert '%s' % x in doc, x
    return out

if __name__ == '__main__':
    os_ = orders()
    if '--ts' in sys.argv:
        print('export const W8_L1_BATTLE_ORDERS: BattleOrder[] = [')
        for (i, t, k, o) in os_:
            print('  { id: \'%s\', text: "%s", key: \'%s\', others: [\'%s\', \'%s\'] },' % (i, t, k, o[0], o[1]))
        print('];')
    elif '--check' in sys.argv:
        p = sys.argv[sys.argv.index('--check') + 1]
        ws = sorted({w for (_, _, k, o) in os_ for w in [k, *o]})
        ph = [x for (_, _, a, o) in PHRASES for x in [a, *o]]
        open(p, 'w').write('<!-- check: w8-l1 -->\n' + '\n'.join('%d. %s' % (n, w) for n, w in enumerate(ws + ph, 1)) + '\n<!-- end check -->\n')
        print(p, len(ws), 'words', len(ph), 'phrases')
    else:
        print(len(os_), 'orders ok', len(PHRASES), 'phrases ok')
