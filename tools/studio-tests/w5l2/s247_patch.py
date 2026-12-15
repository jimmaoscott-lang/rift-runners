# S-247 (Claude, Dec 15): Lava Steps' 48 battle orders (ids w5b01 to w5b48), its bank entry, and the scout report data.
# Usage: python3 -I s247_patch.py STUDIO_ROOT   (the Studio with S-246 applied)
import os, shutil, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
GEN = os.path.join(HERE, '..', '..', 'battle-orders', 'w5l2_orders.py')
ORDERS_TS = subprocess.run([sys.executable, '-I', GEN, '--ts'], capture_output=True, text=True, check=True).stdout
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
B = 'src/data/battleOrders.ts'
rep(B, """/** Levels whose bank starts with their own cards: the first order of a battle comes from these (the boss level). */""",
"""/** Lava Steps (W5-L2) battle orders (S-247). Text source: docs/W5-L2-ORDERS.md in the director's repo. Every word uses
 * patterns taught through W5-L2 (er, ir and ur are new) or a heart word taught through World 5. Five cards a battle,
 * taking turns with the scout reports (src/data/scoutReports.ts). */
""" + ORDERS_TS + """
/** Levels whose bank starts with their own cards: the first order of a battle comes from these (the boss level). */""")
rep(B, """ * Cinder Gate since S-234. */""", """ * Cinder Gate since S-234, Lava Steps since S-247. */""")
rep(B, """  'w5-l1': W5_L1_BATTLE_ORDERS,
};""", """  'w5-l1': W5_L1_BATTLE_ORDERS,
  'w5-l2': W5_L2_BATTLE_ORDERS,
};""")
shutil.copy(os.path.join(REPO, 'studio-code', 'S-247', 'scoutReports.ts'), os.path.join(ROOT, 'src/data/scoutReports.ts'))
print('S-247 patch applied')
