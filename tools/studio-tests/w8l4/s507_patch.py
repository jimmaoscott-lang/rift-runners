"""S-507 (Claude, Dec 27): Blackout Hollow scout reports. Apply after S-506. Text source: docs/W8-L4-ORDERS.md. Usage: python3 s507_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; doc = open(os.path.join(HERE, '../../../docs/W8-L4-ORDERS.md'), encoding='utf8').read()
T = dict(re.findall(r'^> Report (\d)\. (.*)$', doc, re.M)); assert sorted(T) == list('123456')
W = json.loads(open(os.path.join(HERE, '../../power-plan/step9w8l4/waves_traced.json')).read().replace('riftleech', 'gloommoth'))['waves']
ROWS = [  # report, wave, Spanish question (the English names stay, as in Rift Edge). A 7 wave level opens a report before Waves 2, 4 and 6.
 (1, 2, 'La torre del borde siguió encendida. ¿Qué puedes saber de «a moth»? No puede bloquear una torre que está...'),
 (2, 3, '¿Qué puedes saber de «a road trap»? «A moth» no la puede...'),
 (3, 4, 'Tres rayos le dieron a «the drake» y no perdió velocidad. ¿Qué puedes saber? Un rayo no le puede...'),
 (5, 5, '«We can eat beans for a while.» ¿Qué puedes saber de «a nova tower»?'),
 (4, 6, '«Worth the wait.» ¿Qué quiere decir «the captain»? «The nova» es lenta, pero su explosión es...'),
 (6, 7, '¿Qué puedes saber de «the slope»? Ninguna torre puede...'),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-507 (Claude, Dec 27): Blackout Hollow. Text source: docs/W8-L4-ORDERS.md in the director's repo. World 8 rule: each report leaves one",
       "  // thing unsaid, and its question asks the student to work it out from the clues. Every report holds a spoken line. True on every difficulty.", "  'w8-l4': ["]
for n, w, es in ROWS:
    row = next(l for l in doc.split('\n') if re.match(rf'^\| {n} \| (why|what)', l)); c = [x.strip() for x in row.strip('|\n ').split('|')]; qu, ans, oth = c[2], c[3], c[4].split(', ')
    gs = sorted(W[w - 1]['groups'], key=lambda g: g.get('delay') or 0); named = list(dict.fromkeys(g['type'] for g in gs))
    out += [f"    {{ id: 'w8e{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},", f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],", f"      text: {q(T[str(n)])},", f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],'); F = 'src/data/scoutReports.ts'
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w8-l3': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-507 applied')
