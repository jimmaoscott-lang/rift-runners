"""S-388 (Claude, Dec 23): Rune Hall scout reports (cause and effect). Apply once after S-387. Text source:
docs/W7-L2-ORDERS.md. Usage: python3 -I s388_patch.py ROOT"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
doc = open(os.path.join(HERE, '../../../docs/W7-L2-ORDERS.md'), encoding='utf8').read()
text = {int(a): b for a, b in re.findall(r'^> Wave (\d)\. (.*)$', doc, re.M)}
G, W, V, S, H, J, B, T = 'runegolem', 'glyphwisp', 'vaultguardian', 'tombswarm', 'gundrone', 'jettrooper', 'stormmech', 'hoverbot'
ROWS = [
    (2, 'Why can the wisps slip past you? The wisps are ...', '¿Por qué pueden «the wisps» pasar sin que los detengas?', 'fast', ['slow', 'harmless'], [S, V, H, W]),
    (3, 'What will a zap do to the rune shell?', '¿Qué le hará una descarga eléctrica a «the rune shell»?', 'crack', ['grow', 'hide'], [G, W, B, J]),
    (4, 'What will keep the rune shell down?', '¿Qué hará que «the rune shell» no vuelva a crecer?', 'lance', ['bow', 'clock'], [V, S, G, H]),
    (5, 'Which beast will a zap not hurt?', '¿A qué bestia no le hace daño una descarga eléctrica?', 'brutes', ['golems', 'wisps'], [W, B, G, H, T]),
    (6, 'What will the swarm do when it gets to the golems?', '¿Qué hará «the swarm» cuando alcance a «the golems»?', 'pass', ['stop', 'hide'], [G, S, W, H]),
    (7, 'Why will the golems take the longest to stop? The golems are the ...', '¿Por qué se tardará más en detener a «the golems»?', 'strongest', ['weakest', 'fastest'], [J, G, W, B, H, V, S]),
]
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ["  // S-388 (Claude, Dec 23): Rune Hall. Text source: docs/W7-L2-ORDERS.md. Cause and effect, as at Vault Gate. True on every",
       "  // difficulty.",
       "  'w7-l2': ["]
for w, qu, es, ans, oth, named in ROWS:
    assert '> ' + qu.replace(' ...', '') in doc, qu
    assert re.search(r'\| %d \| [^|]+ \| %s \| %s \| %s \|' % (w, re.escape(qu), ans, ', '.join(oth)), doc), qu
    out += [f"    {{ id: 'w7b{w:02d}', wave: {w}, question: {q(qu)}, questionEs: {q(es)},",
            f"      answer: {q(ans)}, others: [{', '.join(map(q, oth))}],",
            f"      text: {q(text[w])},",
            f"      named: [{', '.join(map(q, named))}] }},"]
out.append('  ],')
F = 'src/data/scoutReports.ts'
rep(R, F, "  swarm: 'tombswarm',\n};", "  swarm: 'tombswarm',\n  // S-388: World 7 Level 2.\n  golem: 'runegolem',\n  wisp: 'glyphwisp',\n};")
rep(R, F, "      named: ['tombswarm', 'vaultguardian', 'gundrone', 'riotmech', 'cloudray', 'jettrooper'] },\n  ],\n};",
    "      named: ['tombswarm', 'vaultguardian', 'gundrone', 'riotmech', 'cloudray', 'jettrooper'] },\n  ],\n" + '\n'.join(out) + "\n};")
print('S-388 applied')
