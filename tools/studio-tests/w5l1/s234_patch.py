# S-234 (Claude, Dec 15): Cinder Gate's 48 battle orders (ids w5a01 to w5a48) and its bank entry.
# Usage: python3 -I s234_patch.py STUDIO_ROOT   (the Studio with S-233 applied)
import os, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, '..', '..', 'battle-orders', 'w5l1_orders.py')
ORDERS_TS = subprocess.run([sys.executable, '-I', GEN, '--ts'], capture_output=True, text=True, check=True).stdout
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
B = 'src/data/battleOrders.ts'
rep(B, """/** Levels whose bank starts with their own cards: the first order of a battle comes from these (the boss level). */""",
"""/** Cinder Gate (W5-L1) battle orders (S-234). Text source: docs/W5-L1-ORDERS.md in the director's repo. Every word uses
 * patterns taught through W5-L1 (ar and or are new) or a heart word taught through World 5. Five cards a battle. */
""" + ORDERS_TS + """
/** Levels whose bank starts with their own cards: the first order of a battle comes from these (the boss level). */""")
rep(B, """Barnacle Wreck since S-188, The Leviathan Deep since S-202. */""",
       """Barnacle Wreck since S-188, The Leviathan Deep since S-202,
 * Cinder Gate since S-234. */""")
rep(B, """  'w4-l5': W4_L5_BATTLE_ORDERS,
};""", """  'w4-l5': W4_L5_BATTLE_ORDERS,
  'w5-l1': W5_L1_BATTLE_ORDERS,
};""")
print('S-234 patch applied')
