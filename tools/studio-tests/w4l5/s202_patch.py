# S-202 (Claude, Dec 13): The Leviathan Deep's battle orders (12 own cards plus 36 reused from the four World 4 banks, the
# first order of a battle from the own cards) and the World 4 Rift Seal "The Deep Went Still".
# Usage: python3 -I s202_patch.py STUDIO_ROOT   (the Studio with S-201 applied)
import os, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.join(HERE, '..', '..', 'battle-orders', 'w4l5_orders.py')
def gen(flag): return subprocess.run([sys.executable, '-I', GEN, flag], capture_output=True, text=True, check=True).stdout
ORDERS_TS, SEAL_TS = gen('--ts'), gen('--seal-ts')
def rep(path, old, new):
    p = os.path.join(ROOT, path); s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
B = 'src/data/battleOrders.ts'
rep(B, """  { id: 'w4d48', text: "The wreck is safe. Hold it till the moon is high.", key: 'safe', others: ['still', 'free'] },
];
""", """  { id: 'w4d48', text: "The wreck is safe. Hold it till the moon is high.", key: 'safe', others: ['still', 'free'] },
];

""" + ORDERS_TS)
rep(B, """ * The Mirror Shoals since S-167, Siren Reef since S-176, Barnacle Wreck since S-188. */""",
       """ * The Mirror Shoals since S-167, Siren Reef since S-176, Barnacle Wreck since S-188, The Leviathan Deep since S-202. */""")
rep(B, """  'w4-l4': W4_L4_BATTLE_ORDERS,
};""", """  'w4-l4': W4_L4_BATTLE_ORDERS,
  'w4-l5': W4_L5_BATTLE_ORDERS,
};""")
rep(B, """  const bank = BATTLE_ORDER_BANKS[level.id];
  if (!bank || bank.length === 0) return null;
  const fresh = bank.filter((o) => !shownIds.includes(o.id));
  const pool = fresh.length > 0 ? fresh : bank;""", """  const bank = BATTLE_ORDER_BANKS[level.id];
  if (!bank || bank.length === 0) return null;
  // S-202: on the World 4 boss level the first order of a battle comes from the level's own cards.
  const own = BOSS_OWN_ORDER_COUNT[level.id];
  const source = own && shownIds.length === 0 ? bank.slice(0, own) : bank;
  const fresh = source.filter((o) => !shownIds.includes(o.id));
  const pool = fresh.length > 0 ? fresh : source;""")
R = 'src/data/riftSeal.ts'
rep(R, """/** Which passage a boss level's Seal uses. A level with no entry has no Seal. */
export const RIFT_SEALS: Partial<Record<LevelId, RiftSealPassage>> = {
  'w3-l6': THE_RIFT_FROZE,
};""", SEAL_TS + """
/** Which passage a boss level's Seal uses. A level with no entry has no Seal. */
export const RIFT_SEALS: Partial<Record<LevelId, RiftSealPassage>> = {
  'w3-l6': THE_RIFT_FROZE,
  'w4-l5': THE_DEEP_WENT_STILL,
};""")
print('S-202 patch applied')
