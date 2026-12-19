# S-308 (Claude, Dec 19): Hangar Nine battle orders and scout reports. Apply once after S-307.
# Usage: python3 s308_patch.py ROOT
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'w6l1'))
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w6l2_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout

B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-308 (Claude, Dec 19): Hangar Nine battle orders, from docs/W6-L2-ORDERS.md (48, checked decodable for W6-L2 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w6l2_orders.py). The Jet Trooper is \"the jet\", the\n"
    "// Riot Mech \"the tank\", the hangar \"the base\", the Rift Anchor \"the radar post\". Do not change an order, key or\n"
    "// choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w6-l1': W6_L1_BATTLE_ORDERS,\n};", "  'w6-l1': W6_L1_BATTLE_ORDERS,\n  'w6-l2': W6_L2_BATTLE_ORDERS,\n};")

S = 'src/data/scoutReports.ts'
rep(R, S, "  rock: 'rockcharger',\n};", "  rock: 'rockcharger',\n  // S-308: World 6 Level 2.\n  jet: 'jettrooper',\n  tank: 'riotmech',\n};")
rep(R, S, """      named: ['skyglider', 'hoverbot', 'smokephantom', 'rockcharger', 'fireelemental', 'emberhound'] },
  ],
};""", """      named: ['skyglider', 'hoverbot', 'smokephantom', 'rockcharger', 'fireelemental', 'emberhound'] },
  ],
  // S-308 (Claude, Dec 19): Hangar Nine. Text source: docs/W6-L2-ORDERS.md. Each report asks its own question; no two
  // in a row ask the same kind, and the three cards a student sees (before Waves 2, 4 and 6) ask three different kinds.
  // Four to six creatures and two to four sentences, so a student can hide the report and answer from memory (the
  // scout report bonus, S-302). The text never opens with the answer and never says "first" or "last".
  'w6-l2': [
    { id: 'w6t02', wave: 2, question: 'What will the jet follow?', questionEs: '¿Qué va a venir justo antes de «the jet»?',
      answer: 'bot', others: ['wing', 'tank'],
      text: 'The wing will glide in to start this wave, and the bot will hum in next. Then a jet will zoom in. A new tank will stomp in at the end.',
      named: ['skyglider', 'hoverbot', 'jettrooper', 'riotmech'] },
    { id: 'w6t03', wave: 3, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'wing', others: ['jet', 'hound'],
      text: 'The blaze beast will be at the back of this wave. The tank will lead it. The jet will zoom in next, and then the hound pack will run in.',
      named: ['riotmech', 'jettrooper', 'emberhound', 'fireelemental'] },
    { id: 'w6t04', wave: 4, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'wing', others: ['tank', 'bot'],
      text: 'The jet will zoom out to start this wave. The bot will follow it, and the tank will stomp in next. Then the wing will glide in to close it out.',
      named: ['jettrooper', 'hoverbot', 'riotmech', 'skyglider'] },
    { id: 'w6t05', wave: 5, question: 'What will follow the tank?', questionEs: '¿Qué va a venir justo después de «the tank»?',
      answer: 'jet', others: ['blaze', 'hound'],
      text: 'The hound pack will be at the end of this wave. The blaze beast will lead, and the tank will stomp in next. Then the jet will zoom in.',
      named: ['fireelemental', 'riotmech', 'jettrooper', 'emberhound'] },
    { id: 'w6t06', wave: 6, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'blaze', others: ['wing', 'hound'],
      text: 'The bot will hum in to start this wave. The jet will zoom in next. Then the tank will stomp in, and the wing will follow it. The hound pack will run in at the end.',
      named: ['hoverbot', 'jettrooper', 'riotmech', 'skyglider', 'emberhound'] },
    { id: 'w6t07', wave: 7, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'hound', others: ['bot', 'jet'],
      text: 'The tank will lead this wave, and the wing will glide in next. Then come the blaze beast, the jet and the bot. The hound pack will close it out.',
      named: ['riotmech', 'skyglider', 'fireelemental', 'jettrooper', 'hoverbot', 'emberhound'] },
  ],
};""")
print('S-308 applied')
