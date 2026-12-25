"""W8-L1 Rift Edge word list (Claude, Dec 25, stage 2, prompts S-447 and S-448). Locks con_com, in_im, ex_sub, inter_trans. Pool
from docs/word-plan.json (level w8-l1, written by tools/power-plan/step9w8l1/mkpool.py): 64 real words, 12 made-up words (tap
only). docs/DESIGN.md section 38; brief docs/BRIEF-W8-L1.md section 10.
Tiles: the prefix is always the first tile (inter- is one tile), then the base, split into its beats when it has more than one.
Tap choices are sound buttons: near = the same base with another prefix or none, far = the same prefix on another base. Every
choice for a real word is a real word.
Run: python3 -I tools/studio-tests/w8l1_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l1_list import q, row
from w7l2_list import sounds

# word: (near, far, Spanish, English meaning, IPA)
WORDS = {
 'connect': ('reconnect', 'condense', 'conectar', 'To join or link things.', 'kəˈnɛkt'),
 'conclude': ('include', 'consult', 'concluir', 'To end; or to decide after you think it over.', 'kənˈklud'),
 'consult': ('insult', 'condense', 'consultar', 'To ask someone who knows for advice.', 'kənˈsʌlt'),
 'confuse': ('refuse', 'conclude', 'confundir', 'To make something hard to understand.', 'kənˈfjuz'),
 'convince': ('condense', 'consult', 'convencer', 'To get someone to believe something.', 'kənˈvɪns'),
 'condense': ('dense', 'convince', 'condensar', 'To make something shorter or more tightly packed.', 'kənˈdɛns'),
 'concrete': ('complete', 'conclude', 'concreto', 'A hard mix of sand, stone and water used to build.', 'ˈkɑnkɹit'),
 'contain': ('retain', 'confuse', 'contener', 'To hold something inside.', 'kənˈteɪn'),
 'combine': ('confine', 'compete', 'combinar', 'To put things together into one.', 'kəmˈbaɪn'),
 'compare': ('prepare', 'complain', 'comparar', 'To see how things are alike and different.', 'kəmˈpɛɹ'),
 'complete': ('concrete', 'complain', 'completo o completar', 'Whole; or to finish.', 'kəmˈplit'),
 'compete': ('complete', 'compute', 'competir', 'To try to win.', 'kəmˈpit'),
 'compute': ('dispute', 'compete', 'calcular', 'To work out a number or an answer.', 'kəmˈpjut'),
 'command': ('demand', 'commit', 'ordenar o mandar', 'To give an order.', 'kəˈmænd'),
 'commit': ('submit', 'command', 'comprometerse', 'To promise that you will do something.', 'kəˈmɪt'),
 'complain': ('explain', 'complete', 'quejarse', 'To say that you are not happy about something.', 'kəmˈpleɪn'),
 'include': ('exclude', 'inflate', 'incluir', 'To make something part of a group.', 'ɪnˈklud'),
 'invent': ('prevent', 'inspect', 'inventar', 'To make something that no one has made before.', 'ɪnˈvɛnt'),
 'inflate': ('deflate', 'inhale', 'inflar', 'To fill something with air.', 'ɪnˈfleɪt'),
 'inhale': ('exhale', 'inflate', 'inhalar', 'To breathe in.', 'ɪnˈheɪl'),
 'inspect': ('respect', 'invent', 'inspeccionar', 'To look at closely.', 'ɪnˈspɛkt'),
 'inactive': ('active', 'indirect', 'inactivo', 'Not moving or not working.', 'ɪnˈæktɪv'),
 'indirect': ('direct', 'inactive', 'indirecto', 'Not going straight to the point or the place.', 'ɪndəˈɹɛkt'),
 'invisible': ('visible', 'incredible', 'invisible', 'Not able to be seen.', 'ɪnˈvɪzəbəl'),
 'import': ('export', 'impact', 'importar', 'To bring things in from another country.', 'ɪmˈpɔɹt'),
 'impress': ('express', 'impose', 'impresionar', 'To make someone think well of you.', 'ɪmˈpɹɛs'),
 'impossible': ('possible', 'impolite', 'imposible', 'Not able to happen or be done.', 'ɪmˈpɑsəbəl'),
 'imperfect': ('perfect', 'impolite', 'imperfecto', 'Not perfect; it has a mistake.', 'ɪmˈpɝfɪkt'),
 'impolite': ('polite', 'imperfect', 'descortés', 'Rude; not polite.', 'ɪmpəˈlaɪt'),
 'impact': ('pact', 'import', 'impacto', 'A hard hit, or a big effect.', 'ˈɪmpækt'),
 'impose': ('expose', 'impress', 'imponer', 'To make people follow a rule or pay a cost.', 'ɪmˈpoʊz'),
 'impulse': ('pulse', 'impact', 'impulso', 'A quick wish to do something before you think.', 'ˈɪmpʌls'),
 'exhale': ('inhale', 'explode', 'exhalar', 'To breathe out.', 'ɛksˈheɪl'),
 'expand': ('extend', 'expel', 'expandir', 'To get bigger.', 'ɪkˈspænd'),
 'extend': ('intend', 'expand', 'extender', 'To make longer, or to reach out.', 'ɪkˈstɛnd'),
 'explode': ('implode', 'exclaim', 'explotar', 'To burst with a loud bang.', 'ɪkˈsploʊd'),
 'exclude': ('include', 'exclaim', 'excluir', 'To leave someone or something out.', 'ɪkˈsklud'),
 'exclaim': ('claim', 'exclude', 'exclamar', 'To shout out with strong feeling.', 'ɪkˈskleɪm'),
 'export': ('import', 'expel', 'exportar', 'To send things out to sell in another country.', 'ˈɛkspɔɹt'),
 'expel': ('compel', 'expand', 'expulsar', 'To force someone or something out.', 'ɪkˈspɛl'),
 'submarine': ('marine', 'submerge', 'submarino', 'A ship that can travel under water.', 'sʌbməˈɹin'),
 'submerge': ('merge', 'submarine', 'sumergir', 'To put or go under water.', 'səbˈmɝdʒ'),
 'subtract': ('distract', 'submit', 'restar', 'To take away a number.', 'səbˈtɹækt'),
 'subway': ('way', 'subset', 'metro', 'A train that runs under a city.', 'ˈsʌbweɪ'),
 'submit': ('commit', 'subset', 'entregar', 'To hand in your work, or to give in.', 'səbˈmɪt'),
 'subzero': ('zero', 'subtitle', 'bajo cero', 'Colder than zero.', 'sʌbˈziɹoʊ'),
 'subset': ('reset', 'submit', 'subconjunto', 'A small group that is part of a bigger group.', 'ˈsʌbsɛt'),
 'subtitle': ('title', 'subzero', 'subtítulo', 'Words at the bottom of a screen that show what people say.', 'ˈsʌbtaɪtəl'),
 'interact': ('react', 'interject', 'interactuar', 'To talk or work with others.', 'ɪntɚˈækt'),
 'intersect': ('insect', 'intercept', 'cruzarse', 'To cross each other, like two roads.', 'ɪntɚˈsɛkt'),
 'interlock': ('unlock', 'internet', 'entrelazar', 'To fit together tightly, like links in a chain.', 'ɪntɚˈlɑk'),
 'internet': ('net', 'interact', 'internet', 'The network that links computers around the world.', 'ˈɪntɚnɛt'),
 'intercept': ('concept', 'intersect', 'interceptar', 'To stop something on its way.', 'ɪntɚˈsɛpt'),
 'interstate': ('state', 'interact', 'entre estados', 'Going from one state to another, like a big road.', 'ˈɪntɚsteɪt'),
 'interrupt': ('erupt', 'interact', 'interrumpir', 'To break in while someone is talking or working.', 'ɪntəˈɹʌpt'),
 'interject': ('reject', 'intersect', 'interponer', 'To put in a word while others are talking.', 'ɪntɚˈdʒɛkt'),
 'transport': ('import', 'transform', 'transportar', 'To carry people or things from one place to another.', 'tɹænsˈpɔɹt'),
 'transform': ('perform', 'transport', 'transformar', 'To change into something very different.', 'tɹænsˈfɔɹm'),
 'transmit': ('submit', 'transplant', 'transmitir', 'To send a message or a signal.', 'tɹænzˈmɪt'),
 'translate': ('relate', 'transplant', 'traducir', 'To say the same thing in another language.', 'tɹænzˈleɪt'),
 'transfer': ('prefer', 'transform', 'transferir', 'To move from one place to another.', 'tɹænsˈfɝ'),
 'transplant': ('plant', 'translate', 'trasplantar', 'To move a plant, or a body part, to a new place.', 'tɹænsˈplænt'),
 'transaction': ('action', 'transplant', 'transacción', 'A trade or a payment.', 'tɹænˈzækʃən'),
 'transit': ('transmit', 'transfer', 'tránsito', 'The act of moving from one place to another.', 'ˈtɹænzɪt'),
}
# The Spanish word looks and means nearly the same.
COGNATE = set('connect conclude consult confuse convince condense concrete contain combine compare complete compete include invent inflate '
              'inhale inspect inactive indirect invisible import impossible imperfect impact impose impulse exhale expand extend explode '
              'exclude exclaim export expel submarine submerge subset subtitle interact internet intercept interrupt transport transform '
              'transmit transfer transplant transaction transit'.split())
# made-up word: (near = a World 7 made-up word on the same base, far = another one of this level, IPA)
RUNES = {
 'conflimp': ('reflimp', 'convump', 'kɑnˈflɪmp'), 'comblap': ('unblap', 'convump', 'kɑmˈblæp'), 'convump': ('prevump', 'conflimp', 'kɑnˈvʌmp'),
 'inshog': ('unshog', 'inchib', 'ɪnˈʃɑɡ'), 'implish': ('misplish', 'inshog', 'ɪmˈplɪʃ'), 'inchib': ('rechib', 'inshog', 'ɪnˈtʃɪb'),
 'exclug': ('disclug', 'exvump', 'ɛksˈklʌɡ'), 'subflotch': ('disflotch', 'exclug', 'sʌbˈflɑtʃ'), 'exvump': ('prevump', 'exclug', 'ɛksˈvʌmp'),
 'interzump': ('unzump', 'interflimp', 'ɪntɚˈzʌmp'), 'transblap': ('unblap', 'interzump', 'tɹænsˈblæp'), 'interflimp': ('reflimp', 'interzump', 'ɪntɚˈflɪmp'),
}
RUNE_SAY = {'conflimp': 'con-FLIMP', 'comblap': 'com-BLAP', 'convump': 'con-VUMP', 'inshog': 'in-SHOG', 'implish': 'im-PLISH', 'inchib': 'in-CHIB',
            'exclug': 'eks-CLUG', 'subflotch': 'sub-FLOTCH', 'exvump': 'eks-VUMP', 'interzump': 'inter-ZUMP', 'transblap': 'trans-BLAP', 'interflimp': 'inter-FLIMP'}

PREFIX = {'con_com': ('con', 'com'), 'in_im': ('in', 'im'), 'ex_sub': ('ex', 'sub'), 'inter_trans': ('inter', 'trans')}
# A base that is a word by itself, which a student may have read with the prefix left off.
BASE = {w: b for w, b in dict(
    condense='dense', inactive='active', indirect='direct', invisible='visible', impossible='possible', imperfect='perfect', impolite='polite',
    impact='pact', impulse='pulse', exclaim='claim', submarine='marine', submerge='merge', subway='way', subset='set', subzero='zero',
    subtitle='title', interact='act', interlock='lock', internet='net', interstate='state', transform='form', translate='late',
    transplant='plant', transaction='action',
    confuse='fuse', complain='plain', invent='vent', impress='press', **{'import': 'port'}, export='port', transport='port').items()}
# The in- and im- words where the prefix means not (the others mean in, or their parts do not add up).
NOT = ['inactive', 'indirect', 'invisible', 'impossible', 'imperfect', 'impolite']
PLAIN = {'sub', 'fuse', 'pare', 'vent', 'port', 'pulse', 'claim', 'merge', 'way', 'set', 'act', 'lock', 'net', 'state', 'form', 'late',
         'dense', 'press', 'plant', 'flimp', 'blap', 'vump', 'shog', 'plish', 'chib', 'clug', 'flotch', 'zump'}  # tiles that play a word's own clip
PARTS = {'indirect': {2: 'base:wreck'}, 'invisible': {2: 'syl:able'}, 'impossible': {2: 'syl:able'}}
SYL_NEW = {
 'syl:inter': ('ˈɪntɚ', 'inter, as at the start of internet'), 'syl:clude': ('klud', 'clood, as at the end of include'),
 'syl:sult': ('sʌlt', 'sult, as at the end of consult'), 'syl:vince': ('vɪns', 'vinss, as at the end of convince'),
 'syl:crete': ('kɹit', 'creet, as at the end of concrete'), 'syl:tain': ('teɪn', 'tane, as at the end of contain'),
 'syl:bine': ('baɪn', 'bine, rhymes with fine, as at the end of combine'), 'syl:pete': ('pit', 'peet, as at the end of compete'),
 'syl:pute': ('pjut', 'pyoot, as at the end of compute'), 'syl:mand': ('mænd', 'mand, as at the end of command'),
 'syl:flate': ('fleɪt', 'flate, rhymes with late, as at the end of inflate'), 'syl:hale': ('heɪl', 'hale, as at the end of inhale'),
 'syl:tive': ('tɪv', 'tiv, as at the end of active'), 'syl:pose': ('poʊz', 'poze, as at the end of impose'),
 'syl:pand': ('pænd', 'pand, as at the end of expand'), 'syl:tend': ('tɛnd', 'tend, as at the end of extend'),
 'syl:ma': ('mə', 'muh, as in the middle of submarine'), 'syl:rine': ('ɹin', 'reen, as at the end of submarine'),
}
# Tap choices, bases and one-word tiles with no clip in the Studio yet (all real words).
NEW_IPA = {
 'insult': 'ɪnˈsʌlt', 'refuse': 'ɹɪˈfjuz', 'dense': 'dɛns', 'retain': 'ɹɪˈteɪn', 'confine': 'kənˈfaɪn', 'dispute': 'dɪˈspjut',
 'demand': 'dɪˈmænd', 'deflate': 'dɪˈfleɪt', 'active': 'ˈæktɪv', 'express': 'ɪkˈspɹɛs', 'polite': 'pəˈlaɪt', 'pact': 'pækt',
 'expose': 'ɪkˈspoʊz', 'intend': 'ɪnˈtɛnd', 'implode': 'ɪmˈploʊd', 'compel': 'kəmˈpɛl', 'marine': 'məˈɹin', 'concept': 'ˈkɑnsɛpt',
 'relate': 'ɹɪˈleɪt', 'prefer': 'pɹɪˈfɝ', 'plant': 'plænt', 'press': 'pɹɛs',
}

SHARED = ('connect', 'command', 'commit', 'transaction', 'transit')  # one n, m or z sound for the end of the prefix and the start of the base
# How the checker writes a word's sounds, where that is not the IPA above.
CHECKER = {'compute': 'k ə m p ju t', 'confuse': 'k ə n f ju z', 'interact': 'ɪ n t ə ɹ æ k t', 'subzero': 's ʌ b z ɪɹ oʊ'}
# The vowel that carries the base, when it is not the word's loudest vowel (submarine is loud on its last beat; internet on its first).
VOWELS_ = ('i', 'u', 'ju', 'eɪ', 'aɪ', 'oʊ', 'ɛ', 'æ', 'ɪ', 'ɑ', 'ʌ')


def vowel_places():
    """TypeScript rows for the loud vowel of the base: [its place among the checker's sounds, how many sounds]."""
    loud, rv = [], []
    for w, v in WORDS.items():
        s = v[4]; al = CHECKER[w].split(' ') if w in CHECKER else sounds(s)
        p = next(x for t in PREFIX.values() for x in sorted(t, key=len, reverse=True) if w.startswith(x) and (x != 'in' or not w.startswith('inter')))
        n = {'con': 3, 'com': 3, 'in': 2, 'im': 2, 'ex': 3, 'sub': 3, 'inter': 4, 'trans': 5}[p] - (1 if w in SHARED else 0)
        rs = [i for i in range(n, len(al)) if al[i] in ('ɔɹ', 'ɑɹ', 'ɝ')]
        for i in rs: rv.append('%s: [[%d, %d]]' % (w, i, len(al)))
        if 'ˈ' in s and len(sounds(s.split('ˈ')[0])) >= n - 1: st = len(sounds(s.split('ˈ')[0]))
        else: st = n
        at = [i for i in range(st, len(al)) if al[i] in VOWELS_]
        if at and not (rs and rs[0] < at[0]): loud.append('%s: [%d, %d]' % (w, at[0], len(al)))
    return loud, rv


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w8-l1'][0]
    real, runes = [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'; src = RUNES[w] if rune else WORDS[w]
        t = pe['tiles']; assert ''.join(t) == w and t[0] in PREFIX[pe['pattern']], w
        near, far = src[:2]; assert len({w, near, far}) == 3, w
        assert far.startswith(t[0]) or rune or (w, far) in {('interact', 'interject')}, (w, far)
        # The split mark sits before the target tile: after the prefix.
        e = dict(w=w, kind=pe['kind'], pattern=pe['pattern'], tiles=t, targetTileIdx=1, options=[near, far], prefix=t[0])
        if w in BASE: e['base'] = BASE[w]
        if rune: assert pe.get('noSpeak'), w; e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            e['es'] = src[2]
            if w in COGNATE: e['cognate'] = True
            real.append(e)
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    assert COGNATE <= set(WORDS) and set(BASE) <= set(WORDS)
    from check_decodable import blocked, sounds_blocked
    bad = [w for w in {o for e in real + runes for o in [e['w'], *e['tiles'], *e['options']]} if blocked(w) or sounds_blocked(w)]
    print('look at by hand:', bad, file=sys.stderr)
    return real, runes


def part_keys(e):
    """The sound key of every tile."""
    mine = PARTS.get(e['w'], {})
    return [mine.get(i) or ('base:' + t if t in PLAIN else 'syl:' + t) for i, t in enumerate(e['tiles'])]


def ts(real, runes):
    return '\n'.join(['export const W8_L1_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W8_L1_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


def table(real, runes):
    out = []
    for e in real + runes:
        p = ["prefix: '%s'" % e['prefix']]
        if 'base' in e: p.append('base: %s' % q(e['base']))
        if e['w'] in SHARED: p.append('shared: true')
        p.append('sounds: [%s]' % ', '.join(q(k) for k in part_keys(e)))
        out.append('  %s: { %s },' % (e['w'], ', '.join(p)))
    return '\n'.join(out) + '\n'


def gloss(skip=()):
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[2]), q(v[3])) for w, v in WORDS.items() if w not in skip)


def need(real, runes):
    return {o for e in real + runes for o in [e['w'], *e['options'], *([e['base']] if 'base' in e else [])]} | \
           {k[5:] if k.startswith('base:') else k for e in real + runes for k in part_keys(e)}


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
    print(len(real), 'words,', len(runes), 'runes')
