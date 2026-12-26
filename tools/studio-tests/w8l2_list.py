"""W8-L2 Null Field word list (Claude, Dec 26, stage 2, prompts S-465 and S-466). Locks tele_auto, photo_micro, bio_geo,
graph_meter. Pool from docs/word-plan.json (level w8-l2, written by tools/word_plan/w8l2_mkpool.py): 64 real words, 12 made-up
words (tap only). docs/DESIGN.md section 39; brief docs/BRIEF-W8-L2.md section 10.
Tiles: the Greek part is one tile (first in locks 1 to 3, the graph or meter tile in lock 4). A tile always plays its clear form.
Tap choices are sound buttons: near = the same ending with another part or none, far = the same part with another ending.
Run: python3 -I tools/studio-tests/w8l2_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l1_list import q, row
from w7l2_list import sounds

# word: (near, far, Spanish, English meaning, IPA)
WORDS = {
 'telephone': ('microphone', 'telescope', 'teléfono', 'A tool for talking to someone who is far away.', 'ˈtɛləfoʊn'),
 'telegraph': ('photograph', 'telegram', 'telégrafo', 'An old machine that sent messages far away by wire.', 'ˈtɛləgɹæf'),
 'telescope': ('microscope', 'telegraph', 'telescopio', 'A tool that helps you see things that are far away.', 'ˈtɛləskoʊp'),
 'telegram': ('program', 'telephone', 'telegrama', 'A short message sent by telegraph.', 'ˈtɛləgɹæm'),
 'telephoto': ('photo', 'telephone', 'teleobjetivo', 'A kind of lens that makes far things look close in a picture.', 'tɛləˈfoʊtoʊ'),
 'teleport': ('transport', 'telegraph', 'teletransportar', 'To jump from one place to another in an instant, in stories and games.', 'ˈtɛləpɔɹt'),
 'telecast': ('cast', 'telescope', 'transmisión de televisión', 'A show sent out on TV.', 'ˈtɛləkæst'),
 'telepathic': ('photographic', 'telephoto', 'telepático', 'Able to send thoughts to another mind, in stories.', 'tɛləˈpæθɪk'),
 'auto': ('audio', 'photo', 'auto o automóvil', 'A car; or a setting that works by itself.', 'ˈɔtoʊ'),
 'automatic': ('telepathic', 'automotive', 'automático', 'Working by itself.', 'ɔtəˈmætɪk'),
 'autograph': ('telegraph', 'automate', 'autógrafo', 'Your own name, signed by you.', 'ˈɔtəgɹæf'),
 'autopilot': ('pilot', 'autograph', 'piloto automático', 'A system that flies or steers by itself.', 'ˈɔtoʊpaɪlət'),
 'automate': ('automatic', 'autograph', 'automatizar', 'To make a job run by itself, using machines.', 'ˈɔtəmeɪt'),
 'automation': ('station', 'automatic', 'automatización', 'Using machines to do a job by themselves.', 'ɔtəˈmeɪʃən'),
 'automotive': ('automatic', 'automation', 'automotriz', 'About cars.', 'ɔtəˈmoʊtɪv'),
 'autobiography': ('biography', 'autograph', 'autobiografía', 'The story of your life, written by you.', 'ɔtəbaɪˈɑgɹəfi'),
 'photo': ('auto', 'photon', 'foto', 'A picture made with a camera.', 'ˈfoʊtoʊ'),
 'photon': ('button', 'photo', 'fotón', 'A tiny piece of light.', 'ˈfoʊtɑn'),
 'photograph': ('telegraph', 'photocopy', 'fotografía (una foto)', 'A picture made with a camera.', 'ˈfoʊtəgɹæf'),
 'photocopy': ('copy', 'photograph', 'fotocopia', 'A copy of a page, made by a machine that uses light.', 'ˈfoʊtoʊkɑpi'),
 'photographic': ('infographic', 'photogenic', 'fotográfico', 'About photos.', 'foʊtəˈgɹæfɪk'),
 'photogenic': ('photographic', 'photocopy', 'fotogénico', 'Looking good in photos.', 'foʊtəˈdʒɛnɪk'),
 'photography': ('geography', 'photocopy', 'fotografía (el arte)', 'The art of taking photos.', 'fəˈtɑgɹəfi'),
 'photoelectric': ('electric', 'photographic', 'fotoeléctrico', 'Turning light into electric power.', 'foʊtoʊɪˈlɛktɹɪk'),
 'microscope': ('telescope', 'microphone', 'microscopio', 'A tool that makes tiny things look big.', 'ˈmaɪkɹəskoʊp'),
 'microphone': ('telephone', 'microscope', 'micrófono', 'A tool that picks up sound.', 'ˈmaɪkɹəfoʊn'),
 'microwave': ('wave', 'microphone', 'microondas', 'A tiny wave of energy, or the oven that uses it.', 'ˈmaɪkɹəweɪv'),
 'microchip': ('chip', 'microwave', 'microchip', 'A tiny part that runs a computer or a phone.', 'ˈmaɪkɹoʊtʃɪp'),
 'microbe': ('globe', 'microchip', 'microbio', 'A living thing too tiny to see.', 'ˈmaɪkɹoʊb'),
 'microfilm': ('film', 'microphone', 'microfilme', 'Film that holds tiny pictures of pages.', 'ˈmaɪkɹəfɪlm'),
 'microscopic': ('microscope', 'microbiology', 'microscópico', 'Too tiny to see without a microscope.', 'maɪkɹəˈskɑpɪk'),
 'microbiology': ('biology', 'microscopic', 'microbiología', 'The study of living things too tiny to see.', 'maɪkɹoʊbaɪˈɑlədʒi'),
 'biology': ('geology', 'biography', 'biología', 'The study of living things.', 'baɪˈɑlədʒi'),
 'biography': ('geography', 'biology', 'biografía', 'The story of a person\'s life.', 'baɪˈɑgɹəfi'),
 'biologist': ('geologist', 'biology', 'biólogo o bióloga', 'A person who studies living things.', 'baɪˈɑlədʒɪst'),
 'biomass': ('mass', 'biometric', 'biomasa', 'Plants and other living matter, often used for fuel.', 'ˈbaɪoʊmæs'),
 'bionic': ('sonic', 'biology', 'biónico', 'Having a body part that is run by machine.', 'baɪˈɑnɪk'),
 'biometric': ('geometric', 'bionic', 'biométrico', 'Using a body part, like a fingerprint, to tell who you are.', 'baɪoʊˈmɛtɹɪk'),
 'biodiversity': ('diversity', 'biography', 'biodiversidad', 'The many kinds of life in one place.', 'baɪoʊdaɪˈvɝsəti'),
 'biochemist': ('chemist', 'biologist', 'bioquímico', 'A person who studies how living things work, using chemistry.', 'baɪoʊˈkɛmɪst'),
 'geology': ('biology', 'geography', 'geología', 'The study of rocks and the earth.', 'dʒiˈɑlədʒi'),
 'geography': ('biography', 'geometry', 'geografía', 'The study of places on the earth.', 'dʒiˈɑgɹəfi'),
 'geometry': ('geometric', 'geography', 'geometría', 'The math of shapes, lines and angles.', 'dʒiˈɑmətɹi'),
 'geologist': ('biologist', 'geology', 'geólogo o geóloga', 'A person who studies rocks and the earth.', 'dʒiˈɑlədʒɪst'),
 'geothermal': ('thermal', 'geometric', 'geotérmico', 'Using heat from inside the earth.', 'dʒioʊˈθɝməl'),
 'geometric': ('biometric', 'geothermal', 'geométrico', 'Made of lines and shapes.', 'dʒiəˈmɛtɹɪk'),
 'ecology': ('geology', 'biology', 'ecología', 'The study of how living things fit together in a place.', 'ɪˈkɑlədʒi'),
 'technology': ('ecology', 'technical', 'tecnología', 'Tools and machines that people make to solve problems.', 'tɛkˈnɑlədʒi'),
 'graph': ('grab', 'graphic', 'gráfica', 'A picture that shows numbers.', 'gɹæf'),
 'graphic': ('graph', 'graphite', 'gráfico', 'A picture or design; or shown in clear detail.', 'ˈgɹæfɪk'),
 'graphics': ('graphic', 'graphing', 'gráficos', 'The pictures in a game or on a screen.', 'ˈgɹæfɪks'),
 'graphite': ('graphic', 'graphing', 'grafito', 'The soft dark stuff in a pencil that makes the mark.', 'ˈgɹæfaɪt'),
 'graphing': ('graphic', 'graph', 'hacer gráficas', 'Making a graph.', 'ˈgɹæfɪŋ'),
 'phonograph': ('photograph', 'telegraph', 'fonógrafo', 'An old machine that plays records.', 'ˈfoʊnəgɹæf'),
 'polygraph': ('autograph', 'telegraph', 'polígrafo', 'A machine that tests if a person may be lying.', 'ˈpɑligɹæf'),
 'infographic': ('photographic', 'graphic', 'infografía', 'A picture that explains facts and numbers.', 'ɪnfoʊˈgɹæfɪk'),
 'meter': ('metal', 'motor', 'metro o medidor', 'A unit of length; or a tool that measures.', 'ˈmitɚ'),
 'thermometer': ('speedometer', 'thermal', 'termómetro', 'A tool that measures how hot or cold it is.', 'θɚˈmɑmətɚ'),
 'speedometer': ('thermometer', 'speed', 'velocímetro', 'A tool that shows how fast you are going.', 'spəˈdɑmətɚ'),
 'kilometer': ('centimeter', 'millimeter', 'kilómetro', 'One thousand meters.', 'kəˈlɑmətɚ'),
 'centimeter': ('millimeter', 'kilometer', 'centímetro', 'One hundredth of a meter.', 'ˈsɛntəmitɚ'),
 'millimeter': ('centimeter', 'kilometer', 'milímetro', 'One thousandth of a meter.', 'ˈmɪləmitɚ'),
 'diameter': ('perimeter', 'thermometer', 'diámetro', 'The distance straight across a circle.', 'daɪˈæmətɚ'),
 'perimeter': ('diameter', 'centimeter', 'perímetro', 'The distance around the outside of a shape.', 'pəˈɹɪmətɚ'),
}
# The Spanish word looks and means nearly the same.
NOT_COGNATE = {'teleport', 'telecast', 'telephoto', 'graphing', 'speedometer', 'autopilot'}
# made-up word: (near = another made-up or older word on the same base, far = the same part on another base, IPA)
RUNES = {
 'teleflimp': ('geoflimp', 'televump', 'tɛləˈflɪmp'), 'autoblap': ('unblap', 'autograph', 'ɔtoʊˈblæp'), 'televump': ('biovump', 'teleflimp', 'tɛləˈvʌmp'),
 'photoshog': ('unshog', 'photozump', 'foʊtoʊˈʃɑg'), 'microplish': ('misplish', 'microchip', 'maɪkɹoʊˈplɪʃ'), 'photozump': ('unzump', 'photoshog', 'foʊtoʊˈzʌmp'),
 'bioclug': ('disclug', 'biovump', 'baɪoʊˈklʌg'), 'geoflimp': ('teleflimp', 'geothermal', 'dʒioʊˈflɪmp'), 'biovump': ('televump', 'bioclug', 'baɪoʊˈvʌmp'),
 'blapgraph': ('zumpgraph', 'clugmeter', 'ˈblæpgɹæf'), 'clugmeter': ('meter', 'blapgraph', 'ˈklʌgmitɚ'), 'zumpgraph': ('blapgraph', 'clugmeter', 'ˈzʌmpgɹæf'),
}
RUNE_SAY = {'teleflimp': 'tell-uh-FLIMP', 'autoblap': 'aw-toe-BLAP', 'televump': 'tell-uh-VUMP', 'photoshog': 'foe-toe-SHOG', 'microplish': 'my-crow-PLISH',
            'photozump': 'foe-toe-ZUMP', 'bioclug': 'by-oh-CLUG', 'geoflimp': 'jee-oh-FLIMP', 'biovump': 'by-oh-VUMP', 'blapgraph': 'BLAP-graff',
            'clugmeter': 'CLUG-mee-ter', 'zumpgraph': 'ZUMP-graff'}
PARTS2 = {'tele_auto': ('tele', 'auto'), 'photo_micro': ('photo', 'micro'), 'bio_geo': ('bio', 'geo'), 'graph_meter': ('graph', 'meter')}
SHIFT = ('autobiography photography microbiology biology biography biologist bionic geology geography geometry geologist '
         'thermometer speedometer kilometer diameter perimeter').split()
CH_K = ['technology', 'biochemist']
OLOGY = ['biology', 'geology', 'ecology', 'microbiology']
# What the word is without its first Greek part, when that is a word a student may read in its place (scope for telescope).
BASE = dict(telephone='phone', telegraph='graph', telescope='scope', telephoto='photo', teleport='port', telecast='cast',
            autograph='graph', autopilot='pilot', autobiography='biography', photograph='graph', photocopy='copy',
            photographic='graphic', photoelectric='electric', microscope='scope', microphone='phone', microwave='wave', microchip='chip',
            microfilm='film', microbiology='biology', biomass='mass', biodiversity='diversity', biochemist='chemist', geothermal='thermal')
PLAIN = {'auto', 'photo', 'meter', 'graph', 'phone', 'film', 'cast', 'path', 'port', 'speed', 'wave', 'mass', 'mat', 'chip', 'crobe', 'ist',
         'flimp', 'blap', 'vump', 'shog', 'plish', 'clug', 'zump'}  # tiles that play a word's own clip
SAME = {'pho': 'syl:fo', 'phy': 'syl:fea', 'cen': 'syl:sen'}  # tiles that share a recording with the same sound
PARTS = {'automation': {1: 'base:may'}, 'microbe': {0: 'base:my'}, 'geometry': {1: 'syl:ma'}, 'photocopy': {2: 'syl:ea'}, 'polygraph': {1: 'syl:ea'},
         'perimeter': {1: 'syl:i_soft'}, 'diameter': {1: 'a'}, 'centimeter': {1: 'syl:ti_soft'}, 'millimeter': {1: 'syl:li_soft'},
         'biodiversity': {3: 'syl:si_soft'}}
SYL_NEW = {
 'syl:tele': ('ˈtɛlə', 'tella, as at the start of telephone'), 'syl:bio': ('ˈbaɪoʊ', 'by-oh, as at the start of biomass'),
 'syl:geo': ('ˈdʒioʊ', 'jee-oh, as at the start of geothermal'), 'syl:micro': ('ˈmaɪkɹoʊ', 'my-crow, as at the start of microchip'),
 'syl:ology': ('ˈɑlədʒi', 'ology, as at the end of ecology'), 'syl:gist': ('dʒɪst', 'jist, as at the end of biologist'),
 'syl:gra': ('gɹə', 'gruh, as in the middle of photography'), 'syl:ics': ('ɪks', 'iks, as at the end of graphics'),
 'syl:ite': ('aɪt', 'ite, rhymes with kite, as at the end of graphite'), 'syl:ki': ('kɪ', 'kih, a short k and i, as at the start of kilometer'),
 'syl:mate': ('meɪt', 'mate, rhymes with late, as at the end of automate'), 'syl:mil': ('mɪl', 'mill, as at the start of millimeter'),
 'syl:nic': ('nɪk', 'nick, as at the end of bionic'), 'syl:ec': ('ɛk', 'eck, as at the start of ecology'),
 'syl:ric': ('ɹɪk', 'rick, as at the end of geometric'), 'syl:scop': ('skɑp', 'skop, rhymes with stop, as in the middle of microscopic'),
 'syl:ther': ('θɝ', 'thur, as at the start of thermal, with the th of thin'), 'syl:tech': ('tɛk', 'teck, as at the start of technology'),
 'syl:chem': ('kɛm', 'kem, as at the start of chemist'), 'syl:pol': ('pɑl', 'pahl, as at the start of polygraph'),
 'syl:ti_soft': ('tə', 'tuh, as in the middle of centimeter'), 'syl:li_soft': ('lə', 'luh, as in the middle of millimeter'),
 'syl:si_soft': ('sə', 'suh, as in the middle of diversity'),
}
# Tap choices and one-word tiles with no clip in the Studio yet (all real words).
NEW_IPA = {'copy': 'ˈkɑpi', 'film': 'fɪlm', 'phone': 'foʊn', 'chemist': 'ˈkɛmɪst', 'thermal': 'ˈθɝməl', 'technical': 'ˈtɛknɪkəl', 'diversity': 'daɪˈvɝsəti'}
VOWELS_ = ('i', 'u', 'ju', 'eɪ', 'aɪ', 'oʊ', 'ɛ', 'æ', 'ɪ', 'ɑ', 'ʌ', 'ɔ')


def vowel_places():
    """TypeScript rows for the loud vowel of the word: [its place among the checker's sounds, how many sounds]."""
    loud, rv = [], []
    for w, v in WORDS.items():
        s = v[4]; al = sounds(s); st = len(sounds(s.split('ˈ')[0])) if 'ˈ' in s else 0
        at = next(i for i in range(st, len(al)) if al[i] in VOWELS_ + ('ɝ',))
        (rv if al[at] == 'ɝ' else loud).append(('%s: [[%d, %d]]' if al[at] == 'ɝ' else '%s: [%d, %d]') % (w, at, len(al)))
    return loud, rv


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w8-l2'][0]
    real, runes = [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'; src = RUNES[w] if rune else WORDS[w]
        t = pe['tiles']; assert ''.join(t) == w, w
        near, far = src[:2]; assert len({w, near, far}) == 3, w
        e = dict(w=w, kind=pe['kind'], pattern=pe['pattern'], tiles=t, target=pe['targetTileIdx'], options=[near, far], part=pe['part'])
        if w in BASE: e['base'] = BASE[w]; assert w.endswith(BASE[w]), w
        if rune: assert pe.get('noSpeak'), w; e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            e['es'] = src[2]
            if w not in NOT_COGNATE: e['cognate'] = True
            real.append(e)
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    assert NOT_COGNATE <= set(WORDS) and set(BASE) <= set(WORDS) and len(SHIFT) == 16
    assert set(SHIFT) == {pe['w'] for pe in me['realWords'] if pe.get('stressShift')}
    from check_decodable import blocked, sounds_blocked
    bad = [w for w in {o for e in real + runes for o in [e['w'], *e['tiles'], *e['options']]} if blocked(w) or sounds_blocked(w)]
    print('look at by hand:', bad, file=sys.stderr)
    return real, runes


def part_keys(e):
    """The sound key of every tile."""
    mine = PARTS.get(e['w'], {})
    return [mine.get(i) or SAME.get(t) or ('base:' + t if t in PLAIN else 'syl:' + t) for i, t in enumerate(e['tiles'])]


def ts(real, runes):
    r = lambda e: row(e).replace('targetTileIdx: 1', 'targetTileIdx: %d' % e['target'])
    return '\n'.join(['export const W8_L2_REAL_WORDS: WordEntry[] = ['] + [r(e) for e in real] + ['];', '',
                      'export const W8_L2_RUNES: WordEntry[] = ['] + [r(e) for e in runes] + ['];', ''])


def second_card(w):
    if w in CH_K: return 'ch_k'
    if w in OLOGY: return 'ology'
    if w in SHIFT: return 'strong_beat'
    return 'ph_f' if 'ph' in w else None


def base_len(e):
    """How many sounds the word without its first part has."""
    b = e['base']; v = WORDS[b][4] if b in WORDS else NEW_IPA.get(b) or json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8'))[b]
    return len(sounds(v))


def table(real, runes):
    out = []
    for e in real + runes:
        p = ["part: '%s'" % e['part']]
        if 'base' in e: p += ['first: %d' % (len(sounds(WORDS[e['w']][4])) - base_len(e)), 'base: %s' % q(e['base'])]
        c = second_card(e['w']) if e['kind'] == 'real' else None
        if c: p.append("card: '%s'" % c)
        if e['w'] in SHIFT + ['technology']: p.append('shift: true')  # technology: the tile says no, the word says nah
        p.append('sounds: [%s]' % ', '.join(q(k) for k in part_keys(e)))
        out.append('  %s: { %s },' % (e['w'], ', '.join(p)))
    return '\n'.join(out) + '\n'


def gloss(skip=()):
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[2]), q(v[3])) for w, v in WORDS.items() if w not in skip)


def need(real, runes):
    return {o for e in real + runes for o in [e['w'], *e['options']]} | \
           {k[5:] if k.startswith('base:') else k for e in real + runes for k in part_keys(e) if k != 'a'}


def clips(real, runes, have):
    """Clips the words need and the game (have) lacks: key -> (group, say or None, IPA)."""
    out = {}
    for w, v in WORDS.items(): out[w] = ('real word', None, v[4])
    for w, v in RUNES.items(): out[w] = ('made up', RUNE_SAY[w], v[2])
    for k, (ipa, say) in SYL_NEW.items(): out[k] = ('word part', say, ipa)
    for w, ipa in NEW_IPA.items(): out[w] = ('tap choice', None, ipa)
    n = need(real, runes)
    miss = n - set(out) - set(have); assert not miss, ('no clip and no sound', sorted(miss))
    extra = set(out) - n; assert not extra, ('not used', extra)
    return {k: v for k, v in out.items() if k not in have}


if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    out('--ts', ts(real, runes)); out('--table', table(real, runes)); out('--gloss', gloss() + '\n')
    out('--mic', json.dumps({w: sounds(v[4]) for w, v in WORDS.items()}, ensure_ascii=False))
    if '--have' in sys.argv:
        h = set(json.load(open(sys.argv[sys.argv.index('--have') + 1]))); c = clips(real, runes, h)
        from collections import Counter
        print(Counter(v[0] for v in c.values()))
    print(len(real), 'words,', len(runes), 'runes')
