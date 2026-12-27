"""S-485 (Claude, Dec 27): Hydra Pools scout reports. Apply after S-484. Text source: docs/W8-L3-ORDERS.md. Usage: python3 s471_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; doc = open(os.path.join(HERE, '../../../docs/W8-L3-ORDERS.md'), encoding='utf8').read()
T = dict(re.findall(r'^> Report (\d)\. (.*)$', doc, re.M)); assert sorted(T) == list('123456')
W = json.load(open(os.path.join(HERE, '../../power-plan/step9w8l3/waves_traced.json')))['waves']
ROWS = [  # report, wave, Spanish question (the English names stay, as in Rift Edge). A 7 wave level opens a report before Waves 2, 4 and 6.
 (1, 2, 'El radar suena, pero «the scout» no ve a ninguna bestia. ¿Qué puedes saber de la bestia que está en el camino?'),
 (2, 3, '¿Por qué «the captain» no celebró? ¿Qué había hecho «the hydra»?'),
 (3, 4, '«Not a mark on them!» ¿Qué quiere decir «the scout»?'),
 (4, 5, '«Nice darts.» ¿Cómo se siente «the captain» con los dardos?'),
 (5, 6, '¿Qué quiere decir «the captain»? ¿Qué le falta construir a «the crew»?'),
 (6, 7, '«How much?» ¿Cómo se siente «the cook» con el precio?'),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-485 (Claude, Dec 27): Hydra Pools. Text source: docs/W8-L3-ORDERS.md in the director's repo. World 8 rule: each report leaves one",
       "  // thing unsaid, and its question asks the student to work it out from the clues. Every report holds a spoken line. True on every difficulty.", "  'w8-l3': ["]
for n, w, es in ROWS:
    row = next(l for l in doc.split('\n') if re.match(rf'^\| {n} \| .*\?', l)); c = [x.strip() for x in row.strip('|\n ').split('|')]; qu, ans, oth = c[2], c[3], c[4].split(', ')
    gs = sorted(W[w - 1]['groups'], key=lambda g: g.get('delay') or 0); named = list(dict.fromkeys(g['type'] for g in gs))
    out += [f"    {{ id: 'w8c{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},", f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],", f"      text: {q(T[str(n)])},", f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],'); F = 'src/data/scoutReports.ts'
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w8-l2': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-485 applied')
