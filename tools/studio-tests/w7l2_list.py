"""W7-L2 Rune Hall word list (Claude, Dec 23, stage 2, prompts S-381 and S-382). Locks er_est, ly, ful_less, ness_ment. Pool
from docs/word-plan.json (level w7-l2, written by tools/power-plan/step9w7l2/mkpool.py): 64 real words, 12 made-up words
(tap only). docs/DESIGN.md section 34; brief docs/BRIEF-W7-L2.md section 10.
Tiles are word parts: the base, then the ending (dark | ness). A doubled letter sits with the base (bigg | er), a dropped e is
gone (saf | er), and the i that was a y sits with the base (happi | ness). The base tile plays the base word; the ending tile
plays the ending.
Tap choices are sound buttons: near = the same base with another ending, far = the base alone (for made-up words: near = the
base's vowel changed). Every choice for a real word is a real word: on Vault Gate the voice could not say invented ones like
stoped (S-377, S-378), so "saffer" and "quick-lie" from the brief are out.
Run: python3 -I tools/studio-tests/w7l2_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))

# word: (base, ending, near, Spanish, English meaning, IPA)
WORDS = {
 'faster': ('fast', 'er', 'fastest', 'más rápido', 'With more speed.', 'ˈfæstɚ'),
 'strongest': ('strong', 'est', 'stronger', 'el más fuerte', 'With the most power.', 'ˈstɹɔŋɡəst'),
 'harder': ('hard', 'er', 'hardest', 'más duro o más difícil', 'More solid; or not as easy.', 'ˈhɑɹdɚ'),
 'bigger': ('big', 'er', 'biggest', 'más grande', 'Larger in size.', 'ˈbɪɡɚ'),
 'biggest': ('big', 'est', 'bigger', 'el más grande', 'Largest of all.', 'ˈbɪɡəst'),
 'deeper': ('deep', 'er', 'deepest', 'más profundo', 'Going farther down.', 'ˈdipɚ'),
 'longest': ('long', 'est', 'longer', 'el más largo', 'Taking the most time or space.', 'ˈlɔŋɡəst'),
 'safer': ('safe', 'er', 'safest', 'más seguro', 'With less danger.', 'ˈseɪfɚ'),
 'darker': ('dark', 'er', 'darkest', 'más oscuro', 'With less light.', 'ˈdɑɹkɚ'),
 'happier': ('happy', 'er', 'happiest', 'más feliz', 'More glad.', 'ˈhæpiɚ'),
 'easiest': ('easy', 'est', 'easier', 'el más fácil', 'Needing the least work.', 'ˈiziəst'),
 'teacher': ('teach', 'er', 'teaching', 'maestro o maestra', 'A person who helps others learn.', 'ˈtitʃɚ'),
 'leader': ('lead', 'er', 'leading', 'líder', 'A person others follow.', 'ˈlidɚ'),
 'defender': ('defend', 'er', 'defended', 'defensor', 'One who keeps others safe from attack.', 'dɪˈfɛndɚ'),
 'explorer': ('explore', 'er', 'exploring', 'explorador', 'One who travels to find new places.', 'ɪkˈsplɔɹɚ'),
 'invader': ('invade', 'er', 'invaded', 'invasor', 'One who enters a place by force.', 'ɪnˈveɪdɚ'),
 'quickly': ('quick', 'ly', 'quicker', 'rápidamente', 'With speed.', 'ˈkwɪkli'),
 'clearly': ('clear', 'ly', 'clearest', 'claramente', 'In a way that is easy to see or hear.', 'ˈklɪɹli'),
 'nearly': ('near', 'ly', 'nearest', 'casi', 'Almost.', 'ˈnɪɹli'),
 'sadly': ('sad', 'ly', 'sadder', 'tristemente', 'In a way that shows you are not happy.', 'ˈsædli'),
 'deeply': ('deep', 'ly', 'deepest', 'profundamente', 'Far down; or very much.', 'ˈdipli'),
 'safely': ('safe', 'ly', 'safest', 'de forma segura', 'Without getting hurt.', 'ˈseɪfli'),
 'happily': ('happy', 'ly', 'happiest', 'felizmente', 'In a glad way.', 'ˈhæpəli'),
 'easily': ('easy', 'ly', 'easier', 'fácilmente', 'With no trouble.', 'ˈizəli'),
 'slowly': ('slow', 'ly', 'slower', 'lentamente', 'At a low speed.', 'ˈsloʊli'),
 'lately': ('late', 'ly', 'later', 'últimamente', 'In the days just before now.', 'ˈleɪtli'),
 'suddenly': ('sudden', 'ly', 'suddenness', 'de repente', 'Quickly, when no one expects it.', 'ˈsʌdənli'),
 'completely': ('complete', 'ly', 'completed', 'completamente', 'In every way; all the way.', 'kəmˈplitli'),
 'exactly': ('exact', 'ly', 'exactness', 'exactamente', 'With no mistake; just right.', 'ɪɡˈzæktli'),
 'directly': ('direct', 'ly', 'directed', 'directamente', 'In a straight way, with no stops.', 'dəˈɹɛktli'),
 'instantly': ('instant', 'ly', 'instants', 'al instante', 'Right away.', 'ˈɪnstəntli'),
 'perfectly': ('perfect', 'ly', 'perfected', 'perfectamente', 'With no mistakes at all.', 'ˈpɝfɪktli'),
 'careful': ('care', 'ful', 'careless', 'cuidadoso', 'Trying not to make a mistake or get hurt.', 'ˈkɛɹfəl'),
 'helpful': ('help', 'ful', 'helpless', 'servicial o útil', 'Making things easier for someone.', 'ˈhɛlpfəl'),
 'hopeful': ('hope', 'ful', 'hopeless', 'esperanzado', 'Thinking something good will happen.', 'ˈhoʊpfəl'),
 'useful': ('use', 'ful', 'useless', 'útil', 'Good for getting a job done.', 'ˈjusfəl'),
 'thankful': ('thank', 'ful', 'thankless', 'agradecido', 'Glad about what someone did for you.', 'ˈθæŋkfəl'),
 'painful': ('pain', 'ful', 'painless', 'doloroso', 'Hurting a lot.', 'ˈpeɪnfəl'),
 'endless': ('end', 'less', 'ending', 'sin fin', 'Going on and on.', 'ˈɛndləs'),
 'helpless': ('help', 'less', 'helpful', 'indefenso', 'Not able to take care of yourself.', 'ˈhɛlpləs'),
 'careless': ('care', 'less', 'careful', 'descuidado', 'Not thinking about what you do.', 'ˈkɛɹləs'),
 'fearless': ('fear', 'less', 'fearful', 'sin miedo', 'Not afraid of anything.', 'ˈfɪɹləs'),
 'harmless': ('harm', 'less', 'harmful', 'inofensivo', 'Not able to hurt anyone.', 'ˈhɑɹmləs'),
 'powerful': ('power', 'ful', 'powerless', 'poderoso', 'Very strong.', 'ˈpaʊɚfəl'),
 'respectful': ('respect', 'ful', 'respected', 'respetuoso', 'Polite; showing that others matter.', 'ɹɪˈspɛktfəl'),
 'successful': ('success', 'ful', 'successes', 'exitoso', 'Getting the result you wanted.', 'səkˈsɛsfəl'),
 'powerless': ('power', 'less', 'powerful', 'sin poder', 'Not able to do anything about it.', 'ˈpaʊɚləs'),
 'regardless': ('regard', 'less', 'regarded', 'a pesar de todo', 'No matter what.', 'ɹɪˈɡɑɹdləs'),
 'darkness': ('dark', 'ness', 'darkest', 'oscuridad', 'A time or place with no light.', 'ˈdɑɹknəs'),
 'kindness': ('kind', 'ness', 'kindest', 'amabilidad', 'Being good to others.', 'ˈkaɪndnəs'),
 'sickness': ('sick', 'ness', 'sicker', 'enfermedad', 'Being ill.', 'ˈsɪknəs'),
 'weakness': ('weak', 'ness', 'weaker', 'debilidad', 'A lack of strength; or a weak spot.', 'ˈwiknəs'),
 'sadness': ('sad', 'ness', 'sadly', 'tristeza', 'The feeling of not being happy.', 'ˈsædnəs'),
 'happiness': ('happy', 'ness', 'happily', 'felicidad', 'The feeling of being glad.', 'ˈhæpinəs'),
 'payment': ('pay', 'ment', 'paying', 'pago', 'Money given for something.', 'ˈpeɪmənt'),
 'shipment': ('ship', 'ment', 'shipping', 'envío', 'A load of goods sent somewhere.', 'ˈʃɪpmənt'),
 'statement': ('state', 'ment', 'stated', 'declaración', 'Something a person says or writes.', 'ˈsteɪtmənt'),
 'treatment': ('treat', 'ment', 'treated', 'tratamiento', 'Care that helps you get well.', 'ˈtɹitmənt'),
 'agreement': ('agree', 'ment', 'agreed', 'acuerdo', 'When people decide on the same thing.', 'əˈɡɹimənt'),
 'punishment': ('punish', 'ment', 'punished', 'castigo', 'What happens to you for breaking a rule.', 'ˈpʌnɪʃmənt'),
 'settlement': ('settle', 'ment', 'settled', 'asentamiento o acuerdo', 'A place where people come to live; or a deal.', 'ˈsɛtəlmənt'),
 'amendment': ('amend', 'ment', 'amended', 'enmienda', 'A change made to a law.', 'əˈmɛndmənt'),
 'development': ('develop', 'ment', 'developed', 'desarrollo', 'Growth or change over time.', 'dɪˈvɛləpmənt'),
 'emptiness': ('empty', 'ness', 'emptier', 'vacío', 'Having nothing inside.', 'ˈɛmptinəs'),
}
COGNATE = {'leader', 'defender', 'explorer', 'invader', 'clearly', 'completely', 'exactly', 'directly', 'instantly', 'perfectly',
           'useful', 'respectful', 'treatment'}

# made-up word: (base, ending, near, IPA)
RUNES = {
 'zumpest': ('zump', 'est', 'zampest', 'ˈzʌmpəst'), 'flimper': ('flimp', 'er', 'flumper', 'ˈflɪmpɚ'),
 'cluggest': ('clug', 'est', 'cloggest', 'ˈklʌɡəst'), 'shogly': ('shog', 'ly', 'shugly', 'ˈʃɑɡli'),
 'zockly': ('zock', 'ly', 'zocking', 'ˈzɑkli'), 'craimly': ('craim', 'ly', 'croamly', 'ˈkɹeɪmli'),
 'vumpful': ('vump', 'ful', 'vempful', 'ˈvʌmpfəl'), 'snoadless': ('snoad', 'less', 'snaidless', 'ˈsnoʊdləs'),
 'blapful': ('blap', 'ful', 'blopful', 'ˈblæpfəl'), 'chibness': ('chib', 'ness', 'chabness', 'ˈtʃɪbnəs'),
 'ploonment': ('ploon', 'ment', 'plainment', 'ˈplunmənt'), 'spoitment': ('spoit', 'ment', 'spoutment', 'ˈspɔɪtmənt'),
}
RUNE_NEAR = {  # key: (say this, IPA, must sound like, must not sound like)
 'zampest': ('ZAMP-est', 'ˈzæmpəst'), 'flumper': ('FLUMP-er', 'ˈflʌmpɚ'), 'cloggest': ('CLOG-est', 'ˈklɑɡəst'),
 'shugly': ('SHUG-lee', 'ˈʃʌɡli'), 'zocking': ('ZOCK-ing', 'ˈzɑkɪŋ'), 'croamly': ('CROAM-lee', 'ˈkɹoʊmli'),
 'vempful': ('VEMP-ful', 'ˈvɛmpfəl'), 'snaidless': ('SNAYD-less', 'ˈsneɪdləs'), 'blopful': ('BLOP-ful', 'ˈblɑpfəl'),
 'chabness': ('CHAB-ness', 'ˈtʃæbnəs'), 'plainment': ('PLAYN-ment', 'ˈpleɪnmənt'), 'spoutment': ('SPOUT-ment', 'ˈspaʊtmənt'),
}
RUNE_SAY = {'zumpest': 'ZUMP-est', 'flimper': 'FLIMP-er', 'cluggest': 'CLUG-est', 'shogly': 'SHOG-lee', 'zockly': 'ZOCK-lee',
            'craimly': 'CRAYM-lee', 'vumpful': 'VUMP-ful', 'snoadless': 'SNOHD-less', 'blapful': 'BLAP-ful', 'chibness': 'CHIB-ness',
            'ploonment': 'PLOON-ment', 'spoitment': 'SPOYT-ment'}

# The base word's own pattern (and vowelSound), as its row in an earlier level has it, so the mic checks the base with that
# level's rule. The base words of World 7 that never had a row get the rule their parts follow.
BASE_RULE = {
 'fast': ('st', None), 'strong': ('blend3', None), 'hard': ('ar', 'ar'), 'big': ('i', None), 'deep': ('ee', 'e_e'),
 'long': ('ng', None), 'safe': ('a_e', None), 'dark': ('ar', 'ar'), 'happy': ('y_e', None), 'easy': ('y_e', None),
 'teach': ('ea', 'e_e'), 'lead': ('ea', 'e_e'), 'defend': ('open', None), 'explore': ('vcccv', None), 'invade': ('vccv', None),
 'quick': ('ck', None), 'clear': ('ear', 'ear'), 'near': ('ear', 'ear'), 'sad': ('a', None), 'slow': ('ow', 'o_e'),
 'late': ('a_e', None), 'sudden': ('vccv', None), 'complete': ('vcccv', None), 'exact': ('flex', None), 'direct': ('open', None),
 'instant': ('vcccv', None), 'perfect': ('vccv', None), 'care': ('are', 'air'), 'help': ('lp', None), 'hope': ('o_e', None),
 'use': ('u_e', None), 'thank': ('nk', None), 'pain': ('ai', 'a_e'), 'end': ('nd', None), 'fear': ('ear', 'ear'),
 'harm': ('ar', 'ar'), 'power': ('multi3', None), 'respect': ('open', None), 'success': ('vccv', None), 'regard': ('open', None),
 'kind': ('long_closed', 'i_e'), 'sick': ('ck', None), 'weak': ('ea', 'e_e'), 'pay': ('ay', 'a_e'), 'ship': ('sh', None),
 'state': ('a_e', None), 'treat': ('ea', 'e_e'), 'agree': ('open', None), 'punish': ('flex', None), 'settle': ('cle', None),
 'amend': ('open', None), 'develop': ('multi3', None), 'empty': ('vcccv', None),
}

# Bases and choices with no clip yet: IPA (all real words).
NEW_IPA = {
 'easy': 'ˈizi', 'invade': 'ɪnˈveɪd', 'sudden': 'ˈsʌdən', 'exact': 'ɪɡˈzækt', 'direct': 'dəˈɹɛkt', 'power': 'ˈpaʊɚ',
 'respect': 'ɹɪˈspɛkt', 'success': 'səkˈsɛs', 'regard': 'ɹɪˈɡɑɹd', 'agree': 'əˈɡɹi', 'punish': 'ˈpʌnɪʃ', 'amend': 'əˈmɛnd',
 'develop': 'dɪˈvɛləp',
 'fastest': 'ˈfæstəst', 'stronger': 'ˈstɹɔŋɡɚ', 'hardest': 'ˈhɑɹdəst', 'deepest': 'ˈdipəst', 'longer': 'ˈlɔŋɡɚ',
 'safest': 'ˈseɪfəst', 'darkest': 'ˈdɑɹkəst', 'happiest': 'ˈhæpiəst', 'easier': 'ˈiziɚ', 'teaching': 'ˈtitʃɪŋ', 'leading': 'ˈlidɪŋ',
 'defended': 'dɪˈfɛndɪd', 'exploring': 'ɪkˈsplɔɹɪŋ', 'invaded': 'ɪnˈveɪdɪd', 'quicker': 'ˈkwɪkɚ', 'clearest': 'ˈklɪɹəst',
 'nearest': 'ˈnɪɹəst', 'sadder': 'ˈsædɚ', 'slower': 'ˈsloʊɚ', 'later': 'ˈleɪtɚ', 'suddenness': 'ˈsʌdənnəs',
 'completed': 'kəmˈplitɪd', 'exactness': 'ɪɡˈzæktnəs', 'directed': 'dəˈɹɛktɪd', 'instants': 'ˈɪnstənts', 'perfected': 'pɚˈfɛktɪd',
 'hopeless': 'ˈhoʊpləs', 'useless': 'ˈjusləs', 'thankless': 'ˈθæŋkləs', 'painless': 'ˈpeɪnləs', 'ending': 'ˈɛndɪŋ',
 'fearful': 'ˈfɪɹfəl', 'harmful': 'ˈhɑɹmfəl', 'respected': 'ɹɪˈspɛktɪd', 'successes': 'səkˈsɛsɪz', 'regarded': 'ɹɪˈɡɑɹdɪd',
 'kindest': 'ˈkaɪndəst', 'sicker': 'ˈsɪkɚ', 'weaker': 'ˈwikɚ', 'paying': 'ˈpeɪɪŋ', 'shipping': 'ˈʃɪpɪŋ', 'stated': 'ˈsteɪtɪd',
 'treated': 'ˈtɹitɪd', 'agreed': 'əˈɡɹid', 'punished': 'ˈpʌnɪʃt', 'settled': 'ˈsɛtəld', 'amended': 'əˈmɛndɪd',
 'developed': 'dɪˈvɛləpt', 'emptier': 'ˈɛmptiɚ',
}
SYL = {'er': 'ɝ', 'est': 'əst', 'ly': 'li', 'ful': 'fəl', 'less': 'ləs', 'ness': 'nəs', 'ment': 'mənt'}
SYL_SAY = {'syl:est': 'est, as at the end of fastest', 'syl:ful': 'full, as at the end of careful',
           'syl:less': 'less, as at the end of endless', 'syl:ness': 'ness, as at the end of darkness'}
LOCK = {'er': 'er_est', 'est': 'er_est', 'ly': 'ly', 'ful': 'ful_less', 'less': 'ful_less', 'ness': 'ness_ment', 'ment': 'ness_ment'}


def tiles(w, base, end):
    assert w.endswith(end), w
    stem = w[:-len(end)]
    if stem == base: return [stem, end], None
    if stem == base[:-1] and base.endswith('e') and end in ('er', 'est'): return [stem, end], 'drop_e_er'
    if base.endswith('y') and stem == base[:-1] + 'i': return [stem, end], 'y_to_i'
    assert stem == base + base[-1] and end in ('er', 'est'), (w, base)
    return [stem, end], 'dbl_er'


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w7-l2'][0]
    real, runes = [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'
        src = RUNES[w] if rune else WORDS[w]
        base, end, near = src[:3]
        assert pe['morph'] == f'{base}+{end}' and pe['pattern'] == LOCK[end], (w, pe)
        t, rule = tiles(w, base, end)
        e = dict(w=w, kind=pe['kind'], pattern=pe['pattern'], tiles=t, targetTileIdx=1, options=[near, base], base=base, end=end, rule=rule)
        if rune:
            assert pe.get('noSpeak'), w
            e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            assert base in BASE_RULE, base
            e['es'] = src[3]
            if w in COGNATE: e['cognate'] = True
            real.append(e)
    for e in real + runes: assert len({e['w'], *e['options']}) == 3, e['w']
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    cnt = {}
    for e in real: cnt[e['pattern']] = cnt.get(e['pattern'], 0) + 1
    assert cnt == {'er_est': 16, 'ly': 16, 'ful_less': 16, 'ness_ment': 16}, cnt
    from check_decodable import blocked, sounds_blocked
    for w in {o for e in real + runes for o in [e['w'], e['base'], *e['options']]}:
        assert not blocked(w) and not sounds_blocked(w), ('blocked or sounds blocked', w)
    return real, runes


from w7l1_list import q, row  # the same row format


def ts(real, runes):
    return '\n'.join(['export const W7_L2_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W7_L2_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])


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


def clips(real, runes, have):
    """Clips the words need and the game (have) lacks: key -> (group, say or None, IPA)."""
    out = {}
    for w, v in WORDS.items(): out[w] = ('real word', None, v[5])
    for w, v in RUNES.items(): out[w] = ('made up', RUNE_SAY[w], v[3])
    for k, s in SYL_SAY.items(): out[k] = ('ending', s, SYL[k[4:]])
    for e in real + runes:
        for g, o in (('base word', e['base']), ('tap choice', e['options'][0])):
            if o in out: continue
            if o in RUNE_NEAR: out[o] = ('made-up tap choice', *RUNE_NEAR[o])
            elif o in NEW_IPA: out[o] = (g, None, NEW_IPA[o])
            else: assert o in have, ('no clip and no sound', o)
    return {k: v for k, v in out.items() if k not in have}


def sounds(ipa):
    """An IPA word as the list of sounds the speech checker sends."""
    s = ipa.replace('ˈ', '').replace('ˌ', '').replace('ɡ', 'g'); out = []
    two = ('aʊ', 'eɪ', 'aɪ', 'oʊ', 'ɔɪ', 'tʃ', 'dʒ', 'ɑɹ', 'ɔɹ', 'ɛɹ', 'ɪɹ')
    while s:
        n = 2 if s[:2] in two else 1; out.append(s[:n]); s = s[n:]
    return out


if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w', encoding='utf-8').write(text)
    out('--ts', ts(real, runes)); out('--table', table(real, runes)); out('--gloss', gloss() + '\n')
    out('--mic', json.dumps({w: sounds(v[5]) for w, v in WORDS.items()}, ensure_ascii=False))
    print(len(real), 'words,', len(runes), 'runes; rules', {r: [e['w'] for e in real + runes if e['rule'] == r] for r in ('dbl_er', 'drop_e_er', 'y_to_i')})
