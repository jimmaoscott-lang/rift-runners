# S-188 (Claude, Dec 12): Barnacle Wreck's 48 battle orders (text: docs/W4-L4-ORDERS.md; keys and choices:
# tools/battle-orders/w4l4_orders.py). Usage: python3 -I s187_patch.py STUDIO_ROOT
import os, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
TS = subprocess.run([sys.executable, '-I', os.path.join(HERE, '..', '..', 'battle-orders', 'w4l4_orders.py'), '--ts'],
                    capture_output=True, text=True, check=True).stdout
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
B = 'src/data/battleOrders.ts'
rep(B, """  { id: 'w4c48', text: "Hold the reef till the sun is down.", key: 'sun', others: ['tide', 'light'] },
];
""", """  { id: 'w4c48', text: "Hold the reef till the sun is down.", key: 'sun', others: ['tide', 'light'] },
];

// S-188 (Claude, Dec 12): Barnacle Wreck (W4-L4). Text: docs/W4-L4-ORDERS.md in the rift-runners repo, 0 flags.
""" + TS)
rep(B, """ * The Mirror Shoals since S-167, Siren Reef since S-176. */""", """ * The Mirror Shoals since S-167, Siren Reef since S-176, Barnacle Wreck since S-188. */""")
rep(B, """  'w4-l3': W4_L3_BATTLE_ORDERS,
};""", """  'w4-l3': W4_L3_BATTLE_ORDERS,
  'w4-l4': W4_L4_BATTLE_ORDERS,
};""")
print('S-188 patch applied')
