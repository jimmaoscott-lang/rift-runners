"""S-364 (Claude, Dec 22): Overlord Spire scout reports. Apply once after S-363. Text source: docs/W6-L5-ORDERS-AND-SEAL.md
section 2. Usage: python3 -I s364_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
S = 'src/data/scoutReports.ts'
rep(R, S, "  airship: 'airship',\n  hornet: 'gundrone',\n};", "  airship: 'airship',\n  hornet: 'gundrone',\n  // S-364: World 6 Level 5.\n  escort: 'gunship',\n  overlord: 'overlord',\n};")
rep(R, S, """      named: ['airship', 'gundrone', 'cloudray', 'stormmech', 'hoverbot', 'riotmech'] },
  ],
};""", """      named: ['airship', 'gundrone', 'cloudray', 'stormmech', 'hoverbot', 'riotmech'] },
  ],
  // S-364 (Claude, Dec 22): Overlord Spire. Text source: docs/W6-L5-ORDERS-AND-SEAL.md section 2. Same rules as Storm
  // Gantry. The Escort Gunship is "the escort", the Skyport Overlord "the overlord". Wave 7 has two texts that share one
  // question and one answer: the overlord comes only when the locks are full (final: true).
  'w6-l5': [
    { id: 'w6x02', wave: 2, question: 'What will the escort follow?', questionEs: '¿Qué va a venir justo antes de «the escort»?',
      answer: 'tank', others: ['jet', 'ray'],
      text: 'The jet will zoom out to start this wave. The tank will stomp in next, and then the escort will fly in. A ray will drift in at the end.',
      named: ['jettrooper', 'riotmech', 'gunship', 'cloudray'] },
    { id: 'w6x03', wave: 3, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'tank', others: ['bot', 'hornet'],
      text: 'The bot will hum in at the end of this wave. The storm brute will lead it. Then the hornet will buzz in, and the escort will follow it.',
      named: ['stormmech', 'gundrone', 'gunship', 'hoverbot'] },
    { id: 'w6x04', wave: 4, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'jet', others: ['airship', 'tank'],
      text: 'The ray will drift out to start this wave. Then a big airship will float in. The tank will stomp in next, and the jet will zoom in to close it out.',
      named: ['cloudray', 'airship', 'riotmech', 'jettrooper'] },
    { id: 'w6x05', wave: 5, question: 'What will follow the storm brute?', questionEs: '¿Qué va a venir justo después de «the storm brute»?',
      answer: 'hornet', others: ['escort', 'wing'],
      text: 'The escort will fly out to start this wave. The storm brute will march in next. Then the hornet will buzz in, and the wing will glide in at the end.',
      named: ['gunship', 'stormmech', 'gundrone', 'skyglider'] },
    { id: 'w6x06', wave: 6, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'jet', others: ['tank', 'bot'],
      text: 'The airship will lead this wave, and the ray will drift in next. The tank and the hornet will follow. The bot will hum in at the end.',
      named: ['airship', 'cloudray', 'riotmech', 'gundrone', 'hoverbot'] },
    { id: 'w6x07', wave: 7, question: 'What will the airship follow?', questionEs: '¿Qué va a venir justo antes de «the airship»?',
      answer: 'brute', others: ['escort', 'hornet'],
      text: 'The escort will fly out to start this wave, and the storm brute will march in next. Then come the airship and the hornet. The jet will zoom in at the end.',
      named: ['gunship', 'stormmech', 'airship', 'gundrone', 'jettrooper'] },
    { id: 'w6x07b', wave: 7, final: true, question: 'What will the airship follow?', questionEs: '¿Qué va a venir justo antes de «the airship»?',
      answer: 'brute', others: ['escort', 'hornet'],
      text: 'The escort will fly out to start this wave, and the storm brute will march in next. Then come the airship and the hornet. The overlord will rise up, and the jet will zoom in right behind it.',
      named: ['gunship', 'stormmech', 'airship', 'gundrone', 'overlord', 'jettrooper'] },
  ],
};""")
print('S-364 applied')
