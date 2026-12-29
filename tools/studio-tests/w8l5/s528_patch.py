"""S-528 (Claude, Dec 29): Heart of the Rift scout reports. Apply after S-527. Text source: tools/battle-orders/w8l5_text.py
(docs/W8-L5-ORDERS.md). Usage: python3 s528_patch.py ROOT"""
import contextlib, io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..')); sys.path[:0] = [HERE, f'{REPO}/tools/battle-orders']
sys.argv, R = [sys.argv[0]], sys.argv[1]
with contextlib.redirect_stdout(io.StringIO()): import w8l5_text as X
W = json.load(open(f'{REPO}/tools/power-plan/step9w8l5/waves_traced.json'))['waves']
ES = {'2': '«The west rift is dark now.» ¿Qué rift se abre después?', '3': '¿Qué quiere decir «the scout»? Una hidra se convierte en...', '4': '¿Qué puedes saber de las otras formas que ve «the radar»? Están...',
      '5': '¿Cuál es el trabajo de las polillas? ... a los campeones.', '6': '«Which rift do I watch?» «Yes.» ¿Cuántos rifts se van a abrir?', '7 (locks full)': '¿Qué va a salir del pozo?', '7 (locks not full)': '¿Qué va a salir del pozo?'}
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-528 (Claude, Dec 29): Heart of the Rift. Text source: docs/W8-L5-ORDERS.md in the director's repo. World 8 rule: each report leaves one thing",
       "  // unsaid, and its question asks the student to work it out. New here: the report tells which rift the next wave comes from. True on every",
       "  // difficulty. Wave 7 has two texts that share one question and one answer: the Heart comes only when the locks are full (final: true).", "  'w8-l5': ["]
for w, kind, text, qu, ans, oth in X.REPORTS:
    n = int(w[0]); fin = w == '7 (locks full)'
    gs = sorted(W[n - 1]['groups'], key=lambda g: g.get('delay') or 0); named = list(dict.fromkeys(g['type'] for g in gs if fin or not g.get('finalOnly')))
    assert ({g['path'] for g in W[n - 1]['groups'] if not g.get('finalOnly')}) == {2: {1}, 3: {0}, 4: {1}, 5: {0}, 6: {0, 1}, 7: {0, 1}}[n], n
    out += [f"    {{ id: 'w8g{n:02d}{'b' if fin else ''}', wave: {n}, {'final: true, ' if fin else ''}question: {q(qu)}, questionEs: {q(ES[w])},", f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],", f"      text: {q(text)},", f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],'); F = 'src/data/scoutReports.ts'
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w8-l4': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-528 applied')
