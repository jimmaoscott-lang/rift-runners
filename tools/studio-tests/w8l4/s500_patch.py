"""S-500 (Claude, Dec 27): Blackout Hollow reading code: 24 more words and 12 made-up words in the Latin and Greek tables and the mic's
word lists. Applies to Studio 0f2983e or later. Usage: python3 s500_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l4_list as W
R = sys.argv[1]
back, real, runes = W.rows(); la, gr = W.tables(real + runes); ll, lr, gl, grv = W.vowel_places(); assert not grv
wrap = lambda items: ''.join('  ' + ', '.join(items[i:i + 6]) + ',\n' for i in range(0, len(items), 6))
NOTE = '  // S-500 (Claude, Dec 27): W8-L4 Blackout Hollow, new words\n'
F = 'src/data/latinWords.ts'
A = "  transclug: { prefix: 'trans', sounds: ['syl:trans', 'base:clug'] },\n"; rep(R, F, A, A + NOTE + '\n'.join(la) + '\n')
A = "  explain: [5, 7], extinct: [4, 8], subside: [4, 6], subplot: [5, 7], translation: [6, 10], transatlantic: [8, 13],\n"; rep(R, F, A, A + '  // S-500\n' + wrap(ll))
A = "  confirm: [[4, 6]], inform: [[3, 5]],\n"; rep(R, F, A, A + '  // S-500\n' + wrap(lr))
rep(R, F, "(connect, command, commit, transaction, transit). */", "(connect, command, commit, transaction, transit, communicate, immigrate). */")
F = 'src/data/greekWords.ts'
A = "  flimpmeter: { part: 'meter', sounds: ['base:flimp', 'base:meter'] },\n"; rep(R, F, A, A + NOTE + '\n'.join(gr) + '\n')
A = "  zoology: [2, 7], methodology: [5, 10], odometer: [2, 7], graphical: [2, 8],\n"; rep(R, F, A, A + '  // S-500\n' + wrap(gl))
rep(R, 'src/lib/tapCheck.ts', "'poly', 'zoo', 'odo']; // S-478: zoo (zoology), odo (odometer)", "'poly', 'zoo', 'odo', 'alti', 'topo']; // S-478: zoo (zoology), odo (odometer). S-500: alti (altimeter), topo (topographic)")
A = "    if (i === 0 && t === 'autonomy' && ['ə', 'ʌ', 'ɑ', 'ɝ', 'ɚ'].includes(top)) return itself(q);\n"
rep(R, 'src/lib/speech.ts', A, A + """    // S-500: telepathy starts with a weak beat too (tuh-LEP-uh-thee), so its t can sound like d, and the light p before the next weak
    // beat can sound like another stop: that one is a Sound check, not a miss.
    if (t === 'telepathy' && i === 0 && top === 'd') return itself(q);
    if (t === 'telepathy' && i === 4 && ['k', 't', 'b'].includes(top)) return blur(q);
""")
print('S-500 applied')
