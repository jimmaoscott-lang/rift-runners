"""S-454 (Claude, Dec 25): Rift Edge scout reports. Apply after S-453. Text source: docs/W8-L1-ORDERS.md. Usage: python3 s454_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]; doc = open(os.path.join(HERE, '../../../docs/W8-L1-ORDERS.md'), encoding='utf8').read()
T = dict(re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M)); assert sorted(T) == list('234567')
W, K, G, B, S, X, H, C, D, V, J, N = 'riftwraith', 'voidhulk', 'runegolem', 'gildedbeetle', 'sandwraith', 'shadowtwin', 'gundrone', 'crystalspider', 'vaultdrake', 'vaultguardian', 'jettrooper', 'tombswarm'
ROWS = [
 (2, 'The ground shakes with each step. What can you tell about the hulk? It is ...', 'El suelo tiembla con cada paso. ¿Qué puedes saber de «the hulk»?', 'heavy', ['quick', 'weak'], [J, B, S, K]),
 (3, 'Why did the scout run back to camp? The bow did not ... the wraiths.', '¿Por qué volvió corriendo al campamento «the scout»?', 'hurt', ['reach', 'wake'], [W, G, X, H, B]),
 (4, 'The glass spiders will run past one beast. Which one is it? The ...', '«The glass spiders» van a pasar corriendo a una bestia. ¿A cuál?', 'hulk', ['beetle', 'drake'], [K, C, W, D, B]),
 (5, 'Which beast do the scouts think you will not see? The ...', '¿Qué bestia creen «the scouts» que no vas a ver?', 'twin', ['jet', 'swarm'], [W, N, X, K, J]),
 (6, 'What had just hit the sand wraith when it turned solid? The ion ...', '¿Qué le acababa de dar a «the sand wraith» cuando se volvió sólido?', 'beam', ['storm', 'blast'], [K, S, C, V, X, H]),
 (7, 'What kind of fight do the scouts expect? A ... fight.', '¿Qué clase de pelea esperan «the scouts»?', 'hard', ['short', 'safe'], [G, W, C, K, X, D, J]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-454 (Claude, Dec 25): Rift Edge. Text source: docs/W8-L1-ORDERS.md in the director's repo. World 8 rule: each report leaves one",
       "  // thing unsaid, and its question asks the student to work it out from the clues. True on every difficulty.", "  'w8-l1': ["]
for w, qu, es, ans, oth, named in ROWS:
    tx = T[str(w)]; row = next(l for l in doc.split('\n') if l.startswith(f'| {w} |')); assert [c.strip() for c in row.split('|')][3:6] == [qu, ans, ', '.join(oth)], row
    out += [f"    {{ id: 'w8a{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},", f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],", f"      text: {q(tx)},", f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],'); F = 'src/data/scoutReports.ts'
rep(R, F, "  keeper: 'vaultkeeper',\n};", "  keeper: 'vaultkeeper',\n  // S-454: World 8 Level 1.\n  hulk: 'voidhulk',\n};")
t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index("  'w7-l5': ["); e = t.index("\n  ],\n};", k)
open(f'{R}/{F}', 'w', encoding='utf8').write(t[:e] + "\n  ],\n" + '\n'.join(out) + t[e + len("\n  ],"):])
print('S-454 applied')
