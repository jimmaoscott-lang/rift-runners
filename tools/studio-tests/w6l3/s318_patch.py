# S-318 (Claude, Dec 20): Cloud Deck battle orders and scout reports. Apply once after S-317.
# Usage: python3 s318_patch.py ROOT
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w6l3_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout

B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-318 (Claude, Dec 20): Cloud Deck battle orders, from docs/W6-L3-ORDERS.md (48, checked decodable for W6-L3 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w6l3_orders.py). The Cloud Ray is \"the ray\", the\n"
    "// Storm Mech \"the storm brute\", the Radar Tower \"the radar\", the level \"the base\", the Rift Anchor \"the beacon\".\n"
    "// Do not change an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w6-l2': W6_L2_BATTLE_ORDERS,\n};", "  'w6-l2': W6_L2_BATTLE_ORDERS,\n  'w6-l3': W6_L3_BATTLE_ORDERS,\n};")

S = 'src/data/scoutReports.ts'
rep(R, S, "  jet: 'jettrooper',\n  tank: 'riotmech',\n};", "  jet: 'jettrooper',\n  tank: 'riotmech',\n  // S-318: World 6 Level 3. On Cloud Deck \"brute\" is the Storm Mech (\"the storm brute\"); the key above still names\n  // the World 4 Barnacle Brute. Nothing reads this list (the pictures come from each report's own named list).\n  ray: 'cloudray',\n};")
rep(R, S, """      named: ['riotmech', 'skyglider', 'fireelemental', 'jettrooper', 'hoverbot', 'emberhound'] },
  ],
};""", """      named: ['riotmech', 'skyglider', 'fireelemental', 'jettrooper', 'hoverbot', 'emberhound'] },
  ],
  // S-318 (Claude, Dec 20): Cloud Deck. Text source: docs/W6-L3-ORDERS.md. Same rules as Hangar Nine: each report asks
  // its own question, no two in a row ask the same kind, the cards before Waves 2, 4 and 6 ask three different kinds,
  // four to six creatures in two to four sentences, never opening with the answer and never saying "first" or "last".
  'w6-l3': [
    { id: 'w6u02', wave: 2, question: 'What will the ray follow?', questionEs: '¿Qué va a venir justo antes de «the ray»?',
      answer: 'bot', others: ['jet', 'brute'],
      text: 'The jet will zoom out to start this wave, and the bot will hum in next. Then the ray will drift in. A new storm brute will march in at the end.',
      named: ['jettrooper', 'hoverbot', 'cloudray', 'stormmech'] },
    { id: 'w6u03', wave: 3, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'jet', others: ['wing', 'ray'],
      text: 'The tank will stomp in at the back of this wave. The storm brute will lead it. The ray will drift in next, and then the wing will glide in.',
      named: ['stormmech', 'cloudray', 'skyglider', 'riotmech'] },
    { id: 'w6u04', wave: 4, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'bot', others: ['brute', 'jet'],
      text: 'The ray will slip out to start this wave. The jet will follow it, and the storm brute will march in next. Then the bot will hum in to close it out.',
      named: ['cloudray', 'jettrooper', 'stormmech', 'hoverbot'] },
    { id: 'w6u05', wave: 5, question: 'What will follow the storm brute?', questionEs: '¿Qué va a venir justo después de «the storm brute»?',
      answer: 'ray', others: ['wing', 'tank'],
      text: 'The wing will be at the end of this wave. The tank will lead, and the storm brute will march in next. Then the ray will drift in.',
      named: ['riotmech', 'stormmech', 'cloudray', 'skyglider'] },
    { id: 'w6u06', wave: 6, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'wing', others: ['jet', 'tank'],
      text: 'The bot will hum in to start this wave. The ray will drift in next. Then the storm brute will march in, and the jet will follow it. The tank will stomp in at the end.',
      named: ['hoverbot', 'cloudray', 'stormmech', 'jettrooper', 'riotmech'] },
    { id: 'w6u07', wave: 7, question: 'What will the tank follow?', questionEs: '¿Qué va a venir justo antes de «the tank»?',
      answer: 'ray', others: ['wing', 'jet'],
      text: 'The storm brute will lead this wave, and the wing will glide in next. Then come the ray, the tank and the jet. The bot will close it out.',
      named: ['stormmech', 'skyglider', 'cloudray', 'riotmech', 'jettrooper', 'hoverbot'] },
  ],
};""")
print('S-318 applied')
