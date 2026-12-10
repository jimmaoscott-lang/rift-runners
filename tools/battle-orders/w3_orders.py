# S-146: the 48 W3-L5 battle orders (docs/W3-ORDERS-AND-SEAL.md section 1) with the word hidden in the check and the
# two other choices. Claude's picks (Dec 10): the key is the place, target or a lock-pattern word; the other two are
# the same kind of word (sound-alikes where possible), taken only from words already in this bank (so every choice
# decodes at W3-L5 and has a clip). Run: python3 -I w3_orders.py OUT.ts   (writes the TypeScript bank and checks it)
import re, sys, json
ORDERS = [
 ("Hold the bridge.", "bridge", "ridge", "ledge"),
 ("Stop the troll at the gate.", "gate", "bend", "ridge"),
 ("Lock the gate. Lock it twice.", "twice", "fast", "back"),
 ("Set a Spike Pit at the bend.", "bend", "gate", "cliff"),
 ("Spot the imp in the mist.", "imp", "troll", "bat"),
 ("Strike it fast, then step back.", "strike", "smash", "chase"),
 ("Smash the ice on the bridge.", "ice", "rock", "stone"),
 ("Crush them at the ledge.", "ledge", "ridge", "bridge"),
 ("Block the path with stone.", "stone", "rock", "flame"),
 ("Trap the pack on the ledge.", "trap", "chase", "stun"),
 ("Drive them back to the cliff.", "cliff", "gate", "bend"),
 ("Stun the troll, then strike.", "stun", "trap", "chase"),
 ("Hit the troll with flame.", "flame", "stone", "rock"),
 ("Shake it off. Get back in line.", "line", "bend", "ridge"),
 ("Scan the cliff on the left.", "scan", "spot", "stun"),
 ("Chase them up the ridge.", "ridge", "bridge", "ledge"),
 ("Fling a rock at the imp.", "rock", "stone", "flame"),
 ("Slice them at the bridge.", "slice", "smash", "crush"),
 ("Get set for the big one.", "big", "next", "old"),
 ("That troll is huge. Hit it twice.", "huge", "wild", "cold"),
 ("The imp is fast. Hit it fast.", "imp", "troll", "bat"),
 ("Shut the gap on the left.", "gap", "gate", "path"),
 ("Hold fast. Help is on the ridge.", "help", "ice", "rock"),
 ("Stretch the line to the cliff.", "stretch", "split", "strap"),
 ("Split them at the bend.", "split", "splash", "slice"),
 ("Splash the path with flame.", "splash", "split", "spring"),
 ("Strap in. It is time.", "strap", "step", "spring"),
 ("Hold the ridge to the end.", "end", "gate", "left"),
 ("Most of them will hit the left.", "left", "bridge", "gate"),
 ("Find the gap and shut it.", "find", "mind", "scan"),
 ("Mind the ice on the ridge.", "mind", "find", "spot"),
 ("Not one of them will get past.", "past", "back", "in"),
 ("Old plan. Trap them at the ledge.", "old", "cold", "big"),
 ("Since the gate is shut, hold the bridge.", "shut", "cold", "huge"),
 ("Strike the troll, then the imp.", "imp", "bat", "rock"),
 ("The wind is cold. The line is strong.", "cold", "wild", "fast"),
 ("Strong strike. Next one.", "strong", "nice", "wild"),
 ("Nice strike. Get the next one.", "nice", "wild", "strong"),
 ("Wild shot. Set up the next one.", "wild", "nice", "strong"),
 ("Spring the trap.", "spring", "split", "splash"),
 ("Scrape the ice off the bridge.", "scrape", "smash", "crush"),
 ("Fling the stone off the ledge.", "fling", "block", "smash"),
 ("Strike the bat on the wing.", "bat", "imp", "troll"),
 ("Bolt the gate and hold it.", "bolt", "block", "lock"),
 ("Spot the gap, then shut it.", "spot", "scan", "find"),
 ("Pack them in at the bend.", "pack", "lock", "block"),
 ("Kind of a mess. Hold the line.", "kind", "mind", "find"),
 ("Hit the troll in the back.", "back", "gate", "end"),
]
words = lambda t: re.findall(r"[A-Za-z]+", t)
bank = {w.lower() for t, *_ in ORDERS for w in words(t)}
items = []
for i, (text, key, d1, d2) in enumerate(ORDERS, 1):
    ws = [w.lower() for w in words(text)]
    assert ws.count(key) >= 1, (i, key)
    for d in (d1, d2):
        assert d in bank, (i, d, 'not in bank')
        assert d not in ws, (i, d, 'already in the order')
    assert len({key, d1, d2}) == 3
    assert 3 <= len(ws) <= 8, (i, len(ws))
    items.append({"id": f"w3o{i:02d}", "text": text, "key": key, "others": [d1, d2]})
assert len(items) == 48
out = ["// S-146 (Claude, Dec 10, 2026): World 3 battle orders, from docs/W3-ORDERS-AND-SEAL.md section 1 (48, checked",
       "// decodable for W3-L5 with tools/word_plan/check_passages.py). key = the word hidden in the check; others = the two",
       "// wrong choices. Do not change an order, key or choice without Claude.",
       "export const W3_BATTLE_ORDERS: BattleOrder[] = ["]
for it in items:
    out.append(f"  {{ id: '{it['id']}', text: {json.dumps(it['text'])}, key: '{it['key']}', others: ['{it['others'][0]}', '{it['others'][1]}'] }},")
out.append("];")
open(sys.argv[1], 'w').write("\n".join(out) + "\n")
print(len(items), 'orders; distinct choice words:', len({it['key'] for it in items} | {o for it in items for o in it['others']}))
