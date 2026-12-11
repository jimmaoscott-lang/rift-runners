# S-167 (Claude, Dec 11): The Mirror Shoals' battle orders. Usage: python3 -I s167_patch.py ROOT (after S-166)
import os, subprocess, sys
ROOT = sys.argv[1]
RR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
ts = subprocess.run([sys.executable, '-I', os.path.join(RR, 'tools/battle-orders/w4l2_orders.py'), '--ts'],
                    capture_output=True, text=True, check=True).stdout.rstrip('\n')
p = os.path.join(ROOT, 'src/data/battleOrders.ts')
s = open(p, encoding='utf-8').read()
old = """/** Which orders a level draws from. Stormspire Keep has its own bank since S-149, Saltglass Shore since S-160. */
export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {
  'w3-l5': W3_BATTLE_ORDERS,
  'w3-l6': W3_L6_BATTLE_ORDERS,
  'w4-l1': W4_L1_BATTLE_ORDERS,
};"""
new = """// S-167 (Claude, Dec 11, 2026): The Mirror Shoals' own battle orders, from docs/W4-L2-ORDERS.md (48, checked decodable
// for W4-L2 with tools/word_plan/check_passages.py; keys from tools/battle-orders/w4l2_orders.py). The Mirror Crab is
// "the glass beast" (crab fails the classroom-safe check) and the Deep Lurker "the big beast" or "the big one" (lurk
// has ur, not taught yet). Do not change an order, key or choice without Claude.
""" + ts + """

/** Which orders a level draws from. Stormspire Keep has its own bank since S-149, Saltglass Shore since S-160,
 * The Mirror Shoals since S-167. */
export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {
  'w3-l5': W3_BATTLE_ORDERS,
  'w3-l6': W3_L6_BATTLE_ORDERS,
  'w4-l1': W4_L1_BATTLE_ORDERS,
  'w4-l2': W4_L2_BATTLE_ORDERS,
};"""
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('patched')
