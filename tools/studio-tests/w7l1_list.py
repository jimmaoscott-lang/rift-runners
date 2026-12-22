"""W7-L1 Vault Gate word list (Claude, Dec 22, stage 2, prompts S-368 and S-369). Locks s_es, ed, ing. Pool from
docs/word-plan.json (level w7-l1, written by tools/power-plan/step9w7l1/mkpool.py): 64 real words, 12 made-up words (tap
only). docs/DESIGN.md sections 32, 33 and 34.
Tiles are word parts: the base, then the ending (jump | s, stopp | ed, hop | ing). A doubled letter sits with the base; a
dropped e is gone. The base tile plays the base word (hope for hoping); the ending tile plays the ending's sound.
Tap choices are sound buttons (the spelling is only the clip's key):
  -s and -es: the base alone, and another ending (or an extra beat, dayiz).
  -ed that says /id/: the base alone, and -ing. -ed that says /t/ or /d/: the extra beat (jumpid, "JUMP-id"; the most
  common misreading) or the base alone, and -ing. hoped gets hopped, planned gets planed, stopped gets stepped.
  -ing: the base alone and another ending; planning and hoping get the other vowel.
  No choice may sound like a blocked word: stopid (stupid) is out.
  S-377 and S-378 (Dec 22): six choices and five runes the voice could not say after 5 tries were swapped (stoniz, stoped,
  droped, finishid, attackid, stoping; jomps, zunds, frinted, thopping, plending).
Made-up words: near = the base's vowel changed, far = the ending changed or gone.
Run: python3 -I tools/studio-tests/w7l1_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--ipa OUT.json] [--words OUT.txt]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))

# word: (base, ending sound, [near, far], Spanish, English meaning, IPA)
WORDS = {
 'days': ('day', 'z', ['day', 'dayiz'], 'días', 'More than one day.', 'deɪz'),
 'things': ('thing', 'z', ['thing', 'thingiz'], 'cosas', 'More than one object.', 'θɪŋz'),
 'hands': ('hand', 'z', ['hand', 'handed'], 'manos', 'The parts at the ends of your arms.', 'hændz'),
 'points': ('point', 's', ['point', 'pointed'], 'puntos', 'Sharp ends; or marks in a score.', 'pɔɪnts'),
 'plans': ('plan', 'z', ['plan', 'planned'], 'planes', 'Ideas for what to do next.', 'plænz'),
 'rules': ('rule', 'z', ['rule', 'ruled'], 'reglas', 'What you must and must not do.', 'ɹulz'),
 'steps': ('step', 's', ['step', 'stepped'], 'pasos o escalones', 'Moves you make with your feet; or stairs.', 'stɛps'),
 'stones': ('stone', 'z', ['stone', 'stains'], 'piedras', 'Pieces of rock.', 'stoʊnz'),
 'locks': ('lock', 's', ['lock', 'locked'], 'cerraduras', 'Things that keep a door or box shut.', 'lɑks'),
 'boxes': ('box', 'iz', ['box', 'boxing'], 'cajas', 'More than one box.', 'ˈbɑksɪz'),
 'classes': ('class', 'iz', ['class', 'classed'], 'clases', 'Groups of students that learn together.', 'ˈklæsɪz'),
 'wishes': ('wish', 'iz', ['wish', 'wished'], 'deseos', 'Things you hope for.', 'ˈwɪʃɪz'),
 'matches': ('match', 'iz', ['match', 'matched'], 'fósforos o partidos', 'Sticks that make fire; or games between two teams.', 'ˈmætʃɪz'),
 'branches': ('branch', 'iz', ['branch', 'branched'], 'ramas', 'The arms of a tree.', 'ˈbɹæntʃɪz'),
 'torches': ('torch', 'iz', ['torch', 'torched'], 'antorchas', 'Sticks with fire at the end, used for light.', 'ˈtɔɹtʃɪz'),
 'flashes': ('flash', 'iz', ['flash', 'flashed'], 'destellos', 'Quick bursts of light.', 'ˈflæʃɪz'),
 'planets': ('planet', 's', ['planet', 'planetiz'], 'planetas', 'Large worlds that move around a star.', 'ˈplænɪts'),
 'limits': ('limit', 's', ['limit', 'limited'], 'límites', 'Points you may not go past.', 'ˈlɪmɪts'),
 'signals': ('signal', 'z', ['signal', 'signaled'], 'señales', 'Signs or sounds that send a message.', 'ˈsɪɡnəlz'),
 'establishes': ('establish', 'iz', ['establish', 'established'], 'establece', 'Sets up something that will last.', 'ɪˈstæblɪʃɪz'),
 'started': ('start', 'id', ['start', 'starting'], 'empezó', 'Began.', 'ˈstɑɹtɪd'),
 'wanted': ('want', 'id', ['want', 'wanting'], 'quería', 'Wished to have something.', 'ˈwɑntɪd'),
 'landed': ('land', 'id', ['land', 'landing'], 'aterrizó', 'Came down onto the ground.', 'ˈlændɪd'),
 'melted': ('melt', 'id', ['melt', 'melting'], 'se derritió', 'Turned from solid to liquid with heat.', 'ˈmɛltɪd'),
 'collected': ('collect', 'id', ['collect', 'collecting'], 'recogió o coleccionó', 'Brought things together in one place.', 'kəˈlɛktɪd'),
 'invented': ('invent', 'id', ['invent', 'inventing'], 'inventó', 'Made something no one had made before.', 'ɪnˈvɛntɪd'),
 'protected': ('protect', 'id', ['protect', 'protecting'], 'protegió', 'Kept safe from harm.', 'pɹəˈtɛktɪd'),
 'helped': ('help', 't', ['helpid', 'helping'], 'ayudó', 'Did something to make it easier for someone.', 'hɛlpt'),
 'jumped': ('jump', 't', ['jumpid', 'jumping'], 'saltó', 'Pushed off the ground into the air.', 'dʒʌmpt'),
 'stopped': ('stop', 't', ['stepped', 'stopping'], 'paró', 'Did not go any more.', 'stɑpt'),
 'dropped': ('drop', 't', ['drop', 'dropping'], 'dejó caer', 'Let something fall.', 'dɹɑpt'),
 'hoped': ('hope', 't', ['hopped', 'hoping'], 'esperaba', 'Wanted something to happen.', 'hoʊpt'),
 'marched': ('march', 't', ['marchid', 'marching'], 'marchó', 'Walked in step with a group.', 'mɑɹtʃt'),
 'finished': ('finish', 't', ['finish', 'finishing'], 'terminó', 'Came to the end; got it done.', 'ˈfɪnɪʃt'),
 'locked': ('lock', 't', ['lockid', 'locking'], 'cerró con llave', 'Shut with a lock.', 'lɑkt'),
 'attacked': ('attack', 't', ['attack', 'attacking'], 'atacó', 'Started a fight against.', 'əˈtækt'),
 'played': ('play', 'd', ['playid', 'playing'], 'jugó', 'Did something for fun; took part in a game.', 'pleɪd'),
 'turned': ('turn', 'd', ['turnid', 'turning'], 'giró', 'Moved to face a new way.', 'tɝnd'),
 'named': ('name', 'd', ['nameid', 'naming'], 'nombró', 'Gave a name to.', 'neɪmd'),
 'planned': ('plan', 'd', ['planed', 'planning'], 'planeó', 'Thought out what to do before doing it.', 'plænd'),
 'saved': ('save', 'd', ['saveid', 'saving'], 'salvó o guardó', 'Kept from harm; or kept for later.', 'seɪvd'),
 'opened': ('open', 'd', ['openid', 'opening'], 'abrió', 'Moved a door or lid so it was not shut.', 'ˈoʊpənd'),
 'making': ('make', 'ing', ['make', 'makes'], 'haciendo', 'Building or creating something now.', 'ˈmeɪkɪŋ'),
 'taking': ('take', 'ing', ['take', 'takes'], 'tomando o llevando', 'Getting and carrying something now.', 'ˈteɪkɪŋ'),
 'using': ('use', 'ing', ['use', 'used'], 'usando', 'Doing a job with a tool or thing now.', 'ˈjuzɪŋ'),
 'writing': ('write', 'ing', ['write', 'writes'], 'escribiendo', 'Putting words on paper or a screen now.', 'ˈɹaɪtɪŋ'),
 'getting': ('get', 'ing', ['get', 'gets'], 'obteniendo', 'Starting to have something now.', 'ˈɡɛtɪŋ'),
 'running': ('run', 'ing', ['run', 'runs'], 'corriendo', 'Moving fast on foot now.', 'ˈɹʌnɪŋ'),
 'stopping': ('stop', 'ing', ['stop', 'stopped'], 'parando', 'Coming to an end now.', 'ˈstɑpɪŋ'),
 'hoping': ('hope', 'ing', ['hopping', 'hoped'], 'esperando', 'Wanting something to happen.', 'ˈhoʊpɪŋ'),
 'playing': ('play', 'ing', ['play', 'played'], 'jugando', 'Having fun or taking part in a game now.', 'ˈpleɪɪŋ'),
 'sleeping': ('sleep', 'ing', ['sleep', 'sleeps'], 'durmiendo', 'Resting with eyes closed now.', 'ˈslipɪŋ'),
 'thinking': ('think', 'ing', ['think', 'thinks'], 'pensando', 'Using your mind now.', 'ˈθɪŋkɪŋ'),
 'standing': ('stand', 'ing', ['stand', 'stands'], 'de pie', 'Being up on your feet now.', 'ˈstændɪŋ'),
 'saving': ('save', 'ing', ['save', 'saved'], 'salvando o guardando', 'Keeping from harm, or keeping for later, now.', 'ˈseɪvɪŋ'),
 'driving': ('drive', 'ing', ['drive', 'drives'], 'conduciendo', 'Making a car or truck go now.', 'ˈdɹaɪvɪŋ'),
 'planning': ('plan', 'ing', ['planing', 'planned'], 'planeando', 'Thinking out what to do next.', 'ˈplænɪŋ'),
 'marching': ('march', 'ing', ['march', 'marched'], 'marchando', 'Walking in step with a group now.', 'ˈmɑɹtʃɪŋ'),
 'attacking': ('attack', 'ing', ['attack', 'attacked'], 'atacando', 'Fighting against someone now.', 'əˈtækɪŋ'),
 'jumping': ('jump', 'ing', ['jump', 'jumped'], 'saltando', 'Pushing off the ground into the air now.', 'ˈdʒʌmpɪŋ'),
 'expanding': ('expand', 'ing', ['expand', 'expanded'], 'expandiendo', 'Getting bigger.', 'ɪkˈspændɪŋ'),
 'finishing': ('finish', 'ing', ['finish', 'finished'], 'terminando', 'Getting to the end of something now.', 'ˈfɪnɪʃɪŋ'),
 'connecting': ('connect', 'ing', ['connect', 'connected'], 'conectando', 'Joining two things together.', 'kəˈnɛktɪŋ'),
 'exploding': ('explode', 'ing', ['explode', 'exploded'], 'explotando', 'Blowing up with a loud burst.', 'ɪkˈsploʊdɪŋ'),
}
COGNATE = {'points', 'plans', 'classes', 'planets', 'limits', 'signals', 'establishes', 'collected', 'invented', 'protected',
           'marched', 'attacked', 'using', 'marching', 'attacking', 'planned', 'planning', 'expanding', 'connecting', 'exploding'}

# made-up word: (base, ending sound, [near, far], IPA)
RUNES = {
 'zumps': ('zump', 's', ['zamps', 'zump'], 'zʌmps'),
 'clugs': ('clug', 'z', ['clogs', 'clug'], 'klʌɡz'),
 'plishes': ('plish', 'iz', ['plashes', 'plish'], 'ˈplɪʃɪz'),
 'flotches': ('flotch', 'iz', ['flatches', 'flotch'], 'ˈflɑtʃɪz'),
 'vumped': ('vump', 't', ['vemped', 'vumpid'], 'vʌmpt'),
 'jeshed': ('jesh', 't', ['jashed', 'jeshid'], 'dʒɛʃt'),
 'chibbed': ('chib', 'd', ['chabbed', 'chibid'], 'tʃɪbd'),
 'spoited': ('spoit', 'id', ['spouted', 'spoit'], 'ˈspɔɪtɪd'),
 'shogging': ('shog', 'ing', ['shugging', 'shog'], 'ˈʃɑɡɪŋ'),
 'blapping': ('blap', 'ing', ['blopping', 'blap'], 'ˈblæpɪŋ'),
 'flimping': ('flimp', 'ing', ['flumping', 'flimp'], 'ˈflɪmpɪŋ'),
 'zocking': ('zock', 'ing', ['zacking', 'zock'], 'ˈzɑkɪŋ'),
}

# The base word's own pattern (and vowelSound), as its row in an earlier level has it, so the mic checks the base with that
# level's rule (hope with the silent e rule, start with the ar rule). Short vowel bases need none.
BASE_RULE = {
 'day': ('ay', 'a_e'), 'thing': ('ng', None), 'hand': ('nd', None), 'point': ('oi', 'oi'), 'plan': ('a', None),
 'rule': ('u_e', 'u_e_oo'), 'step': ('st', None), 'stone': ('o_e', None), 'lock': ('ck', None), 'box': ('o', None),
 'class': ('floss', None), 'wish': ('sh', None), 'match': ('tch', None), 'branch': ('ch', None), 'torch': ('or', 'or'),
 'flash': ('sh', None), 'planet': ('flex', None), 'limit': ('flex', None), 'signal': ('vccv', None),
 'establish': ('multi3', None), 'start': ('ar', 'ar'), 'want': ('w_rule', 'o'), 'land': ('nd', None), 'melt': ('lt', None),
 'collect': ('vccv', None), 'invent': ('vccv', None), 'protect': ('open', None), 'help': ('lp', None), 'jump': ('mp', None),
 'stop': ('st', None), 'drop': ('dr', None), 'hope': ('o_e', None), 'march': ('ar', 'ar'), 'finish': ('flex', None),
 'attack': ('vccv', None), 'play': ('ay', 'a_e'), 'turn': ('ur', 'er'), 'name': ('a_e', None), 'save': ('a_e', None),
 'open': ('open', None), 'make': ('a_e', None), 'take': ('a_e', None), 'use': ('u_e', None), 'write': ('kn_wr', 'i_e'),
 'get': ('e', None), 'run': ('u', None), 'sleep': ('ee', 'e_e'), 'think': ('nk', None), 'stand': ('nd', None),
 'drive': ('i_e', None), 'expand': ('vccv', None), 'connect': ('vccv', None), 'explode': ('vcccv', None),
}

# How each choice that has no clip yet sounds: (hint, IPA). Real words need no hint.
CHOICE_IPA = {
 'stains': ('staynz', 'steɪnz'),
 'dayiz': ('DAY-iz', 'ˈdeɪɪz'), 'thingiz': ('THING-iz', 'ˈθɪŋɪz'), 
 'planetiz': ('PLAN-et-iz', 'ˈplænɪtɪz'), 'helpid': ('HELP-id', 'ˈhɛlpɪd'), 'jumpid': ('JUMP-id', 'ˈdʒʌmpɪd'),
 
 'marchid': ('MARCH-id', 'ˈmɑɹtʃɪd'), 'lockid': ('LOCK-id', 'ˈlɑkɪd'),
 'playid': ('PLAY-id', 'ˈpleɪɪd'), 'turnid': ('TURN-id', 'ˈtɝnɪd'),
 'nameid': ('NAME-id', 'ˈneɪmɪd'), 'saveid': ('SAVE-id', 'ˈseɪvɪd'), 'openid': ('OH-pen-id', 'ˈoʊpənɪd'),
 
 'planed': ('playnd, one beat', 'pleɪnd'), 'planing': ('PLAY-ning', 'ˈpleɪnɪŋ'),
 'hopped': ('hopt', 'hɑpt'), 'hopping': ('HOP-ing', 'ˈhɑpɪŋ'),
 'branch': ('branch', 'bɹæntʃ'), 'invent': ('in-VENT', 'ɪnˈvɛnt'),
 'expand': ('eks-PAND', 'ɪkˈspænd'),
 'handed': ('HAN-did', 'ˈhændɪd'), 'pointed': ('POYN-tid', 'ˈpɔɪntɪd'), 'ruled': ('roold', 'ɹuld'), 'stepped': ('stept', 'stɛpt'),
 'limited': ('LIM-i-tid', 'ˈlɪmɪtɪd'), 'signaled': ('SIG-nuld', 'ˈsɪɡnəld'), 'established': ('es-TAB-lisht', 'ɪˈstæblɪʃt'),
 'boxing': ('BOK-sing', 'ˈbɑksɪŋ'), 'classed': ('klast', 'klæst'), 'wished': ('wisht', 'wɪʃt'), 'matched': ('macht', 'mætʃt'),
 'branched': ('brancht', 'bɹæntʃt'), 'torched': ('torcht', 'tɔɹtʃt'), 'flashed': ('flasht', 'flæʃt'),
 'starting': ('STAR-ting', 'ˈstɑɹtɪŋ'), 'wanting': ('WAHN-ting', 'ˈwɑntɪŋ'), 'landing': ('LAN-ding', 'ˈlændɪŋ'),
 'melting': ('MEL-ting', 'ˈmɛltɪŋ'), 'collecting': ('kuh-LEK-ting', 'kəˈlɛktɪŋ'), 'inventing': ('in-VEN-ting', 'ɪnˈvɛntɪŋ'),
 'protecting': ('pruh-TEK-ting', 'pɹəˈtɛktɪŋ'), 'helping': ('HEL-ping', 'ˈhɛlpɪŋ'), 'dropping': ('DROP-ing', 'ˈdɹɑpɪŋ'),
 'locking': ('LOK-ing', 'ˈlɑkɪŋ'), 'turning': ('TUR-ning', 'ˈtɝnɪŋ'), 'naming': ('NAY-ming', 'ˈneɪmɪŋ'), 'opening': ('OH-pen-ing', 'ˈoʊpənɪŋ'),
 'takes': ('tayks', 'teɪks'), 'used': ('yoozd', 'juzd'), 'writes': ('rites', 'ɹaɪts'), 'gets': ('gets', 'ɡɛts'),
 'sleeps': ('sleeps', 'slips'), 'thinks': ('thinks', 'θɪŋks'), 'stands': ('standz', 'stændz'), 'drives': ('dryvz', 'dɹaɪvz'),
 'expanded': ('eks-PAN-did', 'ɪkˈspændɪd'), 'connected': ('kuh-NEK-tid', 'kəˈnɛktɪd'), 'exploded': ('eks-PLOH-did', 'ɪkˈsploʊdɪd'),
}
RUNE_CHOICE_IPA = {
 'zamps': ('zamps', 'zæmps'), 'clogs': ('klogz', 'klɑɡz'), 'spouted': ('SPOW-tid', 'ˈspaʊtɪd'),
 'blopping': ('BLOP-ing', 'ˈblɑpɪŋ'), 'zacking': ('ZAK-ing', 'ˈzækɪŋ'),
 
 'plashes': ('PLASH-iz', 'ˈplæʃɪz'), 'plish': ('plish', 'plɪʃ'), 'flatches': ('FLATCH-iz', 'ˈflætʃɪz'), 'flotch': ('flotch', 'flɑtʃ'),
 'vemped': ('vempt, one beat', 'vɛmpt'), 'vumpid': ('VUMP-id', 'ˈvʌmpɪd'), 'jashed': ('jasht, one beat', 'dʒæʃt'),
 'jeshid': ('JESH-id', 'ˈdʒɛʃɪd'), 'chabbed': ('chabd, one beat', 'tʃæbd'), 'chibid': ('CHIB-id', 'ˈtʃɪbɪd'),
 'shugging': ('SHUG-ing', 'ˈʃʌɡɪŋ'), 'shog': ('shog', 'ʃɑɡ'),
 'flumping': ('FLUM-ping', 'ˈflʌmpɪŋ'), 'flimp': ('flimp', 'flɪmp'),
 
}
# S-378: the bases zump, clug, blap and zock (World 2) and spoit (World 4) are older runes that already have clips.
RUNE_BASE_IPA = {'zump': ('zump', 'zʌmp'), 'clug': ('clug', 'klʌɡ'), 'spoit': ('spoyt', 'spɔɪt'), 'blap': ('blap', 'blæp'), 'zock': ('zock', 'zɑk'),
                 'vump': ('vump', 'vʌmp'), 'jesh': ('jesh', 'dʒɛʃ'), 'chib': ('chib', 'tʃɪb')}
# Ending clips that do not exist yet. syl:id (/ɪd/) was recorded for Skyport Docks (sol | id).
END_KEY = {'s': 'snd:s', 'z': 'snd:z', 't': 'snd:t', 'd': 'snd:d', 'id': 'syl:id', 'iz': 'syl:iz', 'ing': 'syl:ing'}
SYL_IPA = {'syl:iz': ('iz, as at the end of boxes', 'ɪz'), 'syl:ing': ('ing, as at the end of jumping', 'ɪŋ')}


def tiles(w, base, end):
    suf = {'s': 's', 'z': 's', 't': 'ed', 'd': 'ed', 'id': 'ed', 'iz': 'es', 'ing': 'ing'}[end]
    assert w.endswith(suf), w
    stem = w[:-len(suf)]
    if stem == base: return [stem, suf], None
    if stem == base[:-1] and base.endswith('e'): return [stem, suf], 'drop_e'
    assert stem == base + base[-1], (w, base)
    return [stem, suf], 'dbl'


def end_ok(base_ipa, end):
    """The ending's sound follows the rule on the card."""
    last = base_ipa[-1]
    if end in ('t', 'd', 'id'): return end == ('id' if last in 'td' else 't' if last in 'pkfsʃθ' or base_ipa.endswith('tʃ') else 'd')
    if end in ('s', 'z', 'iz'): return end == ('iz' if last in 'szʃʒ' else 's' if last in 'ptkfθ' else 'z')
    return True


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w7-l1'][0]
    ip = json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8'))
    real, runes = [], []
    for pe in me['realWords']:
        w = pe['w']; base, end, opts, es, _, wipa = WORDS[w]
        assert pe['morph'].split('+')[0] == base, w
        t, rule = tiles(w, base, end)
        b = ip.get(base) or CHOICE_IPA[base][1]
        assert end_ok(b.replace('ˈ', ''), end), (w, b, end)
        assert base in BASE_RULE, base
        e = dict(w=w, kind='real', pattern=pe['pattern'], tiles=t, targetTileIdx=1, options=opts, es=es, base=base, end=end, rule=rule)
        if w in COGNATE: e['cognate'] = True
        real.append(e)
    for pe in me['runes']:
        w = pe['w']; base, end, opts, wipa = RUNES[w]
        assert pe['morph'].split('+')[0] == base and pe.get('noSpeak'), w
        b = (RUNE_CHOICE_IPA.get(base) or RUNE_BASE_IPA[base])[1]
        assert end_ok(b, end), (w, b, end)
        t, rule = tiles(w, base, end)
        runes.append(dict(w=w, kind='rune', pattern=pe['pattern'], tiles=t, targetTileIdx=1, options=opts, azureRef=w,
                          noSpeak=True, base=base, end=end, rule=rule))
    for e in real + runes:
        assert len(set(e['options'])) == 2 and e['w'] not in e['options'], e['w']
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real}
    cnt = {}
    for e in real: cnt[e['pattern']] = cnt.get(e['pattern'], 0) + 1
    assert cnt == {'s_es': 20, 'ed': 22, 'ing': 22}, cnt
    from check_decodable import blocked, sounds_blocked
    for w in {o for e in real + runes for o in [e['w'], e['base'], *e['options']]}:
        assert not blocked(w) and not sounds_blocked(w), ('blocked or sounds blocked', w)
    return real, runes


def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"


def row(e):
    p = ['w: %s' % q(e['w']), "kind: '%s'" % e['kind'], "pattern: '%s'" % e['pattern'],
         'tiles: [%s]' % ', '.join(q(t) for t in e['tiles']), 'targetTileIdx: 1',
         'options: [%s]' % ', '.join(q(t) for t in e['options'])]
    if 'es' in e: p.append('es: %s' % q(e['es']))
    if e.get('cognate'): p.append('cognate: true')
    if 'azureRef' in e: p.append('azureRef: %s' % q(e['azureRef']))
    if e.get('noSpeak'): p.append('noSpeak: true')
    return '  { ' + ', '.join(p) + ' },'


def ts(real, runes):
    return '\n'.join(['export const W7_L1_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W7_L1_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


def table(real, runes):
    out = []
    for e in real + runes:
        p = ['base: %s' % q(e['base']), "end: '%s'" % e['end']]
        if e['kind'] == 'real':
            pat, vs = BASE_RULE[e['base']]
            p.append('basePattern: %s' % q(pat))
            if vs: p.append('baseSound: %s' % q(vs))
        if e['rule']: p.append("rule: '%s'" % e['rule'])
        out.append('  %s: { %s },' % (e['w'], ', '.join(p)))
    return '\n'.join(out) + '\n'


def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[3]), q(v[4])) for w, v in WORDS.items())


def clips(real, runes):
    """Every clip the words need: key -> (group, hint or None, IPA)."""
    out = {}
    for w, v in WORDS.items(): out[w] = ('word', None, v[5])
    for w, v in RUNES.items(): out[w] = ('rune', None, v[3])
    for e in real:
        for o in [*e['options'], e['base']]:
            if o in out: continue
            out[o] = ('choice', *CHOICE_IPA[o]) if o in CHOICE_IPA else ('have', None, None)
    for e in runes:
        for o in [*e['options'], e['base']]:
            if o not in out: out[o] = ('runeChoice', *(RUNE_CHOICE_IPA.get(o) or RUNE_BASE_IPA[o]))
    for k, v in SYL_IPA.items(): out[k] = ('syl', *v)
    return out


if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    out('--ts', ts(real, runes)); out('--table', table(real, runes)); out('--gloss', gloss() + '\n')
    c = clips(real, runes)
    out('--words', ' '.join(sorted(k for k in c if ':' not in k)))
    out('--ipa', json.dumps(c, ensure_ascii=False, indent=1) + '\n')
    ip = json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8'))
    bad = [k for k, v in c.items() if v[0] == 'have' and k not in ip]
    clash = [(k, v[2], ip[k]) for k, v in c.items() if v[2] and k in ip and ip[k].replace('ˈ', '') != v[2].replace('ˈ', '')]
    print(len(real), 'words,', len(runes), 'runes,', len([k for k in c if k not in ip]), 'new clips; no clip and no sound:', bad, 'clash:', clash)
