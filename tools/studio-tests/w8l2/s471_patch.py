"""S-471 (Claude, Dec 26): Null Field scout reports. Apply after S-470. Text source: docs/W8-L2-ORDERS.md. Usage: python3 s471_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; doc = open(os.path.join(HERE, '../../../docs/W8-L2-ORDERS.md'), encoding='utf8').read()
T = dict(re.findall(r'^> Report (\d)\. (.*)$', doc, re.M)); assert sorted(T) == list('123456')
W = json.load(open(os.path.join(HERE, '../../power-plan/step9w8l2/waves_traced.json')))['waves']
ROWS = [  # report, wave, Spanish question (the English names stay, as in Rift Edge). A 7 wave level opens a report before Waves 2, 4 and 6.
 (4, 2, '¿Qué puedes saber de «darts» y «a glass knight»?'),
 (2, 3, '¿Qué puedes saber de «zap» y «a null swarm»?'),
 (3, 4, '¿Por qué un grupo apretado es bueno para «the photon mast»?'),
 (1, 5, 'El enjambre llegó a la puerta antes que el telegrama. ¿Qué puedes saber de «a null swarm»?'),
 (5, 6, '¿Qué hará un rayo de luz cuando le dé a «a glass knight»?'),
 (6, 7, '¿En qué confía «the crew» para parar a las bestias de esta oleada?'),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-471 (Claude, Dec 26): Null Field. Text source: docs/W8-L2-ORDERS.md in the director's repo. World 8 rule: each report leaves one",
       "  // thing unsaid, and its question asks the student to work it out from the clues. True on every difficulty.", "  'w8-l2': ["]
for n, w, es in ROWS:
    row = next(l for l in doc.split('\n') if re.match(rf'^\| {n} \| .*\?', l)); c = [x.strip() for x in row.strip('|\n ').split('|')]; qu, ans, oth = c[2], c[3], c[4].split(', ')
    gs = sorted(W[w - 1]['groups'], key=lambda g: g.get('delay') or 0); named = list(dict.fromkeys(g['type'] for g in gs))
    out += [f"    {{ id: 'w8b{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},", f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],", f"      text: {q(T[str(n)])},", f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],'); F = 'src/data/scoutReports.ts'
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w8-l1': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-471 applied')
