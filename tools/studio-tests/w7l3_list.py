"""W7-L3 Gilded Crypt word list (Claude, Dec 23, stage 2, prompts S-395 and S-396). Locks un, re, pre, dis_mis. Pool from
docs/word-plan.json (level w7-l3, written by tools/power-plan/step9w7l3/mkpool.py): 64 real words, 12 made-up words (tap
only). docs/DESIGN.md section 35; brief docs/BRIEF-W7-L3.md section 10.
Tiles: the prefix, then the base in one tile (un | lock) or in its beats (un | ex | pect | ed). The split mark sits right after
the prefix, so targetTileIdx is 1. The prefix tile plays the prefix; a one-tile base plays the base word; a beat plays its part.
Tap choices are sound buttons: near = the same base with another prefix or with none, far = the same prefix on another base.
Every choice for a real word is a real word. PARTS lists only the beats that do not play syl:<spelling>.
Run: python3 -I tools/studio-tests/w7l3_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l1_list import q, row
from w7l2_list import sounds

# word: (near, far, Spanish, English meaning, IPA)
WORDS = {
 'unlock': ('lock', 'unpack', 'abrir con llave', 'To open something that was locked.', 'ʌnˈlɑk'),
 'unfair': ('fair', 'unfold', 'injusto', 'Not right or equal for everyone.', 'ʌnˈfɛɹ'),
 'unsafe': ('safe', 'unseen', 'peligroso', 'Likely to get someone hurt.', 'ʌnˈseɪf'),
 'unclear': ('clear', 'uncommon', 'confuso o poco claro', 'Hard to see, hear or understand.', 'ʌnˈklɪɹ'),
 'unseen': ('seen', 'unsafe', 'sin ser visto', 'Not seen by anyone.', 'ʌnˈsin'),
 'unpack': ('repack', 'unlock', 'desempacar', 'To take things out of a bag or box.', 'ʌnˈpæk'),
 'unfold': ('fold', 'unfair', 'desdoblar', 'To open something that was folded.', 'ʌnˈfoʊld'),
 'unhappy': ('happy', 'uneven', 'infeliz', 'Sad; not pleased.', 'ʌnˈhæpi'),
 'uncommon': ('common', 'unclear', 'poco común', 'Not seen or found very often.', 'ʌnˈkɑmən'),
 'unexpected': ('expected', 'unprotected', 'inesperado', 'Happening when no one thought it would.', 'ˌʌnɪkˈspɛktɪd'),
 'unfinished': ('finished', 'unlimited', 'sin terminar', 'Not done yet.', 'ʌnˈfɪnɪʃt'),
 'unprotected': ('protected', 'unexpected', 'sin protección', 'With nothing to keep it safe.', 'ˌʌnpɹəˈtɛktɪd'),
 'unlimited': ('limited', 'unfinished', 'ilimitado', 'With no end to how much you can have.', 'ʌnˈlɪmɪtɪd'),
 'unstable': ('stable', 'unbroken', 'inestable', 'Likely to fall, change or break.', 'ʌnˈsteɪbəl'),
 'unbroken': ('broken', 'unstable', 'intacto o sin interrupción', 'Whole; or going on with no gap.', 'ʌnˈbɹoʊkən'),
 'uneven': ('even', 'unhappy', 'desigual', 'Not flat, or not the same all over.', 'ʌnˈivən'),
 'restart': ('start', 'restore', 'empezar de nuevo', 'To start again.', 'ɹiˈstɑɹt'),
 'refill': ('fill', 'replay', 'volver a llenar', 'To make something full again.', 'ɹiˈfɪl'),
 'rewrite': ('write', 'reuse', 'volver a escribir', 'To write something again in a better way.', 'ɹiˈɹaɪt'),
 'replay': ('play', 'replace', 'volver a jugar o ver', 'To play or watch something again.', 'ɹiˈpleɪ'),
 'reuse': ('misuse', 'rewrite', 'volver a usar', 'To use something again.', 'ɹiˈjuz'),
 'repay': ('prepay', 'replay', 'devolver dinero', 'To give back money you owe.', 'ɹiˈpeɪ'),
 'return': ('turn', 'rejoin', 'regresar o devolver', 'To come back; or to give back.', 'ɹɪˈtɝn'),
 'rejoin': ('join', 'return', 'volver a unirse', 'To join a group again.', 'ɹiˈdʒɔɪn'),
 'replace': ('misplace', 'replay', 'reemplazar', 'To put a new thing where the old one was.', 'ɹɪˈpleɪs'),
 'recharge': ('charge', 'reconnect', 'recargar', 'To fill with power again.', 'ɹiˈtʃɑɹdʒ'),
 'reconnect': ('disconnect', 'reconsider', 'volver a conectar', 'To join two things again.', 'ˌɹikəˈnɛkt'),
 'reconsider': ('consider', 'reconstruct', 'reconsiderar', 'To think about a choice again.', 'ˌɹikənˈsɪdɚ'),
 'reconstruct': ('construct', 'reconnect', 'reconstruir', 'To build something again.', 'ˌɹikənˈstɹʌkt'),
 'reinvent': ('invent', 'reappear', 'reinventar', 'To make something in a brand new way.', 'ˌɹiɪnˈvɛnt'),
 'reappear': ('disappear', 'reinvent', 'reaparecer', 'To come into sight again.', 'ˌɹiəˈpɪɹ'),
 'restore': ('store', 'restart', 'restaurar', 'To bring back to how it was before.', 'ɹɪˈstɔɹ'),
 'preset': ('reset', 'prepaid', 'programar de antemano', 'To set something up before it is needed.', 'ˌpɹiˈsɛt'),
 'prepaid': ('repaid', 'prepay', 'pagado por adelantado', 'Paid for before you use it.', 'ˌpɹiˈpeɪd'),
 'preteen': ('teen', 'predate', 'preadolescente', 'A child who is almost a teenager.', 'ˌpɹiˈtin'),
 'precook': ('cook', 'prepay', 'cocinar de antemano', 'To cook food ahead of time.', 'ˌpɹiˈkʊk'),
 'predate': ('date', 'preteen', 'ser anterior a', 'To be older than something else.', 'ˌpɹiˈdeɪt'),
 'prepay': ('repay', 'prepaid', 'pagar por adelantado', 'To pay before you get something.', 'ˌpɹiˈpeɪ'),
 'predawn': ('dawn', 'predate', 'antes del amanecer', 'Just before the sun comes up.', 'ˌpɹiˈdɔn'),
 'presale': ('sale', 'preset', 'preventa', 'A time to buy before everyone else can.', 'ˈpɹiseɪl'),
 'prewar': ('war', 'precook', 'de antes de la guerra', 'From the time before a war.', 'ˌpɹiˈwɔɹ'),
 'preseason': ('season', 'prehistoric', 'pretemporada', 'The time before a sport season starts.', 'ˌpɹiˈsizən'),
 'prefix': ('fix', 'prevent', 'prefijo', 'A word part added to the front of a word.', 'ˈpɹifɪks'),
 'prevent': ('invent', 'prepare', 'prevenir', 'To stop something before it happens.', 'pɹɪˈvɛnt'),
 'prepare': ('repair', 'prevent', 'preparar', 'To get ready.', 'pɹɪˈpɛɹ'),
 'prejudge': ('misjudge', 'precook', 'juzgar de antemano', 'To judge before you know the facts.', 'ˌpɹiˈdʒʌdʒ'),
 'prehistoric': ('historic', 'preseason', 'prehistórico', 'From the time before people wrote things down.', 'ˌpɹihɪˈstɔɹɪk'),
 'prepayment': ('payment', 'prepaid', 'pago por adelantado', 'Money paid ahead of time.', 'ˌpɹiˈpeɪmənt'),
 'dislike': ('unlike', 'distrust', 'no gustar', 'To not like something.', 'dɪˈslaɪk'),
 'disagree': ('agree', 'disappear', 'no estar de acuerdo', 'To think something different from someone else.', 'ˌdɪsəˈɡɹi'),
 'distrust': ('mistrust', 'dislike', 'desconfiar', 'To not trust someone.', 'dɪsˈtɹʌst'),
 'disarm': ('arm', 'disorder', 'desarmar', 'To take away the power to hurt.', 'dɪˈsɑɹm'),
 'disorder': ('order', 'disarm', 'desorden', 'A mess; things out of place.', 'dɪˈsɔɹdɚ'),
 'disconnect': ('reconnect', 'disrespect', 'desconectar', 'To pull apart things that were joined.', 'ˌdɪskəˈnɛkt'),
 'disappear': ('reappear', 'disagree', 'desaparecer', 'To go out of sight.', 'ˌdɪsəˈpɪɹ'),
 'disrespect': ('respect', 'disconnect', 'falta de respeto', 'Acting as if someone does not matter.', 'ˌdɪsɹɪˈspɛkt'),
 'mistake': ('retake', 'misplace', 'error', 'Something done wrong.', 'mɪˈsteɪk'),
 'misplace': ('replace', 'mistake', 'extraviar', 'To put something down and not know where.', 'ˌmɪsˈpleɪs'),
 'misspell': ('spell', 'mislead', 'escribir mal', 'To spell a word wrong.', 'ˌmɪsˈspɛl'),
 'mislead': ('lead', 'mistreat', 'engañar', 'To make someone believe what is not true.', 'ˌmɪsˈlid'),
 'misjudge': ('prejudge', 'misspell', 'juzgar mal', 'To be wrong about someone or something.', 'ˌmɪsˈdʒʌdʒ'),
 'mistreat': ('treat', 'mislead', 'maltratar', 'To be cruel to a person or an animal.', 'ˌmɪsˈtɹit'),
 'misinform': ('inform', 'misunderstand', 'dar información falsa', 'To tell someone facts that are wrong.', 'ˌmɪsɪnˈfɔɹm'),
 'misunderstand': ('understand', 'misinform', 'entender mal', 'To get the wrong idea about what was meant.', 'ˌmɪsʌndɚˈstænd'),
}
COGNATE = {'unstable', 'reconsider', 'reconstruct', 'reinvent', 'reappear', 'restore', 'prefix', 'prevent', 'prepare', 'prehistoric',
           'disarm', 'disorder', 'disconnect', 'disappear'}

# made-up word: (near, far, IPA)
RUNES = {
 'unzump': ('rezump', 'unshog', 'ʌnˈzʌmp'), 'unshog': ('reshog', 'unblap', 'ʌnˈʃɑɡ'), 'unblap': ('preblap', 'unzump', 'ʌnˈblæp'),
 'reflimp': ('unflimp', 'rezock', 'ɹiˈflɪmp'), 'rezock': ('prezock', 'rechib', 'ɹiˈzɑk'), 'rechib': ('unchib', 'reflimp', 'ɹiˈtʃɪb'),
 'prevump': ('disvump', 'precraim', 'pɹiˈvʌmp'), 'precraim': ('recraim', 'preploon', 'pɹiˈkɹeɪm'),
 'preploon': ('unploon', 'prevump', 'pɹiˈplun'), 'disclug': ('misclug', 'disflotch', 'dɪsˈklʌɡ'),
 'misplish': ('displish', 'misclug', 'mɪsˈplɪʃ'), 'disflotch': ('misflotch', 'disclug', 'dɪsˈflɑtʃ'),
}
RUNE_NEAR = {'rezump': 'ɹiˈzʌmp', 'reshog': 'ɹiˈʃɑɡ', 'preblap': 'pɹiˈblæp', 'unflimp': 'ʌnˈflɪmp', 'prezock': 'pɹiˈzɑk',
             'unchib': 'ʌnˈtʃɪb', 'disvump': 'dɪsˈvʌmp', 'recraim': 'ɹiˈkɹeɪm', 'unploon': 'ʌnˈplun', 'misclug': 'mɪsˈklʌɡ',
             'displish': 'dɪsˈplɪʃ', 'misflotch': 'mɪsˈflɑtʃ'}
SAY_PRE = {'un': 'un', 're': 'ree', 'pre': 'pree', 'dis': 'diss', 'mis': 'miss'}
RHYME = {'zump': 'jump', 'shog': 'dog', 'blap': 'clap', 'flimp': 'limp', 'zock': 'rock', 'chib': 'rib', 'vump': 'jump',
         'craim': 'claim', 'ploon': 'moon', 'clug': 'bug', 'plish': 'wish', 'flotch': 'watch'}

# Beats that do not play syl:<their spelling>: the soft a, an -ed that says id or t, and beats that are words with a clip.
PARTS = {
 'unexpected': {3: 'syl:id'}, 'unprotected': {3: 'syl:id'}, 'unlimited': {3: 'syl:id'}, 'unfinished': {3: 't'},
 'disagree': {1: 'syl:a_soft'}, 'disorder': {1: 'base:or'}, 'misinform': {2: 'base:form'}, 'preseason': {1: 'base:sea'},
 'reinvent': {2: 'base:vent'}, 'prepayment': {1: 'base:pay'},
}
SYL_NEW = {'syl:pre': 'pɹi', 'syl:mis': 'mɪs', 'syl:ap': 'æp', 'syl:gree': 'ɡɹi', 'syl:his': 'hɪs', 'syl:pear': 'pɪɹ',
           'syl:pect': 'pɛkt', 'syl:sid': 'sɪd', 'syl:ven': 'vən'}
SYL_SAY = {'syl:pre': 'pree, as at the start of preset', 'syl:mis': 'miss, as at the start of mistake',
           'syl:ap': 'app, as in the middle of disappear', 'syl:gree': 'gree, as at the end of agree',
           'syl:his': 'hiss, as in the middle of prehistoric', 'syl:pear': 'peer, as at the end of appear',
           'syl:pect': 'pect, as in the middle of expected', 'syl:sid': 'sid, as in the middle of consider',
           'syl:ven': 'vin, as at the end of even'}
# Bases and choices with no clip in the Studio yet (all real words).
NEW_IPA = {
 'expected': 'ɪkˈspɛktɪd', 'even': 'ˈivən', 'fold': 'foʊld', 'historic': 'hɪˈstɔɹɪk', 'inform': 'ɪnˈfɔɹm', 'order': 'ˈɔɹdɚ',
 'season': 'ˈsizən', 'consider': 'kənˈsɪdɚ', 'appear': 'əˈpɪɹ', 'pare': 'pɛɹ', 'vent': 'vɛnt', 'sale': 'seɪl',
 'repack': 'ɹiˈpæk', 'misuse': 'ˌmɪsˈjuz', 'reset': 'ˌɹiˈsɛt', 'repaid': 'ɹiˈpeɪd', 'repair': 'ɹɪˈpɛɹ', 'unlike': 'ʌnˈlaɪk',
 'mistrust': 'ˌmɪsˈtɹʌst', 'retake': 'ˌɹiˈteɪk',
}
BASES = {'expected', 'even', 'fold', 'historic', 'inform', 'order', 'season', 'consider', 'appear', 'pare', 'vent', 'sale'}
# The base word's own reading pattern (and vowelSound), as its row in an earlier level has it; S-404 checks the base by it.
BASE_RULE = {
 'lock': ('ck', None), 'fair': ('air', 'air'), 'safe': ('a_e', None), 'clear': ('ear', 'ear'), 'seen': ('ee', 'e_e'), 'pack': ('ck', None),
 'fold': ('long_closed', 'o_e'), 'happy': ('y_e', None), 'common': ('vccv', None), 'expected': ('multi3', None),
 'finished': ('ed', None), 'protected': ('ed', None), 'limited': ('multi3', None), 'stable': ('cle', None), 'broken': ('open', None),
 'even': ('open', None), 'start': ('ar', 'ar'), 'fill': ('floss', 'll'), 'write': ('kn_wr', 'i_e'), 'play': ('ay', 'a_e'), 'use': ('u_e', None),
 'pay': ('ay', 'a_e'), 'turn': ('ur', 'er'), 'join': ('oi', 'oi'), 'place': ('soft_c', 's'), 'charge': ('ar', 'ar'), 'connect': ('vccv', None),
 'consider': ('multi3', None), 'construct': ('vcccv', None), 'invent': ('vccv', None), 'appear': ('open', None), 'store': ('ore', 'or'),
 'set': ('e', None), 'paid': ('ai', 'a_e'), 'teen': ('ee', 'e_e'), 'cook': ('oo', 'oo_book'), 'date': ('a_e', None), 'dawn': ('aw', 'aw'),
 'sale': ('a_e', None), 'war': ('w_rule', 'or'), 'season': ('open', None), 'fix': ('i', None), 'vent': ('nt', None), 'pare': ('are', 'air'),
 'judge': ('soft_g', 'j'), 'historic': ('multi3', None), 'payment': ('ness_ment', None), 'like': ('i_e', None), 'agree': ('open', None),
 'trust': ('st', None), 'arm': ('ar', 'ar'), 'order': ('vccv', None), 'respect': ('open', None), 'take': ('a_e', None), 'spell': ('floss', 'll'),
 'lead': ('ea', 'e_e'), 'treat': ('ea', 'e_e'), 'inform': ('vccv', None), 'understand': ('multi3', None), 'appear': ('open', None),
}


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w7-l3'][0]
    real, runes = [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'; src = RUNES[w] if rune else WORDS[w]
        t = pe['tiles']; pre = t[0]; base = w[len(pre):]
        assert ''.join(t) == w and pre in SAY_PRE and pe['pattern'] == ('dis_mis' if pre in ('dis', 'mis') else pre), w
        near, far = src[:2]
        assert (near == base or (near.endswith(base) and near[:-len(base)] in SAY_PRE) or near in ('invent', 'repair')), (w, near)
        assert far.startswith(pre), (w, far)
        e = dict(w=w, kind=pe['kind'], pattern=pe['pattern'], tiles=t, targetTileIdx=1, options=[near, far], base=base, prefix=pre)
        if rune:
            assert pe.get('noSpeak') and len(t) == 2, w
            e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            assert base in BASE_RULE, base
            e['es'] = src[2]
            if w in COGNATE: e['cognate'] = True
            real.append(e)
        assert len({w, near, far}) == 3, w
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    allw = {e['w'] for e in real + runes}
    for e in real + runes: assert e['options'][1] in allw or e['options'][1] == 'misclug', e['w']
    from check_decodable import blocked, sounds_blocked
    for w in {o for e in real + runes for o in [e['w'], e['base'], *e['tiles'], *e['options']]}:
        assert not blocked(w) and not sounds_blocked(w), ('blocked or sounds blocked', w)
    return real, runes


def part_keys(e):
    """The sound key of every tile."""
    t = e['tiles']
    if len(t) == 2: return ['syl:' + t[0], 'base:' + t[1]]
    return ['syl:' + t[0]] + [PARTS.get(e['w'], {}).get(i, 'syl:' + t[i]) for i in range(1, len(t))]


def ts(real, runes):
    return '\n'.join(['export const W7_L3_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W7_L3_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


def table(real, runes):
    out = []
    for e in real + runes:
        p = ["prefix: '%s'" % e['prefix'], 'base: %s' % q(e['base'])]
        if len(e['tiles']) > 2: p.append('parts: [%s]' % ', '.join(q(k) for k in part_keys(e)))
        out.append('  %s: { %s },' % (e['w'], ', '.join(p)))
    return '\n'.join(out) + '\n'


def base_rules(real):
    """S-404: base -> its own pattern and vowelSound."""
    seen = []
    for e in real:
        if e['base'] not in seen: seen.append(e['base'])
    return '\n'.join('  %s: { pattern: %s%s },' % (b, q(BASE_RULE[b][0]), ', vowelSound: %s' % q(BASE_RULE[b][1]) if BASE_RULE[b][1] else '') for b in seen) + '\n'


def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[2]), q(v[3])) for w, v in WORDS.items())


def rune_say(w):
    for p in ('pre', 'dis', 'mis', 'un', 're'):
        if w.startswith(p) and w[len(p):] in RHYME: return p, w[len(p):]
    raise KeyError(w)


def clips(real, runes, have):
    """Clips the words need and the game (have) lacks: key -> (group, say or None, IPA)."""
    out = {}
    for w, v in WORDS.items(): out[w] = ('real word', None, v[4])
    for w, v in RUNES.items(): out[w] = ('made up', '%s-%s' % (SAY_PRE[rune_say(w)[0]], rune_say(w)[1].upper()), v[2])
    for k, ipa in SYL_NEW.items(): out[k] = ('word part', SYL_SAY[k], ipa)
    for w, ipa in NEW_IPA.items(): out[w] = ('base word' if w in BASES else 'tap choice', None, ipa)
    for w, ipa in RUNE_NEAR.items(): out[w] = ('made-up tap choice', '%s-%s' % (SAY_PRE[rune_say(w)[0]], rune_say(w)[1].upper()), ipa)
    need = {o for e in real + runes for o in [e['w'], e['base'], *e['options']]} | \
           {k[5:] if k.startswith('base:') else k if ':' in k else 'snd:' + k for e in real + runes for k in part_keys(e)}
    miss = need - set(out) - set(have); assert not miss, ('no clip and no sound', miss)
    extra = set(out) - need; assert not extra, ('not used', extra)
    return {k: v for k, v in out.items() if k not in have}


if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    out('--ts', ts(real, runes)); out('--table', table(real, runes)); out('--gloss', gloss() + '\n')
    out('--mic', json.dumps({w: sounds(v[4]) for w, v in WORDS.items()}, ensure_ascii=False))
    print(len(real), 'words,', len(runes), 'runes;', sum(len(e['tiles']) > 2 for e in real), 'words with a base of two or more beats')
