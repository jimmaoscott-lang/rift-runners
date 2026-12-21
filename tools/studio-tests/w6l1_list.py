"""W6-L1 Skyport Docks word list (Claude, Dec 18, stage 2, prompt S-287). Locks compound and vccv, the first
two-syllable words. Pool from docs/word-plan.json (level w6-l1): 64 real words, 12 runes (all tap only).
Tiles are syllables (sun | set). For a syllable word targetTileIdx names the tile the split mark sits before (1).
Tap choices follow docs/DESIGN.md section 27: one choice changes the vowel of the stressed syllable, the other a
consonant at the split; never a choice that differs only in the relaxed second vowel; no i and e swap before m or n
(pin and pen); the eight Spanish swap sets come from the word plan.
Syllable clips: every VC/CV and rune syllable gets its own clip syl:<tile>, read alone the way it is spelled
(ton as /tan/, never the word ton). A compound's part is a real word read as itself, so it plays the word clip
when one exists (SYLLABLE_FROM_WORD in audio.ts); mid has no word clip and gets syl:mid.
Run:  python3 -I tools/studio-tests/w6l1_list.py [--ts OUT.ts] [--words OUT.txt] [--gloss OUT.ts] [--syl OUT.txt]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# word: ([near, far], Spanish, English meaning). near = stressed vowel changed; far = consonant at the split changed.
WORDS = {
 'outside': (['otside', 'oupside'], 'afuera', 'Not in a building; out in the open air.'),
 'inside': (['anside', 'itside'], 'adentro', 'In a room, a building or a box.'),
 'sunset': (['sonset', 'sunbet'], 'atardecer', 'The time in the evening when the sun goes down.'),
 'airport': (['earport', 'airfort'], 'aeropuerto', 'A place where planes take off and land.'),
 'network': (['natwork', 'nekwork'], 'red', 'A group of things, like computers, that are linked.'),
 'bedroom': (['vedroom', 'bodroom'], 'dormitorio o cuarto', 'A room where you sleep.'),
 'railway': (['roilway', 'raidway'], 'ferrocarril', 'A track for trains.'),
 'railroad': (['reelroad', 'rainroad'], 'ferrocarril', 'A track for trains, or the trains on it.'),
 'midnight': (['madnight', 'mignight'], 'medianoche', 'Twelve o\'clock at night.'),
 'laptop': (['loptop', 'lattop'], 'computadora portátil', 'A small computer you can carry.'),
 'highway': (['heeway', 'highray'], 'carretera', 'A big road for fast cars.'),
 'background': (['vackground', 'bickground'], 'fondo', 'The part of a picture that is behind the main thing.'),
 'downtown': (['dawntown', 'downcown'], 'centro de la ciudad', 'The main part of a city, with shops and offices.'),
 'classroom': (['clossroom', 'classloom'], 'salón de clases', 'A room where a class meets.'),
 'lighthouse': (['lothouse', 'lightmouse'], 'faro', 'A tower with a bright light that warns ships.'),
 'footprint': (['fitprint', 'foodprint'], 'huella', 'The mark a foot leaves on the ground.'),
 'sunrise': (['sanrise', 'sunlise'], 'amanecer', 'The time in the morning when the sun comes up.'),
 'playground': (['ployground', 'playbround'], 'patio de recreo', 'A place outside with things for kids to play on.'),
 'spaceship': (['spacechip', 'spiceship'], 'nave espacial', 'A ship that flies in space.'),
 'shipwreck': (['chipwreck', 'shapwreck'], 'naufragio', 'A ship that has sunk or broken apart.'),
 'sunlight': (['senlight', 'sunbight'], 'luz del sol', 'The light that comes from the sun.'),
 'airship': (['earship', 'airchip'], 'dirigible', 'A big balloon ship that floats and flies.'),
 'lookout': (['lackout', 'loopout'], 'vigía', 'A person or a high place for watching.'),
 'takeoff': (['tikeoff', 'tadeoff'], 'despegue', 'The moment a plane leaves the ground.'),
 'sandstorm': (['sondstorm', 'sankstorm'], 'tormenta de arena', 'A strong wind that blows sand through the air.'),
 'moonlight': (['mainlight', 'moonsight'], 'luz de la luna', 'The light that comes from the moon.'),
 'starlight': (['storlight', 'starmight'], 'luz de las estrellas', 'The light that comes from the stars.'),
 'windmill': (['wandmill', 'windbill'], 'molino de viento', 'A tower with big blades turned by the wind.'),
 'sunburn': (['sinburn', 'sunturn'], 'quemadura de sol', 'Red, sore skin from too much sun.'),
 'public': (['poblic', 'pudlic'], 'público', 'Open to all people.'),
 'problem': (['preblem', 'prodlem'], 'problema', 'Something hard that needs to be fixed.'),
 'market': (['morket', 'marpet'], 'mercado', 'A place where people buy and sell things.'),
 'common': (['cammon', 'cotmon'], 'común', 'Found in many places; not rare.'),
 'perfect': (['parfect', 'pertect'], 'perfecto', 'With nothing wrong.'),
 'happen': (['hoppen', 'hapten'], 'pasar u ocurrir', 'To take place.'),
 'attack': (['attock', 'aptack'], 'ataque o atacar', 'To try to hurt or beat something.'),
 'forget': (['forgat', 'forbet'], 'olvidar', 'To not remember.'),
 'normal': (['narmal', 'norpal'], 'normal', 'The usual way; not strange.'),
 'contact': (['cantact', 'condact'], 'contacto', 'A touch, or a way to reach someone.'),
 'insect': (['ansect', 'inpect'], 'insecto', 'A small bug with six legs.'),
 'sister': (['sester', 'sipter'], 'hermana', 'A girl or woman with the same parents as you.'),
 'impact': (['ampact', 'imtact'], 'impacto', 'A hard hit, or a big effect.'),
 'winter': (['wanter', 'wilter'], 'invierno', 'The cold time of the year.'),
 'bottom': (['vottom', 'bittom'], 'fondo', 'The lowest part of something.'),
 'target': (['turget', 'tarpet'], 'blanco u objetivo', 'The thing you aim at.'),
 'silver': (['sulver', 'silder'], 'plata', 'A shiny gray metal.'),
 'garden': (['gorden', 'garmen'], 'jardín', 'A place where plants and flowers grow.'),
 'border': (['vorder', 'berder'], 'frontera o borde', 'The line or edge where one place ends.'),
 'chapter': (['shapter', 'chipter'], 'capítulo', 'One part of a book.'),
 'signal': (['sagnal', 'sidnal'], 'señal', 'A light, sound or sign that sends a message.'),
 'button': (['bitton', 'bupton'], 'botón', 'A small thing you push, or one that holds a shirt shut.'),
 'pattern': (['pottern', 'pactern'], 'patrón', 'Shapes or things that repeat in the same way.'),
 'plastic': (['plostic', 'plaptic'], 'plástico', 'A light, strong material made in factories.'),
 'shelter': (['sholter', 'shelper'], 'refugio', 'A place that keeps you safe from weather or danger.'),
 'basket': (['bosket', 'baspet'], 'canasta', 'A box made of woven strips, for carrying things.'),
 'magnet': (['mognet', 'madnet'], 'imán', 'A metal that pulls iron to it.'),
 'helmet': (['holmet', 'hedmet'], 'casco', 'A hard hat that keeps your head safe.'),
 'cannon': (['connon', 'candon'], 'cañón', 'A big gun on wheels that fires heavy balls.'),
 'contest': (['cantest', 'conbest'], 'concurso', 'A game or test to see who is best.'),
 'rescue': (['rascue', 'repcue'], 'rescate o rescatar', 'To save someone from danger.'),
 'escape': (['escope', 'espape'], 'escapar', 'To get away.'),
 'collect': (['colluct', 'colpect'], 'coleccionar o recoger', 'To pick up and keep things.'),
 'connect': (['connact', 'condect'], 'conectar', 'To join or link things.'),
 'follow': (['fillow', 'folrow'], 'seguir', 'To go after someone.'),
}
# Runes: near = first vowel changed, far = a consonant at the split changed (dopshob, chetchen, fitsheg swap sh and ch).
RUNES = {
 'hupjen': ['hipjen', 'hupken'], 'vumfom': ['vimfom', 'vumtom'], 'rinfup': ['ranfup', 'rindup'],
 'jundig': ['jondig', 'junbig'], 'bibvig': ['babvig', 'bibdig'], 'natfop': ['notfop', 'natpop'],
 'kagteb': ['kogteb', 'kagleb'], 'rigmin': ['ragmin', 'rigpin'], 'dopshob': ['dapshob', 'dopchob'],
 'leddond': ['laddond', 'legdond'], 'chetchen': ['chatchen', 'chetjen'], 'fitsheg': ['fatsheg', 'fitseg'],
}
# How each VC/CV and rune syllable clip is said (IPA for the recording, read alone with the sounds it spells).
SYL_IPA = {
 'pub': 'pʌb', 'lic': 'lɪk', 'prob': 'pɹɑb', 'lem': 'lɛm', 'mar': 'mɑɹ', 'ket': 'kɛt', 'com': 'kɑm', 'mon': 'mɑn',
 'per': 'pɝ', 'fect': 'fɛkt', 'hap': 'hæp', 'pen': 'pɛn', 'at': 'æt', 'tack': 'tæk', 'for': 'fɔɹ', 'get': 'ɡɛt',
 'nor': 'nɔɹ', 'mal': 'mæl', 'con': 'kɑn', 'tact': 'tækt', 'in': 'ɪn', 'sect': 'sɛkt', 'sis': 'sɪs', 'ter': 'tɝ',
 'im': 'ɪm', 'pact': 'pækt', 'win': 'wɪn', 'bot': 'bɑt', 'tom': 'tɑm', 'tar': 'tɑɹ', 'sil': 'sɪl', 'ver': 'vɝ',
 'gar': 'ɡɑɹ', 'den': 'dɛn', 'bor': 'bɔɹ', 'der': 'dɝ', 'chap': 'tʃæp', 'sig': 'sɪɡ', 'nal': 'næl', 'but': 'bʌt',
 'ton': 'tɑn', 'pat': 'pæt', 'tern': 'tɝn', 'plas': 'plæs', 'tic': 'tɪk', 'shel': 'ʃɛl', 'bas': 'bæs', 'mag': 'mæɡ',
 'net': 'nɛt', 'hel': 'hɛl', 'met': 'mɛt', 'can': 'kæn', 'non': 'nɑn', 'test': 'tɛst', 'res': 'ɹɛs', 'cue': 'kju',
 'es': 'ɛs', 'cape': 'keɪp', 'col': 'kɑl', 'lect': 'lɛkt', 'nect': 'nɛkt', 'fol': 'fɑl', 'low': 'loʊ',
 'mid': 'mɪd',
 'hup': 'hʌp', 'jen': 'dʒɛn', 'vum': 'vʌm', 'fom': 'fɑm', 'rin': 'ɹɪn', 'fup': 'fʌp', 'jun': 'dʒʌn', 'dig': 'dɪɡ',
 'bib': 'bɪb', 'vig': 'vɪɡ', 'nat': 'næt', 'fop': 'fɑp', 'kag': 'kæɡ', 'teb': 'tɛb', 'rig': 'ɹɪɡ', 'min': 'mɪn',
 'dop': 'dɑp', 'shob': 'ʃɑb', 'led': 'lɛd', 'dond': 'dɑnd', 'chet': 'tʃɛt', 'chen': 'tʃɛn', 'fit': 'fɪt', 'sheg': 'ʃɛɡ',
}
COGNATE = {'airport', 'public', 'problem', 'perfect', 'normal', 'contact', 'insect', 'impact', 'target', 'signal',
           'pattern', 'plastic', 'magnet', 'helmet', 'cannon', 'contest', 'rescue', 'collect', 'connect'}

def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w6-l1'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w = pe['w']; opts, es, _ = WORDS[w]
        assert ''.join(pe['tiles']) == w and len(pe['tiles']) == 2, w
        e = dict(w=w, kind='real', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1, options=opts, es=es)
        if w in COGNATE: e['cognate'] = True
        real.append(e)
    for pe in me['runes']:
        w = pe['w']
        assert ''.join(pe['tiles']) == w and pe.get('noSpeak'), w
        runes.append(dict(w=w, kind='rune', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=1,
                          options=RUNES[w], azureRef=w, noSpeak=True))
    pool = {e['w'] for e in real + runes}
    for e in real + runes:
        assert len(set(e['options'])) == 2 and e['w'] not in e['options'], e['w']
        for o in e['options']: assert o not in pool, (e['w'], o)
    assert len(real) == 64 and len(runes) == 12, (len(real), len(runes))
    assert set(WORDS) == {e['w'] for e in real}
    for s in me['swapSets']:
        e = [x for x in real if x['w'] == s['w']][0]
        assert e['options'] == s['options'], (s['w'], e['options'], s['options'])
    return real, runes

def syllables(real, runes):
    """syl: clips to record: every VC/CV and rune syllable, plus compound parts with no word clip (mid)."""
    out = {}
    for e in real + runes:
        if e['pattern'] == 'vccv':
            for t in e['tiles']: out[t] = SYL_IPA[t]
    out['mid'] = SYL_IPA['mid']
    return out

def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def row(e):
    p = ['w: %s' % q(e['w']), "kind: '%s'" % e['kind'], "pattern: '%s'" % e['pattern'],
         'tiles: [%s]' % ', '.join(q(t) for t in e['tiles']), 'targetTileIdx: %d' % e['targetTileIdx'],
         'options: [%s]' % ', '.join(q(t) for t in e['options'])]
    if 'es' in e: p.append('es: %s' % q(e['es']))
    if e.get('cognate'): p.append('cognate: true')
    if 'azureRef' in e: p.append('azureRef: %s' % q(e['azureRef']))
    if e.get('noSpeak'): p.append('noSpeak: true')
    return '  { ' + ', '.join(p) + ' },'

def ts(real, runes):
    return '\n'.join(['export const W6_L1_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W6_L1_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])

def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[1]), q(v[2])) for w, v in WORDS.items())

if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    out('--ts', ts(real, runes))
    out('--words', ' '.join(sorted({w for e in real + runes for w in [e['w'], *e['options']]})))
    out('--gloss', gloss() + '\n')
    syl = syllables(real, runes)
    out('--syl', '\n'.join('syl:%s\t/%s/' % (k, v) for k, v in sorted(syl.items())) + '\n')
    print(len(real), 'words,', len(runes), 'runes,', len(syl), 'syllable clips ok')
