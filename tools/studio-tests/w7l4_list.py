"""W7-L4 Shifting Sands word list (Claude, Dec 24, stage 2, prompts S-415 and S-416). Locks tion_sion, ture, able, roots. Pool
from docs/word-plan.json (level w7-l4, written by tools/power-plan/step9w7l4/mkpool.py): 64 real words, 12 made-up words (tap
only). docs/DESIGN.md section 36; brief docs/BRIEF-W7-L4.md section 10.
Tiles are word parts: the beats of the first part, then the ending or the root in one tile (in | spec | tion, re | port). The
target tile is the last one. PARTS lists only the beats that do not play syl:<spelling>.
Tap choices are sound buttons: near = the same base with another ending or none (for a root word: the same prefix on another
root), far = the same ending on another base (the same root with another prefix). Every choice for a real word is a real word.
Run: python3 -I tools/studio-tests/w7l4_list.py [--ts OUT] [--table OUT] [--gloss OUT] [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l1_list import q, row
from w7l2_list import sounds

# word: (near, far, Spanish, English meaning, IPA)
WORDS = {
 'action': ('act', 'station', 'acción', 'Something that is done.', 'ˈækʃən'),
 'station': ('state', 'action', 'estación', 'A place built for one job, like a train stop.', 'ˈsteɪʃən'),
 'motion': ('motor', 'station', 'movimiento', 'The act of moving.', 'ˈmoʊʃən'),
 'direction': ('direct', 'protection', 'dirección', 'The way something points or goes.', 'dɪˈɹɛkʃən'),
 'protection': ('protect', 'prediction', 'protección', 'Something that keeps you safe.', 'pɹəˈtɛkʃən'),
 'inspection': ('inspect', 'construction', 'inspección', 'A close look to check something.', 'ɪnˈspɛkʃən'),
 'construction': ('construct', 'inspection', 'construcción', 'The work of building something.', 'kənˈstɹʌkʃən'),
 'prediction': ('predict', 'direction', 'predicción', 'What you say will happen next.', 'pɹɪˈdɪkʃən'),
 'eruption': ('erupt', 'construction', 'erupción', 'When something bursts out, like a volcano.', 'ɪˈɹʌpʃən'),
 'information': ('inform', 'prediction', 'información', 'Facts about something.', 'ˌɪnfɚˈmeɪʃən'),
 'tension': ('tense', 'extension', 'tensión', 'A tight pull; or a nervous feeling.', 'ˈtɛnʃən'),
 'expansion': ('expand', 'extension', 'expansión', 'When something grows bigger.', 'ɪkˈspænʃən'),
 'extension': ('extend', 'expansion', 'extensión', 'An added part; or more time.', 'ɪkˈstɛnʃən'),
 'invasion': ('invade', 'explosion', 'invasión', 'When an army enters a place by force.', 'ɪnˈveɪʒən'),
 'explosion': ('explode', 'invasion', 'explosión', 'When something blows up.', 'ɪkˈsploʊʒən'),
 'version': ('verse', 'tension', 'versión', 'One form of something that has other forms.', 'ˈvɝʒən'),
 'picture': ('picnic', 'mixture', 'imagen o foto', 'A drawing or a photo.', 'ˈpɪktʃɚ'),
 'future': ('fusion', 'feature', 'futuro', 'The time that is still to come.', 'ˈfjutʃɚ'),
 'nature': ('nation', 'creature', 'naturaleza', 'Plants, animals and land, not made by people.', 'ˈneɪtʃɚ'),
 'capture': ('caption', 'picture', 'capturar', 'To catch and hold.', 'ˈkæptʃɚ'),
 'mixture': ('mixing', 'texture', 'mezcla', 'Two or more things put together.', 'ˈmɪkstʃɚ'),
 'creature': ('create', 'feature', 'criatura', 'A living thing, real or made up.', 'ˈkɹitʃɚ'),
 'adventure': ('venture', 'departure', 'aventura', 'An exciting trip or event.', 'ədˈvɛntʃɚ'),
 'structure': ('instruct', 'fracture', 'estructura', 'Something built from parts.', 'ˈstɹʌktʃɚ'),
 'texture': ('text', 'mixture', 'textura', 'How something feels when you touch it.', 'ˈtɛkstʃɚ'),
 'fracture': ('fraction', 'structure', 'fractura', 'A crack or a break.', 'ˈfɹæktʃɚ'),
 'culture': ('cultivate', 'capture', 'cultura', 'The way a group of people lives.', 'ˈkʌltʃɚ'),
 'feature': ('feat', 'future', 'característica', 'A part that stands out.', 'ˈfitʃɚ'),
 'lecture': ('collect', 'texture', 'conferencia', 'A long talk that teaches.', 'ˈlɛktʃɚ'),
 'moisture': ('moist', 'culture', 'humedad', 'A little bit of water in or on something.', 'ˈmɔɪstʃɚ'),
 'departure': ('depart', 'adventure', 'salida o partida', 'The act of leaving.', 'dɪˈpɑɹtʃɚ'),
 'furniture': ('furnish', 'departure', 'muebles', 'Chairs, tables and beds.', 'ˈfɝnɪtʃɚ'),
 'readable': ('reader', 'washable', 'legible', 'Easy to read.', 'ˈɹidəbəl'),
 'washable': ('washing', 'fixable', 'lavable', 'Safe to wash.', 'ˈwɑʃəbəl'),
 'enjoyable': ('enjoy', 'affordable', 'agradable', 'Fun; giving joy.', 'ɪnˈdʒɔɪəbəl'),
 'fixable': ('fix', 'portable', 'que se puede arreglar', 'Able to be fixed.', 'ˈfɪksəbəl'),
 'portable': ('port', 'washable', 'portátil', 'Easy to carry.', 'ˈpɔɹtəbəl'),
 'predictable': ('predict', 'dependable', 'predecible', 'Easy to guess before it happens.', 'pɹɪˈdɪktəbəl'),
 'affordable': ('afford', 'enjoyable', 'económico', 'Not too high in price.', 'əˈfɔɹdəbəl'),
 'remarkable': ('remark', 'reasonable', 'extraordinario', 'So good or odd that people talk about it.', 'ɹɪˈmɑɹkəbəl'),
 'dependable': ('depend', 'predictable', 'confiable', 'Able to be trusted.', 'dɪˈpɛndəbəl'),
 'reasonable': ('reason', 'remarkable', 'razonable', 'Fair; making sense.', 'ˈɹizənəbəl'),
 'visible': ('visit', 'possible', 'visible', 'Able to be seen.', 'ˈvɪzəbəl'),
 'possible': ('impossible', 'visible', 'posible', 'Able to happen or be done.', 'ˈpɑsəbəl'),
 'invisible': ('visible', 'incredible', 'invisible', 'Not able to be seen.', 'ɪnˈvɪzəbəl'),
 'flexible': ('flex', 'sensible', 'flexible', 'Able to bend; or easy to change.', 'ˈflɛksəbəl'),
 'sensible': ('sense', 'flexible', 'sensato', 'Showing good judgment.', 'ˈsɛnsəbəl'),
 'incredible': ('credible', 'invisible', 'increíble', 'So amazing it is hard to believe.', 'ɪnˈkɹɛdəbəl'),
 'report': ('reject', 'export', 'informe o informar', 'To tell what happened.', 'ɹɪˈpɔɹt'),
 'export': ('extract', 'report', 'exportar', 'To send things out to sell in another country.', 'ˈɛkspɔɹt'),
 'construct': ('contract', 'instruct', 'construir', 'To build.', 'kənˈstɹʌkt'),
 'instruct': ('inspect', 'construct', 'instruir', 'To teach or tell how.', 'ɪnˈstɹʌkt'),
 'reject': ('respect', 'inject', 'rechazar', 'To say no to something; to throw it back.', 'ɹɪˈdʒɛkt'),
 'inject': ('inspect', 'reject', 'inyectar', 'To push something in.', 'ɪnˈdʒɛkt'),
 'erupt': ('eject', 'interrupt', 'hacer erupción', 'To burst out.', 'ɪˈɹʌpt'),
 'interrupt': ('interject', 'erupt', 'interrumpir', 'To break in while someone is talking.', 'ˌɪntɚˈɹʌpt'),
 'inspect': ('inject', 'respect', 'inspeccionar', 'To look at closely.', 'ɪnˈspɛkt'),
 'respect': ('report', 'inspect', 'respeto', 'To show that someone matters.', 'ɹɪˈspɛkt'),
 'predict': ('prevent', 'contradict', 'predecir', 'To say what will happen next.', 'pɹɪˈdɪkt'),
 'contradict': ('contrast', 'predict', 'contradecir', 'To say the opposite.', 'ˌkɑntɹəˈdɪkt'),
 'subtract': ('subject', 'distract', 'restar', 'To take away a number.', 'səbˈtɹækt'),
 'distract': ('disrupt', 'subtract', 'distraer', 'To pull your mind away from something.', 'dɪˈstɹækt'),
 'inform': ('inspect', 'perform', 'informar', 'To give someone facts.', 'ɪnˈfɔɹm'),
 'perform': ('permit', 'inform', 'actuar o realizar', 'To do something in front of people.', 'pɚˈfɔɹm'),
}
COGNATE = {'action', 'station', 'direction', 'protection', 'inspection', 'construction', 'prediction', 'eruption', 'information',
           'tension', 'expansion', 'extension', 'invasion', 'explosion', 'version', 'future', 'nature', 'capture', 'creature',
           'adventure', 'structure', 'texture', 'fracture', 'culture', 'reasonable', 'visible', 'possible', 'invisible', 'flexible',
           'incredible', 'export', 'construct', 'instruct', 'inject', 'interrupt', 'inspect', 'respect', 'predict', 'contradict',
           'distract', 'inform'}

# made-up word: (near, far, IPA)
RUNES = {
 'zumption': ('zumpable', 'flimption', 'ˈzʌmpʃən'), 'zumpable': ('zumption', 'zockable', 'ˈzʌmpəbəl'),
 'zockture': ('zockable', 'vumpture', 'ˈzɑktʃɚ'), 'zockable': ('zockture', 'plishible', 'ˈzɑkəbəl'),
 'flimption': ('flimpture', 'blaption', 'ˈflɪmpʃən'), 'blaption': ('blapture', 'zumption', 'ˈblæpʃən'),
 'vumpture': ('vumption', 'shogture', 'ˈvʌmptʃɚ'), 'shogture': ('shogment', 'zockture', 'ˈʃɑɡtʃɚ'),
 'plishible': ('plishture', 'zumpable', 'ˈplɪʃəbəl'), 'prestruct': ('preject', 'unstruct', 'pɹiˈstɹʌkt'),
 'misrupt': ('misject', 'unrupt', 'mɪsˈɹʌpt'), 'unject': ('unrupt', 'misject', 'ʌnˈdʒɛkt'),
}
RUNE_NEAR = {'flimpture': 'ˈflɪmptʃɚ', 'blapture': 'ˈblæptʃɚ', 'vumption': 'ˈvʌmpʃən', 'shogment': 'ˈʃɑɡmənt', 'plishture': 'ˈplɪʃtʃɚ',
             'preject': 'pɹiˈdʒɛkt', 'unstruct': 'ʌnˈstɹʌkt', 'misject': 'mɪsˈdʒɛkt', 'unrupt': 'ʌnˈɹʌpt'}
RUNE_SAY = {
 'zumption': 'ZUMP-shun', 'zumpable': 'ZUMP-uh-bul', 'zockture': 'ZOCK-cher', 'zockable': 'ZOCK-uh-bul', 'flimption': 'FLIMP-shun',
 'blaption': 'BLAP-shun', 'vumpture': 'VUMP-cher', 'shogture': 'SHOG-cher', 'plishible': 'PLISH-uh-bul', 'prestruct': 'pree-STRUCT',
 'misrupt': 'miss-RUPT', 'unject': 'un-JECT', 'flimpture': 'FLIMP-cher', 'blapture': 'BLAP-cher', 'vumption': 'VUMP-shun',
 'shogment': 'SHOG-ment', 'plishture': 'PLISH-cher', 'preject': 'pree-JECT', 'unstruct': 'un-STRUCT', 'misject': 'miss-JECT', 'unrupt': 'un-RUPT'}

ENDS = {'tion': 'shun', 'sion': 'shun', 'ture': 'cher', 'able': 'able', 'ible': 'able'}
ZHUN = {'invasion', 'explosion', 'version'}          # -sion says zhun after a vowel or r
END_KEY = {'shun': 'syl:tion', 'zhun': 'syl:zhun', 'cher': 'syl:ture', 'able': 'syl:able'}
ROOTS = ['port', 'struct', 'ject', 'rupt', 'spect', 'dict', 'tract', 'form']
# The word left when the ending comes off, when that is a real word the student may have read in its place.
BASE = {'action': 'act', 'direction': 'direct', 'protection': 'protect', 'inspection': 'inspect', 'construction': 'construct',
        'prediction': 'predict', 'eruption': 'erupt', 'information': 'inform', 'tension': 'tense', 'expansion': 'expand',
        'extension': 'extend', 'invasion': 'invade', 'explosion': 'explode', 'texture': 'text', 'moisture': 'moist', 'departure': 'depart',
        'feature': 'feat', 'enjoyable': 'enjoy', 'fixable': 'fix', 'portable': 'port', 'predictable': 'predict', 'affordable': 'afford',
        'remarkable': 'remark', 'dependable': 'depend', 'reasonable': 'reason', 'flexible': 'flex', 'sensible': 'sense'}

# Beats that play a clip the game already has under another name (rec sounds like wreck), or a sound its spelling does not show.
PARTS = {
 'direction': {1: 'base:wreck'}, 'protection': {1: 'base:teck'}, 'prediction': {0: 'base:predict'}, 'eruption': {1: 'base:rup'},
 'information': {2: 'base:may'}, 'tension': {0: 'base:ten'}, 'expansion': {1: 'base:pan'}, 'extension': {1: 'base:ten'},
 'invasion': {1: 'base:vay'}, 'explosion': {1: 'base:ploe'}, 'picture': {0: 'base:pick'}, 'mixture': {0: 'base:mix'},
 'creature': {0: 'base:cree'}, 'adventure': {1: 'base:ven'}, 'culture': {0: 'base:cull'}, 'furniture': {0: 'base:fur'},
 'readable': {0: 'base:read'}, 'washable': {0: 'base:wash'}, 'enjoyable': {1: 'base:joy'}, 'fixable': {0: 'base:fix'},
 'portable': {0: 'base:port'}, 'remarkable': {1: 'base:mark'}, 'reasonable': {0: 'syl:re', 1: 'syl:zun'}, 'sensible': {0: 'base:sense'},
 'flexible': {0: 'base:flex'}, 'report': {1: 'base:port'}, 'export': {1: 'base:port'}, 'inform': {1: 'base:form'}, 'perform': {1: 'base:form'},
 'subtract': {0: 'base:sub'},
}
SYL_NEW = {
 'syl:tion': ('ʃən', 'shun, as at the end of action'), 'syl:zhun': ('ʒən', 'zhun, as at the end of vision'),
 'syl:ture': ('tʃɚ', 'cher, as at the end of picture'), 'syl:able': ('əbəl', 'uh-bul, as at the end of readable'),
 'syl:ject': ('dʒɛkt', 'jekt, as at the end of reject'), 'syl:dict': ('dɪkt', 'dikt, as at the end of predict'),
 'syl:tract': ('tɹækt', 'trakt, as at the end of subtract'), 'syl:spec': ('spɛk', 'speck, as in the middle of inspection'),
 'syl:struc': ('stɹʌk', 'struck, as at the start of structure'), 'syl:tex': ('tɛks', 'teks, as at the start of texture'),
 'syl:frac': ('fɹæk', 'frack, as at the start of fracture'), 'syl:fea': ('fi', 'fee, as at the start of feature'),
 'syl:mois': ('mɔɪs', 'moyce, as at the start of moisture'), 'syl:ni': ('nɪ', 'nih, as in the middle of furniture'),
 'syl:ford': ('fɔɹd', 'ford, as in the middle of affordable'), 'syl:pend': ('pɛnd', 'pend, as in the middle of dependable'),
 'syl:zun': ('zən', 'zun, as at the end of reason'), 'syl:poss': ('pɑs', 'poss, as at the start of possible'),
 'syl:ac': ('æk', 'ack, as at the start of action'), 'syl:cred': ('kɹɛd', 'kred, as in the middle of incredible'),
}
# Tap choices and base words with no clip in the Studio yet (all real words).
NEW_IPA = {
 'afford': 'əˈfɔɹd', 'caption': 'ˈkæpʃən', 'contract': 'ˈkɑntɹækt', 'create': 'kɹiˈeɪt', 'credible': 'ˈkɹɛdəbəl', 'cultivate': 'ˈkʌltəveɪt',
 'depart': 'dɪˈpɑɹt', 'depend': 'dɪˈpɛnd', 'disrupt': 'dɪsˈɹʌpt', 'eject': 'ɪˈdʒɛkt', 'enjoy': 'ɪnˈdʒɔɪ', 'extend': 'ɪkˈstɛnd',
 'extract': 'ɪkˈstɹækt', 'feat': 'fit', 'flex': 'flɛks', 'fraction': 'ˈfɹækʃən', 'furnish': 'ˈfɝnɪʃ', 'fusion': 'ˈfjuʒən',
 'impossible': 'ɪmˈpɑsəbəl', 'interject': 'ˌɪntɚˈdʒɛkt', 'mixing': 'ˈmɪksɪŋ', 'moist': 'mɔɪst', 'motor': 'ˈmoʊtɚ', 'nation': 'ˈneɪʃən',
 'permit': 'pɚˈmɪt', 'picnic': 'ˈpɪknɪk', 'reader': 'ˈɹidɚ', 'reason': 'ˈɹizən', 'remark': 'ɹɪˈmɑɹk', 'sense': 'sɛns',
 'subject': 'ˈsʌbdʒɛkt', 'tense': 'tɛns', 'text': 'tɛkst', 'venture': 'ˈvɛntʃɚ', 'washing': 'ˈwɑʃɪŋ',
}


def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w7-l4'][0]
    real, runes = [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'; src = RUNES[w] if rune else WORDS[w]
        t = pe['tiles']; assert ''.join(t) == w, w
        near, far = src[:2]; assert len({w, near, far}) == 3, w
        e = dict(w=w, kind=pe['kind'], pattern=pe['pattern'], tiles=t, targetTileIdx=len(t) - 1, options=[near, far])
        if pe['pattern'] == 'roots':
            assert t[-1] in ROOTS and far.endswith(t[-1]), w
            e['root'] = t[-1]
        else:
            assert {'tion': 'tion_sion', 'sion': 'tion_sion', 'ture': 'ture', 'able': 'able', 'ible': 'able'}[t[-1]] == pe['pattern'], w
            e['end'] = 'zhun' if w in ZHUN else ENDS[t[-1]]
            if w in BASE: e['base'] = BASE[w]; assert near == BASE[w], (w, near)
        if rune: assert pe.get('noSpeak'), w; e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            e['es'] = src[2]
            if w in COGNATE: e['cognate'] = True
            real.append(e)
    assert len(real) == 64 and len(runes) == 12 and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    assert set(PARTS) <= set(WORDS) and COGNATE <= set(WORDS) and set(BASE) <= set(WORDS)
    allw = {e['w'] for e in real + runes}
    for e in real + runes: assert e['options'][1] in allw or e['options'][1] in RUNE_NEAR, e['w']
    from check_decodable import blocked, sounds_blocked
    # mix and spec only come near a blocked word by the checker's loosest sound swap. Both are plain words (mix has been in the
    # game since World 1), so they stay. The middle beat of prediction does not: predic is one tile and plays predict.
    bad = [w for w in {o for e in real + runes for o in [e['w'], *e['tiles'], *e['options']]} if blocked(w) or (sounds_blocked(w) and w not in ('mix', 'spec'))]
    assert not bad, ('blocked or sounds blocked', bad)
    return real, runes


def part_keys(e):
    """The sound key of every tile."""
    t = e['tiles']; n = len(t) - 1; mine = PARTS.get(e['w'], {})
    last = END_KEY[e['end']] if 'end' in e else mine.get(n, 'syl:' + t[n])
    first = ['base:' + t[0]] if e['kind'] == 'rune' and 'end' in e else [mine.get(i, 'syl:' + t[i]) for i in range(n)]
    return first + [last]


def ts(real, runes):
    fix = lambda e: row(e).replace('targetTileIdx: 1', 'targetTileIdx: %d' % e['targetTileIdx'])
    return '\n'.join(['export const W7_L4_REAL_WORDS: WordEntry[] = ['] + [fix(e) for e in real] + ['];', '',
                      'export const W7_L4_RUNES: WordEntry[] = ['] + [fix(e) for e in runes] + ['];', ''])


def table(real, runes):
    out = []
    for e in real + runes:
        p = ["end: '%s'" % e['end']] if 'end' in e else ["root: '%s'" % e['root']]
        if 'base' in e: p.append('base: %s' % q(e['base']))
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
    for w, ipa in RUNE_NEAR.items(): out[w] = ('made-up tap choice', RUNE_SAY[w], ipa)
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
