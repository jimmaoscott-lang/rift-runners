# S-292 (Claude, Dec 18): Skyport Docks battle orders and scout reports. Each World 6 report carries its own question
# (Mr. Scott, Dec 18: every report asked "What will come first?", so students hunted for the word after "first").
# Apply once after S-291. Usage: python3 s292_patch.py ROOT
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from rep import rep
R = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w6l1_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout

B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-292 (Claude, Dec 18): Skyport Docks battle orders, from docs/W6-L1-ORDERS.md (48, checked decodable for W6-L1 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w6l1_orders.py). The Sky Glider is \"the wing\", the Hover\n"
    "// Bot \"the bot\", the Rift Anchor \"the airport\". Do not change an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w5-l5': W5_L5_BATTLE_ORDERS,\n};", "  'w5-l5': W5_L5_BATTLE_ORDERS,\n  'w6-l1': W6_L1_BATTLE_ORDERS,\n};")

S = 'src/data/scoutReports.ts'
rep(R, S, """  /** The right answer to SCOUT_QUESTION: the word for the kind that comes first. */
  answer: string;
  /** The two wrong choices: kinds that come later in the same wave. */
  others: [string, string];""", """  /** S-292: this report's own question (from World 6). Without one the card asks SCOUT_QUESTION. */
  question?: string;
  /** S-292: the Spanish line shown under the question when Spanish help is on. */
  questionEs?: string;
  /** The right answer to the question (SCOUT_QUESTION: the word for the kind that comes first). */
  answer: string;
  /** The two wrong choices: other kinds, in the same wave unless the question asks which one will not come. */
  others: [string, string];""")
rep(R, S, "  blaze: 'fireelemental',\n  lord: 'ashtitan',\n};", "  blaze: 'fireelemental',\n  lord: 'ashtitan',\n  // S-292: World 6 Level 1.\n  wing: 'skyglider',\n  bot: 'hoverbot',\n  rock: 'rockcharger',\n};")
rep(R, S, """      named: ['ashtitan', 'fireelemental', 'obsidianknight', 'rockcharger', 'emberhound', 'lavadrake'] },
  ],
};""", """      named: ['ashtitan', 'fireelemental', 'obsidianknight', 'rockcharger', 'emberhound', 'lavadrake'] },
  ],
  // S-292 (Claude, Dec 18): Skyport Docks. Text source: docs/W6-L1-ORDERS.md. World 6 asks about order (sequence), and
  // each report asks its own question; no two reports in a row ask the same kind. The text never opens with the answer
  // and never says "first" or "last".
  'w6-l1': [
    { id: 'w6s02', wave: 2, question: 'What will come last?', questionEs: '¿Qué va a venir al final?',
      answer: 'bot', others: ['wing', 'hound'],
      text: 'The wing will glide in to start this wave. The hound pack and the blaze beast will run in next. A new bot will hum in at the end.',
      named: ['skyglider', 'emberhound', 'fireelemental', 'hoverbot'] },
    { id: 'w6s03', wave: 3, question: 'What will the shade follow?', questionEs: '¿Qué va a venir justo antes de «the shade»?',
      answer: 'hound', others: ['bot', 'wing'],
      text: 'The bot will lead this wave. Then the wing will glide in, and the hound pack will run in next. The shade will slip in at the end.',
      named: ['hoverbot', 'skyglider', 'emberhound', 'smokephantom'] },
    { id: 'w6s04', wave: 4, question: 'What will not come in this wave?', questionEs: '¿Qué no va a venir en esta ola?',
      answer: 'shade', others: ['wing', 'bot'],
      text: 'The rock beast will charge out to start. The wing and then the bot come next. The blaze beast is at the back.',
      named: ['rockcharger', 'skyglider', 'hoverbot', 'fireelemental'] },
    { id: 'w6s05', wave: 5, question: 'What will follow the bot?', questionEs: '¿Qué va a venir justo después de «the bot»?',
      answer: 'hound', others: ['shade', 'wing'],
      text: 'The wing will come at the back of this wave. The shade will slip out to start it. Then the bot will lead the hound pack in.',
      named: ['smokephantom', 'hoverbot', 'emberhound', 'skyglider'] },
    { id: 'w6s06', wave: 6, question: 'What will the rock beast follow?', questionEs: '¿Qué va a venir justo antes de «the rock beast»?',
      answer: 'bot', others: ['wing', 'hound'],
      text: 'The blaze beast will lead this wave. The wing will glide in next, and the bot will follow it. Then the rock beast will charge, and the hound pack will run in at the end.',
      named: ['fireelemental', 'skyglider', 'hoverbot', 'rockcharger', 'emberhound'] },
    { id: 'w6s07', wave: 7, question: 'What will follow the shade?', questionEs: '¿Qué va a venir justo después de «the shade»?',
      answer: 'rock', others: ['bot', 'blaze'],
      text: 'The hound pack will be at the end of this wave. The wing will glide in to start, and the bot will follow it. Then come the shade, the rock beast and the blaze beast.',
      named: ['skyglider', 'hoverbot', 'smokephantom', 'rockcharger', 'fireelemental', 'emberhound'] },
  ],
};""")

C = 'src/components/ScoutReportCard.tsx'
rep(R, C, "  const tokens = useMemo(() => scoutTokens(report.text), [report.text]);",
    "  const tokens = useMemo(() => scoutTokens(report.text), [report.text]);\n"
    "  // S-292: a report may carry its own question (World 6 on). Every word of it can be tapped to hear it.\n"
    "  const questionText = report.question ?? SCOUT_QUESTION;\n"
    "  const questionTokens = useMemo(() => scoutTokens(questionText), [questionText]);")
rep(R, C, """            <div className="font-reading">{SCOUT_QUESTION}</div>
            {spanishCaptions && (
              <div className="mt-0.5 font-reading text-xs font-medium text-cyan-200/90">
                ¿Qué va a venir primero?
              </div>
            )}""", """            <div className="font-reading" data-testid="scout-report-question">
              {questionTokens.map((tok, idx) =>
                tok.word === null ? (
                  <span key={idx}>{tok.text}</span>
                ) : (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => handleTapWord(tok.word!, null)}
                    className="inline rounded-md px-0.5 transition-colors cursor-pointer hover:bg-teal-400/20 hover:text-cyan-100 focus:outline-none focus:ring-2 focus:ring-cyan-300"
                  >
                    {tok.text}
                  </button>
                )
              )}
            </div>
            {spanishCaptions && (
              <div className="mt-0.5 font-reading text-xs font-medium text-cyan-200/90">
                {report.questionEs ?? '¿Qué va a venir primero?'}
              </div>
            )}""")
rep(R, C, "                    First up: <span className=\"underline\">{report.answer}</span>",
          "                    {report.question ? 'Answer' : 'First up'}: <span className=\"underline\">{report.answer}</span>")
print('S-292 applied')
