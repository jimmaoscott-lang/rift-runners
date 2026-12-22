"""S-375 (Claude, Dec 22): Vault Gate scout reports (cause and effect). Apply once after S-374. Text source:
docs/W7-L1-ORDERS.md. Usage: python3 -I s375_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
doc = open(os.path.join(HERE, '../../../docs/W7-L1-ORDERS.md'), encoding='utf8').read()
text = {int(a): b for a, b in re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M)}
G, S, H, RAY, T, J, B = 'vaultguardian', 'tombswarm', 'gundrone', 'cloudray', 'riotmech', 'jettrooper', 'stormmech'
ROWS = [
    (2, 'Why can the swarm pass the giants? The swarm is ...', '¿Por qué puede «the swarm» pasar a «the giants»?', 'fast', ['slow', 'strong'], [B, H, G, S]),
    (3, 'What will the swarm do at the fork?', '¿Qué hará «the swarm» en «the fork», donde el camino se divide?', 'split', ['stop', 'jam'], [S, G, RAY, T]),
    (4, 'What will hurt a stone giant?', '¿Qué le hará daño a «a stone giant»?', 'light', ['bows', 'jets'], [G, J, S, B]),
    (5, 'What can jam the clock?', '¿Qué puede trabar «the clock»?', 'hornets', ['tanks', 'giants'], [H, S, G, T]),
    (6, 'What will a ray do when no light shines on it?', '¿Qué hará «a ray» si ninguna luz la alumbra?', 'hide', ['jam', 'split'], [RAY, G, S, B, J]),
    (7, 'Why will the jets pass the giants? The giants are ...', '¿Por qué «the jets» van a pasar a «the giants»?', 'slow', ['fast', 'weak'], [S, G, H, T, RAY, J]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-375 (Claude, Dec 22): Vault Gate. Text source: docs/W7-L1-ORDERS.md. World 7 reports give a reason, and the question",
       "  // asks for the cause or the effect (docs/DESIGN.md section 32), so an answer can be a word for how or what, and not only a",
       "  // creature. A question that ends in \"is\" or \"are\" is finished by the answer. True on every difficulty.",
       "  'w7-l1': ["]
for w, qu, es, ans, oth, named in ROWS:
    assert '> ' + qu.replace(' ...', '') in doc, qu
    assert f'| {w} |' in doc
    out += [f"    {{ id: 'w7a{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},",
            f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],",
            f"      text: {q(text[w])},",
            f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],')
F = 'src/data/scoutReports.ts'
rep(R, F, "  overlord: 'overlord',\n};", "  overlord: 'overlord',\n  // S-375: World 7 Level 1.\n  giant: 'vaultguardian',\n  swarm: 'tombswarm',\n};")
rep(R, F, "      named: ['gunship', 'stormmech', 'airship', 'gundrone', 'overlord', 'jettrooper'] },\n  ],\n};",
    "      named: ['gunship', 'stormmech', 'airship', 'gundrone', 'overlord', 'jettrooper'] },\n  ],\n" + '\n'.join(out) + "\n};")
print('S-375 applied')
