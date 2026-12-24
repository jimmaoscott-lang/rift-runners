"""S-412 (Claude, Dec 24): scout report wording. "close it out" leaves every report (its clip is the "near" close), the
Vault Gate Wave 6 report is true on Easy, and Cloud Deck, Storm Gantry and Overlord Spire ask their kinds of question in
their own order. Usage: python3 -I s412_patch.py STUDIO_ROOT [--docs]   (--docs also updates the director's docs once)"""
import os, re, sys
R = sys.argv[1]
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
# id: [(old piece of the text, new piece)]
TEXT = {
 'w5s04': ('The imp flock will close it out.', 'The imp flock is at the back.'),
 'w5t03': ('The mite herd will close it out.', 'The mite herd is at the back.'),
 'w5u02': ('will close it out.', 'will run in at the end.'),
 'w5v04': ('the mite herd will close it out.', 'the mite herd will rush in at the end.'),
 'w6t04': ('will glide in to close it out.', 'will glide in at the back.'),
 'w6t07': ('The hound pack will close it out.', 'The hound pack will run in at the end.'),
 'w6u04': ('will hum in to close it out.', 'will hum in at the end.'),
 'w6u07': ('The bot will close it out.', 'The bot will hum in at the back.'),
 'w6v03': ('The tank will stomp in at the back of this wave. The airship will lead it. The hornet will buzz in next, and then the ray will drift in.',
           'The airship will lead this wave. The hornet will buzz in next, and then the ray will drift in. The tank will stomp in at the back.'),
 'w6v04': ('will hum in to close it out.', 'will hum in at the end.'),
 'w6v07': ('The tank will close it out.', 'The tank will stomp in at the back.'),
 'w6x04': ('will zoom in to close it out.', 'will zoom in at the end.'),
 'w7a03': ('a tank or two will close it out.', 'a tank or two will be at the back.'),
 'w7a06': ('A ray hides until light shines on it, so keep a ring of light on the road. Stone giants, a swarm and the storm brute pack will come next. Jets will close it out.',
           'Stone giants and a swarm will come next, with the storm brute pack behind them. The clock slows each beast in its ring, so the swarm will not rush past it. Jets will zoom in at the end.'),
}
NOT = ('not in the wave', 'What will not come in this wave?', '¿Qué no va a venir en esta ola?')
LAST = ('last', 'What will come last?', '¿Qué va a venir al final?')
after = lambda x: ('what follows X', f'What will follow the {x}?', f'¿Qué va a venir justo después de «the {x}»?')
before = lambda x: ('what X follows', f'What will the {x} follow?', f'¿Qué va a venir justo antes de «the {x}»?')
Q = {
 'w6u02': (*NOT, 'wing', ['jet', 'bot']),
 'w6u03': (*before('wing'), 'ray', ['brute', 'tank']),
 'w6u04': (*after('jet'), 'brute', ['ray', 'bot']),
 'w6u05': (*NOT, 'bot', ['ray', 'tank']),
 'w6u06': (*LAST, 'tank', ['jet', 'brute']),
 'w6v02': (*after('hornet'), 'brute', ['jet', 'airship']),
 'w6v03': (*LAST, 'tank', ['ray', 'hornet']),
 'w6v04': (*NOT, 'jet', ['bot', 'airship']),
 'w6v06': (*before('hornet'), 'airship', ['brute', 'jet']),
 'w6v07': (*LAST, 'tank', ['bot', 'hornet']),
 'w6x02': (*LAST, 'ray', ['escort', 'tank']),
 'w6x04': (*after('airship'), 'tank', ['ray', 'jet']),
 'w6x05': (*before('hornet'), 'brute', ['escort', 'wing']),
 'w7a06': ('what will happen', 'What will the clock do to the swarm?', '¿Qué le hará «the clock» a «the swarm»?', 'slow', ['split', 'jam']),
}
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
F = f'{R}/src/data/scoutReports.ts'
t = open(F, encoding='utf8').read()
for i in sorted(set(TEXT) | set(Q)):
    m = re.search(r"    \{ id: '%s',.*?\] \},\n" % i, t, re.S); e = m[0]
    if i in TEXT: e = one(e, *TEXT[i])
    if i in Q:
        _, qu, es, ans, oth = Q[i]
        e, n = re.subn(r"question: '[^']*', questionEs: '[^']*',\n      answer: '\w+', others: \['\w+', '\w+'\],",
                       lambda _: f"question: '{qu}', questionEs: '{es}',\n      answer: '{ans}', others: ['{oth[0]}', '{oth[1]}'],", e); assert n == 1, i
    t = t[:m.start()] + e + t[m.end():]
assert 'close it out' not in t
open(F, 'w', encoding='utf8').write(t); print('S-412 applied')
if '--docs' in sys.argv:
    DOC = {'w5': 'W5-SCOUT-QUESTIONS', 'w6t': 'W6-L2-ORDERS', 'w6u': 'W6-L3-ORDERS', 'w6v': 'W6-L4-ORDERS', 'w6x': 'W6-L5-ORDERS-AND-SEAL', 'w7a': 'W7-L1-ORDERS'}
    for pre, name in DOC.items():
        p = f'{ROOT}/docs/{name}.md'; d = open(p, encoding='utf8').read()
        level = pre
        for i in sorted(set(TEXT) | set(Q)):
            if not i.startswith(pre): continue
            if i in TEXT:
                full = re.search(r"id: '%s'.*?text: '([^']*)'" % i, t, re.S)[1]
                old = full.replace(TEXT[i][1], TEXT[i][0]); d = one(d, old, full)
            if i in Q:
                k, qu, _, a, o = Q[i]; w = int(i[-2:])
                a0 = d.index('| Before wave |'); a1 = d.index('Answer words', a0)
                b, n = re.subn(r'^\| %d \| .*$' % w, lambda _: f'| {w} | {k} | {qu} | {a} | {o[0]}, {o[1]} |', d[a0:a1], flags=re.M); assert n == 1, i
                d = d[:a0] + b + d[a1:]
        if pre in ('w6u', 'w6v', 'w6x', 'w7a'):  # the question lines of the checked block follow the table
            a0 = d.index('| Before wave |'); a1 = d.index('Answer words', a0)
            qs = list(dict.fromkeys(r.split('|')[3].strip().replace(' ...', '') for r in d[a0:a1].splitlines()[2:] if r.startswith('|')))
            s0 = d.rindex('<!-- check:', 0, a0); s1 = d.index('<!-- end check', s0)
            keep = [l for l in d[s0:s1].splitlines() if not l.startswith('> ') or l.startswith('> Wave')]
            d = d[:s0] + '\n'.join(keep + ['> ' + q for q in qs]) + '\n' + d[s1:]
        open(p, 'w', encoding='utf8').write(d)
    p = f'{ROOT}/tools/studio-tests/w5scout/reports.py'; d = open(p, encoding='utf8').read()
    for i in TEXT:
        if i.startswith('w5'):
            m = re.search(r" \('%s'.*\n" % i, d); d = d[:m.start()] + one(m[0], *TEXT[i]) + d[m.end():]
    open(p, 'w', encoding='utf8').write(d); print('docs updated')
