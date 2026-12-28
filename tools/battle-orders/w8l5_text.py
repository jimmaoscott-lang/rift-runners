"""W8-L5 Heart of the Rift: every line a student reads, in one place (Claude, Dec 28, W8-L5 brief). Writes docs/W8-L5-ORDERS.md and checks it.
Battle orders (48, 12 a lock; the key is a pool word of its lock), story cards (8 parts, one question each), scout reports (6 plus the
second Wave 7 text), Intel and tower cards, rule card lines, and the last Rift Seal in three lengths with its questions.
Run: python3 -I tools/battle-orders/w8l5_text.py [--write]   then: python3 tools/word_plan/check_passages.py docs/W8-L5-ORDERS.md
"""
import json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
LOCKS = ['beats', 'ends', 'latin', 'greek']
LOCK_NAME = {'beats': 'Words in beats (World 6)', 'ends': 'Endings and prefixes (World 7)', 'latin': 'Latin parts (World 8)', 'greek': 'Greek parts (World 8)'}
ORDERS = [
 ('The photon fortress can reach each part of the road.', 'fortress', ['starlight', 'sunrise']),
 ('A champion is a monster in a thick coat.', 'monster', ['giant', 'fortress']),
 ('Rescue the camp. Stop the leader of the swarm first.', 'rescue', ['remember', 'understand']),
 ('This is the last battle, so spend your cash.', 'battle', ['rescue', 'struggle']),
 ('Did the crew struggle with the last wave? Just a bit.', 'struggle', ['battle', 'rescue']),
 ('Remember that a moth can jam a tower by the road.', 'remember', ['understand', 'rescue']),
 ('"I do not understand why the pit has a beat," the scout said.', 'understand', ['remember', 'rescue']),
 ('"Each planet has a heart," the biologist said. "Not like this one."', 'planet', ['monster', 'volcano']),
 ('The champions sound like a thunderstorm when they march.', 'thunderstorm', ['volcano', 'battle']),
 ('A giant beast is slow, so each shot counts.', 'giant', ['final', 'secret']),
 ('The final wave comes from the west, the east and the pit.', 'final', ['secret', 'giant']),
 ('The scouts can see the road by starlight.', 'starlight', ['sunrise', 'energy']),
 ('A nova is powerful, but it takes time to load.', 'powerful', ['invisible', 'unexpected']),
 ('Be fearless, but keep some cash for the final wave.', 'fearless', ['powerful', 'invisible']),
 ('The heart comes up out of the darkness of the pit.', 'darkness', ['explosion', 'adventure']),
 ('Suddenly the east rift began to glow.', 'suddenly', ['instantly', 'slowly']),
 ('Do not completely fill the west side with towers.', 'completely', ['suddenly', 'quickly']),
 ('Save the strongest tower for the last road.', 'strongest', ['fastest', 'biggest']),
 ('"The drum stopped," the scout said. "That was not a drum."', 'stopped', ['started', 'landed']),
 ('Get set for an unexpected turn when the heart is hurt.', 'unexpected', ['invisible', 'uneven']),
 ('Reconnect the radar, or a shade will slip past.', 'reconnect', ['replace', 'recharge']),
 ('A shade can disappear in the mist.', 'disappear', ['reappear', 'reconnect']),
 ('This is the last adventure, so make it a good one.', 'adventure', ['explosion', 'battle']),
 ('The radar can find an invisible beast.', 'invisible', ['unexpected', 'unhappy']),
 ('Two roads connect and make one last road.', 'connect', ['combine', 'communicate']),
 ('Construct a fortress where it can see the whole road.', 'construct', ['connect', 'inspect']),
 ('The captain gave one command: hold the last road.', 'command', ['report', 'signal']),
 ('Combine a slow ring with a nova.', 'combine', ['connect', 'compare']),
 ('The west side and the east side communicate by flag.', 'communicate', ['connect', 'transmit']),
 ('A plan is incomplete with no tower that can hit the sky.', 'incomplete', ['impossible', 'invisible']),
 ('"This is impossible," the new scout said. "So was the last world," the captain said.', 'impossible', ['incomplete', 'invisible']),
 ('Inspect the road by the pit. The heart will come that way.', 'inspect', ['construct', 'explore']),
 ('Do not interrupt the photon fortress. It needs time to load.', 'interrupt', ['inspect', 'construct']),
 ('Each champion must cross the intersection, so build close to it.', 'intersection', ['volcano', 'planet']),
 ('Transmit your report before the next wave.', 'transmit', ['expand', 'inspect']),
 ('The crack will expand each time you hit the heart.', 'expand', ['explode', 'disappear']),
 ('The telescope shows which rift is open.', 'telescope', ['microscope', 'telegraph']),
 ('A telegraph from the east side had one word: moths!', 'telegraph', ['telescope', 'photograph']),
 ('The heart can not teleport, so it must stay on the road.', 'teleport', ['communicate', 'disappear']),
 ('"Is the fortress automatic?" the scout asked. "No," the cook said. "It runs on beans."', 'automatic', ['invisible', 'incomplete']),
 ('Photon light can hurt the heart.', 'photon', ['neon', 'radar']),
 ('Take one photograph of the pit and then step back.', 'photograph', ['video', 'telegram']),
 ('You will not need a microscope to see the heart.', 'microscope', ['telescope', 'camera']),
 ('The microphone picked up a slow beat in the pit.', 'microphone', ['telegraph', 'radar']),
 ('The biologist will not pet a champion. We did not ask this time.', 'biologist', ['captain', 'scout']),
 ('"This rock is new to geology," the scout said. "It hums."', 'geology', ['biology', 'geography']),
 ('A null swarm is so fast that it would break a speedometer.', 'speedometer', ['thermometer', 'telescope']),
 ('The thermometer shows that the pit is subzero.', 'thermometer', ['speedometer', 'microscope']),
]
# Story cards: (title, lock, [sentences], kind, question, right, [two wrong])
STORY = [
 ('Part 1. The first rift', 'beats', ['Do you remember the first rift?', 'It opened in the thorn woods on a quiet night, and a monster with a crown of thorns came out.', 'We had a map, a lamp and four towers.', 'It was the first battle for each one of us.'],
  'inference', 'What can you tell about the runners? They were ...', 'new', ['famous', 'late']),
 ('Part 2. Under the ground', 'ends', ['The next rift took us down to a dark foundry under the ground.', 'A beast with a thick coat of metal stopped each shot we tried.', 'Suddenly the captain held up a hand.', '"Look first," the captain said. "Then pick a tower."'],
  'cause', 'Why did the captain stop the crew? The first towers did not ...', 'work', ['land', 'glow']),
 ('Part 3. The high pass', 'latin', ['Then we went up into the ice.', 'It was impossible to see past the end of my hand.', 'A dragon landed on the road, and we had to interrupt it before its breath could freeze the camp.', '"Keep the lamp lit," the captain said, and we did.'],
  'inference', 'Why was it hard to see in the high pass? There was too much ...', 'snow', ['smoke', 'sand']),
 ('Part 4. The drowned coast', 'greek', ['At the coast, whole towns had sunk under the sea.', 'The biologist watched the waves with a telescope each morning.', 'One day a wave came up and did not go back down.', 'Then it blinked.'],
  'inference', 'What did the biologist see? It was not a wave. It was a ...', 'beast', ['boat', 'storm']),
 ('Part 5. The hot road', 'beats', ['The road to the volcano was so hot that it melted my boots.', 'A giant stood up from the forge, and ash came down like rain.', '"At least it is not cold," the cook said.', 'The whole crew groaned, and then we got back to work.'],
  'purpose', 'Why did the cook joke? To give the crew some ...', 'hope', ['food', 'rest']),
 ('Part 6. The sky fortress', 'ends', ['Next we went up past the clouds.', 'The sky fortress had powerful jets at each gate, and invisible beasts hid in the mist.', 'The strongest tower we had could not hit one of them.', 'Then a scout switched on the radar.'],
  'main idea', 'What did the runners learn? Even a strong tower must be able to ...', 'see', ['fly', 'hide']),
 ('Part 7. The quiet vault', 'latin', ['The vault was the quiet part of the trip.', 'We had time to explore each room and inspect each old stone.', 'Then the keeper stood up from its throne and turned to sand.', 'How do you fight sand? With light.'],
  'word meaning', 'The crew had time to inspect each stone. So they ... at each one.', 'looked', ['laughed', 'aimed']),
 ('Part 8. The pit', 'greek', ['Now we are at the core, where each rift began.', 'The biologist let a microphone down into the pit on a long rope.', 'It did not pick up wind, and it did not pick up a drum.', 'It picked up a beat, and the beat is getting faster.'],
  'inference', 'What can you tell about the thing in the pit? It is ...', 'alive', ['empty', 'frozen']),
]
REPORTS = [
 ('2', 'which way (the rule of the level)', 'The west rift is dark now, and the scouts see a new glow on the other side of the pit. Moths and a jet or two are close. A champion stands behind them. "Not one step past the camp," the captain said.',
  'Which rift will open next? The ... rift.', 'east', ['west', 'middle']),
 ('3', 'what the speaker means', 'The wave will come from the west rift. A glass drake or two will fly low over the road, and a hydra is right behind. "Hit a hydra once and you are not finished," the scout said.',
  'What does the scout mean? One hydra turns into ... beasts.', 'three', ['stone', 'slow']),
 ('4', 'what it is', 'It is quiet in the west. The radar shows a lot of shapes at the east rift. The scout looked and looked. "I see a champion," the scout said. "The radar sees a crowd."',
  'What can you tell about the other shapes? They are ...', 'hidden', ['asleep', 'broken']),
 ('5', 'why they do it', 'The wave will come from the west rift. A moth swarm will lead, and a champion or two will follow right behind it. "First the tower goes dark, and then they stroll past," the captain said.',
  'What is the job of the moths? To ... the champions.', 'help', ['fight', 'slow']),
 ('6', 'what the speaker means', 'Last night just one rift had a glow. Tonight the scouts do not need a lamp on the west side or on the east side. "Which rift do I watch?" the new scout asked. "Yes," the captain said.',
  'How many rifts will open? You can tell it will be ...', 'two', ['one', 'three']),
 ('7 (locks full)', 'which one', 'The two rifts at the edge are open, but the scouts look the other way. The beat in the pit is fast now, and the rock shakes. "I have crossed the whole world for this," the captain said.',
  'What will come up out of the pit? The ...', 'heart', ['hydra', 'camp']),
 ('7 (locks not full)', 'which one', 'The two rifts at the edge are open, but the scouts look the other way. The beat in the pit is still slow and far down. "Keep at it," the captain said. "It will come up."',
  'What will come up out of the pit? The ...', 'heart', ['hydra', 'camp']),
]
CARDS = [
 ('The Heart of the Rift', 'The beast that opens each rift. It comes up out of the pit in the final wave. It is huge and slow, and a thick shell stops most of each shot. When it is hurt, it sends for help: champions march out of the west rift and the east rift. A photon blast goes past the shell. Keep some towers on the last road for the champions.'),
 ('Rift Champion', 'The strongest beast that fights for the heart. A slow ring gives each tower more time to hit it. It has a thick coat and a shell, so most shots do not hurt it much. A zap, a beam or a photon blast goes past the shell.'),
 ('Photon Fortress', 'It can reach the whole road from one spot. It takes a long time to load, and then one wide blast lands on the leader. No coat and no shell can stop it. You can build just one, so pick the spot with care.'),
 ('Dawn Fortress (specialty)', 'A much wider blast, and it loads a bit faster.'),
 ('Final Light (specialty)', 'One huge blast on a tight spot. It hits the heart hard.'),
]
RULE_LINES = [('The road so far', 'A story has parts. Think back to the last part before you begin the next one.', 'Una historia tiene partes. Recuerda la parte anterior antes de empezar la siguiente.'),
              ('Look back', 'You can look back at the story to find the answer.', 'Puedes volver a la historia para buscar la respuesta.')]
SEAL = {
 'Short': ['Two rifts glowed at the edge of the core.', 'Then the heart of the rift came up out of the darkness of the pit.', 'It was completely dark, with one bright crack down the middle.', 'One blast of photon light hit the crack, and the heart broke like glass.', 'The rifts went dark, and the long road was quiet at last.'],
 'Normal': ['We came to the core before sunrise, and no one spoke.', 'Two rifts glowed at the edge, one in the west and one in the east.', 'Between them lay a pit so deep that no light could reach the bottom.', 'All day the swarms came down the road, and all day the towers held.', 'Then the ground shook, and the heart of the rift came up out of the pit.', 'It was completely dark, with one bright crack down the middle.', 'One blast of photon light hit the crack, and the heart broke like glass.', 'The rifts went dark, and the long road was quiet at last.'],
 'Long': ['We came to the core before sunrise, and no one spoke.', 'Two rifts glowed at the edge, one in the west and one in the east.', 'Between them lay a pit so deep that no light could reach the bottom.', 'All day the swarms came down the road, and all day the towers held.', 'Then the ground shook, and the heart of the rift came up out of the pit.', 'It was completely dark, with one bright crack down the middle.', 'When a shot hurt it, champions marched out to protect it.', 'One blast of photon light hit the crack, and the heart broke like glass.', 'The rifts went dark, and the long road was quiet at last.', 'Then the telegraph began to click.', 'It had just three words for us: "Come home, runners."', 'The sun came up on a quiet world, and we took the long road back.'],
}
SEAL_Q = {
 'Short': [(1, 'edge', ['top', 'end']), (2, 'darkness', ['ground', 'mist']), (4, 'glass', ['stone', 'ice'])],
 'Normal': [(1, 'sunrise', ['sunset', 'midnight']), (4, 'held', ['fell', 'hummed']), (6, 'bright', ['wide', 'jagged']), (8, 'quiet', ['safe', 'empty'])],
 'Long': [(1, 'spoke', ['slept', 'moved']), (4, 'towers', ['scouts', 'traps']), (7, 'protect', ['rescue', 'follow']), (10, 'telegraph', ['microphone', 'radar']), (12, 'back', ['north', 'inland'])],
}
BAN = (r'\bgun|\bfire|shield|\bmech\b|missile|\bdrone\b|arrow|guard|\bhalf\b|laser|prism|crystal|spire|mirror|field|armor|\barc\b|\bsmall|\bsix\b|\bbomb|\bread\b|\bas\b|\bput\b|nothing|[\u2014\u2013\u201c\u201d\u2018\u2019]')
low = lambda t: re.findall(r"[a-z']+", t.lower())
def blank(s, key):
    out = [re.sub(r"[A-Za-z']+", '___', tok) if low(tok) == [key] else tok for tok in s.split(' ')]; assert ' '.join(out).count('___') == 1, (s, key); return ' '.join(out)
def vowel_ok(ws, key, others, where):
    i = ws.index(key)
    if i and ws[i - 1] in ('a', 'an'): assert len({x[0] in 'aeiou' for x in [key, *others]}) == 1, (where, 'a or an gives it away')
def check():
    lv = next(x for x in json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json')))['levels'] if x['id'] == 'w8-boss')
    lock = {e['w']: e['pattern'] for e in lv['realWords']}
    assert len(ORDERS) == 48 == len({k for _, k, _ in ORDERS})
    for i, (t, k, o) in enumerate(ORDERS, 1):
        ws = low(t); assert lock.get(k) == LOCKS[(i - 1) // 12], (i, k); assert ws.count(k) == 1 and not set(o) & set(ws) and len({k, *o}) == 3, (i, t); vowel_ok(ws, k, o, i); assert not re.search(BAN, t.lower()), (i, t)
    for n, (ti, lk, ss, kind, q, a, o) in enumerate(STORY, 1):
        ws = low(' '.join(ss)); own = sorted({w for w in ws if lock.get(w) == lk}); al = sorted({w for w in ws if w in lock})
        assert own, (n, 'no word of its lock'); assert 26 <= len(ws) <= 48, (n, len(ws)); assert len({a, *o}) == 3 and a not in ws, (n, a); assert not re.search(BAN, ' '.join(ss + [q]).lower()), n
        print('story', n, len(ws), 'words, own lock', own, 'all', al, kind)
    for w, kind, t, q, a, o in REPORTS:
        assert a not in low(t) or w.startswith('6'), (w, a, 'the answer is in the report'); assert '"' in t, w; assert not re.search(BAN, (t + q).lower()), (w, re.search(BAN, (t + q).lower()))
    for n, t in CARDS: assert not re.search(BAN, t.lower()), (n, re.search(BAN, t.lower()))
    for L, ss in SEAL.items():
        print('seal', L, sum(len(low(s)) for s in ss), 'words', len(ss), 'sentences')
        for i, k, o in SEAL_Q[L]: ws = low(ss[i - 1]); assert ws.count(k) == 1 and not set(o) & set(low(' '.join(ss))), (L, i, k, o); vowel_ok(ws, k, o, L)
def write():
    C, E = '<!-- check: w8-boss -->', '<!-- end check -->'; L = []
    a = L.append
    a('# W8-L5 Heart of the Rift: battle orders, story cards, scout reports, card text and the last Rift Seal (draft)\n')
    a('Written December 28, 2026 (Claude), with the [W8-L5 brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L5.md). Built by `tools/battle-orders/w8l5_text.py` (edit the tool, never this file) and checked with `tools/word_plan/check_passages.py` at level `w8-boss`.\n')
    a('Names on the cards: the Heart of the Rift is "the heart", the Rift Champion "the champion", the Photon Fortress "the photon fortress" or "the fortress", the pit "the pit", the two rifts "the west rift" and "the east rift", the part of the road that every beast walks "the last road", the spot where the two ways in meet "the intersection". Older names stay: "the moth", "the glass drake", "the hydra", "the shade", "the nova".\n')
    a('## Battle orders (48, 12 for each lock, 5 a battle)\n'); a(C)
    L.extend(f'{i}. {t}' for i, (t, _, _) in enumerate(ORDERS, 1)); a(E + '\n')
    a('| Order | Key | Wrong choices |'); a('|---|---|---|'); L.extend(f'| {i} | {k} | {o[0]}, {o[1]} |' for i, (_, k, o) in enumerate(ORDERS, 1))
    a('\n## Story cards: "The Road So Far" (8 parts, one for each world)\n')
    a('One part is one card. The parts come in order. The student reads the part once and then answers one question about what it means. The question needs the story and no outside knowledge; "Look back" is free.\n')
    for n, (ti, lk, ss, kind, q, ans, o) in enumerate(STORY, 1):
        a(f'**{ti}** ({LOCK_NAME[lk]}; {len(low(" ".join(ss)))} words)\n'); a('> ' + ' '.join(ss) + '\n'); a(f'Question ({kind}): {q} **{ans}** (wrong: {o[0]}, {o[1]})\n')
    a(C); L.extend('> ' + ' '.join(s[2]) for s in STORY); L.extend('> ' + s[4].replace('...', '') + ' ' + ' '.join([s[5], *s[6]]) for s in STORY); a('> ' + ' '.join(re.sub(r'Part \d\.', '', s[0]) for s in STORY)); a(E + '\n')
    a('## Rule card and help line\n'); a('| Title | Line | Spanish note |'); a('|---|---|---|'); L.extend(f'| {t} | {l} | {s} |' for t, l, s in RULE_LINES); a('\n' + C); L.extend('> ' + t + ' ' + l for t, l, _ in RULE_LINES); a(E + '\n')
    a('## Scout reports\n'); a('World 8 rule: each report leaves one thing unsaid and the question asks the student to work it out. New on this level: **the report tells which rift the next wave comes from**, so reading it helps a student build on the right side. The three that open come before Waves 2, 4 and 6. Wave 7 has two texts, as on every boss level, because the Heart comes only when the locks are full.\n')
    a('| Before wave | What the student works out | Report | Question | Right | Wrong |'); a('|---|---|---|---|---|---|'); L.extend(f'| {w} | {k} | {t} | {q} | {an} | {o[0]}, {o[1]} |' for w, k, t, q, an, o in REPORTS)
    a('\n' + C); L.extend('> ' + t for _, _, t, _, _, _ in REPORTS); L.extend('> ' + q.replace('...', '') + ' ' + ' '.join([an, *o]) for _, _, _, q, an, o in REPORTS); a(E + '\n')
    a('## Intel and tower cards (no audio, as in World 7; the teacher read-aloud setting still works)\n'); L.extend(f'- **{n}:** {t}' for n, t in CARDS); a('\n' + C); L.extend('> ' + t for _, t in CARDS); a(E + '\n')
    a('## The last Rift Seal: "The Last Rift"\n'); a('Lengths: ' + ', '.join(f'{k.lower()} {sum(len(low(s)) for s in v)} words' for k, v in SEAL.items()) + ' (World 7: 51, 93, 127). It is read once, before the Final Wave, with the battle paused. It tells the end of the fight the student is about to play.\n'); a(C)
    for k, v in SEAL.items(): a('### ' + k); L.extend(v); a('')
    a(E + '\n'); a('| Length | Sentence | The sentence that comes back | Answer | Wrong choices |'); a('|---|---|---|---|---|')
    for k in SEAL: L.extend(f'| {k} | {i} | {blank(SEAL[k][i - 1], key)} | {key} | {o[0]}, {o[1]} |' for i, key, o in SEAL_Q[k])
    a('\n' + C); a('> ' + ' '.join(sorted({w for k in SEAL_Q for _, key, o in SEAL_Q[k] for w in [key, *o]} | {w for _, k, o in ORDERS for w in [k, *o]}))); a(E)
    open(os.path.join(ROOT, 'docs', 'W8-L5-ORDERS.md'), 'w').write('\n'.join(L) + '\n')
check(); print('text ok')
if '--write' in sys.argv: write()
