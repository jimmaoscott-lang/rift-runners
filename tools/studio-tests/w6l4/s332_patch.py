# S-332 (Claude, Dec 20): Storm Gantry battle orders and scout reports. Apply once after S-331.
# Usage: python3 s332_patch.py ROOT
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w6l4_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout

B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-332 (Claude, Dec 20): Storm Gantry battle orders, from docs/W6-L4-ORDERS.md (48, checked decodable for W6-L4 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w6l4_orders.py). The Airship is \"the airship\", the\n"
    "// Hornet Drone \"the hornet\", the Missile Silo \"the silo\", the Rift Anchor \"the storm rod\" or \"the rod\", the level\n"
    "// \"the gantry\" or \"the base\". Do not change an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w6-l3': W6_L3_BATTLE_ORDERS,\n};", "  'w6-l3': W6_L3_BATTLE_ORDERS,\n  'w6-l4': W6_L4_BATTLE_ORDERS,\n};")

S = 'src/data/scoutReports.ts'
rep(R, S, "  ray: 'cloudray',\n};", "  ray: 'cloudray',\n  // S-332: World 6 Level 4.\n  airship: 'airship',\n  hornet: 'gundrone',\n};")
rep(R, S, """      named: ['stormmech', 'skyglider', 'cloudray', 'riotmech', 'jettrooper', 'hoverbot'] },
  ],
};""", """      named: ['stormmech', 'skyglider', 'cloudray', 'riotmech', 'jettrooper', 'hoverbot'] },
  ],
  // S-332 (Claude, Dec 20): Storm Gantry. Text source: docs/W6-L4-ORDERS.md. Same rules as Cloud Deck: each report asks
  // its own question, no two in a row ask the same kind, the cards before Waves 2, 4 and 6 ask three different kinds,
  // four to six creatures in two to four sentences, never opening with the answer and never saying "first" or "last".
  // The Hornet Drone is "the hornet".
  'w6-l4': [
    { id: 'w6v02', wave: 2, question: 'What will the storm brute follow?', questionEs: '¿Qué va a venir justo antes de «the storm brute»?',
      answer: 'hornet', others: ['jet', 'airship'],
      text: 'The jet will zoom out to start this wave, and the hornet will buzz in next. Then the storm brute will march in. A new airship will float in at the end.',
      named: ['jettrooper', 'gundrone', 'stormmech', 'airship'] },
    { id: 'w6v03', wave: 3, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'jet', others: ['ray', 'tank'],
      text: 'The tank will stomp in at the back of this wave. The airship will lead it. The hornet will buzz in next, and then the ray will drift in.',
      named: ['airship', 'gundrone', 'cloudray', 'riotmech'] },
    { id: 'w6v04', wave: 4, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'bot', others: ['airship', 'brute'],
      text: 'The hornet will buzz out to start this wave. The storm brute will follow it, and the airship will float in next. Then the bot will hum in to close it out.',
      named: ['gundrone', 'stormmech', 'airship', 'hoverbot'] },
    { id: 'w6v05', wave: 5, question: 'What will follow the airship?', questionEs: '¿Qué va a venir justo después de «the airship»?',
      answer: 'ray', others: ['hornet', 'tank'],
      text: 'The hornet will be at the end of this wave. The tank will lead, and the airship will float in next. Then the ray will drift in.',
      named: ['riotmech', 'airship', 'cloudray', 'gundrone'] },
    { id: 'w6v06', wave: 6, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'ray', others: ['jet', 'tank'],
      text: 'The storm brute will march out to start this wave. The airship will float in next. Then the hornet will buzz in, and the jet will follow it. The tank will stomp in at the end.',
      named: ['stormmech', 'airship', 'gundrone', 'jettrooper', 'riotmech'] },
    { id: 'w6v07', wave: 7, question: 'What will the bot follow?', questionEs: '¿Qué va a venir justo antes de «the bot»?',
      answer: 'brute', others: ['ray', 'hornet'],
      text: 'The airship will lead this wave, and the hornet will buzz in next. Then come the ray, the storm brute and the bot. The tank will close it out.',
      named: ['airship', 'gundrone', 'cloudray', 'stormmech', 'hoverbot', 'riotmech'] },
  ],
};""")
print('S-332 applied')
