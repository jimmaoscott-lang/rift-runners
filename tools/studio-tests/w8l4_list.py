"""W8-L4 Blackout Hollow word list (Claude, Dec 27, stage 2, prompts S-500 and S-502). Four locks, each one Latin prefix pair of Rift
Edge (W8-L1) with one Greek pair of Null Field (W8-L2). Pool from docs/word-plan.json (level w8-l4, written by
tools/word_plan/w8l4_mkpool.py): 40 words that come back, 24 new words made of the same parts, 12 made-up words (tap only).
docs/DESIGN.md section 41; brief docs/BRIEF-W8-L4.md section 10. The helpers are those of w8l3_list.py, with this level's words put in.
Tap choices are sound buttons: near = the same ending with another part or none, far = the same part with another ending.
Run: python3 -I tools/studio-tests/w8l4_list.py [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l2_list import sounds
import w8l1_list as L1, w8l2_list as L2, w8l3_list as L3

# new word: (near, far, Spanish, English meaning, IPA)
LATIN = {
 'construct': ('instruct', 'contract', 'construir', 'To build something.', 'kənˈstɹʌkt'),
 'consider': ('reconsider', 'consist', 'considerar', 'To think about something with care before you choose.', 'kənˈsɪdɚ'),
 'communicate': ('dedicate', 'community', 'comunicar', 'To share facts or ideas with someone.', 'kəˈmjunəkeɪt'),
 'inhabit': ('habit', 'inhale', 'habitar', 'To live in a place.', 'ɪnˈhæbət'),
 'imprint': ('footprint', 'impress', 'marca o huella', 'A mark left when something is pressed down.', 'ˈɪmpɹɪnt'),
 'immigrate': ('migrate', 'immigrant', 'inmigrar', 'To move to a new country to live there.', 'ˈɪməgɹeɪt'),
 'explore': ('implore', 'explode', 'explorar', 'To go through a place to find out about it.', 'ɪkˈsplɔɹ'),
 'expect': ('respect', 'expel', 'esperar', 'To think that something will happen.', 'ɪkˈspɛkt'),
 'subtotal': ('total', 'subtitle', 'subtotal', 'The sum of one part, before the rest is added.', 'ˈsʌbtoʊtəl'),
 'intersection': ('section', 'intersect', 'intersección', 'The place where two roads cross.', 'ɪntɚˈsɛkʃən'),
 'interface': ('face', 'interstate', 'interfaz', 'The screen or buttons you use to work a machine.', 'ˈɪntɚfeɪs'),
 'translucent': ('recent', 'transplant', 'translúcido', 'Letting some light through, but not clear.', 'tɹænsˈlusənt'),
}
GREEK = {
 'telepathy': ('sympathy', 'telepathic', 'telepatía', 'Sending thoughts from one mind to another, as in stories.', 'təˈlɛpəθi'),
 'autofocus': ('focus', 'autopilot', 'enfoque automático', 'The part of a camera that makes the picture sharp by itself.', 'ˈɔtoʊfoʊkəs'),
 'autocomplete': ('complete', 'autograph', 'autocompletar', 'A tool that finishes your word for you when you type.', 'ɔtoʊkəmˈplit'),
 'photoshoot': ('shoot', 'photograph', 'sesión de fotos', 'A time set to take many pictures.', 'ˈfoʊtoʊʃut'),
 'photocopies': ('copies', 'photocopy', 'fotocopias', 'Copies of a page made by a machine.', 'ˈfoʊtoʊkɑpiz'),
 'microplastic': ('plastic', 'microscopic', 'microplástico', 'Very tiny bits of plastic.', 'maɪkɹoʊˈplæstɪk'),
 'biofuel': ('fuel', 'biomass', 'biocombustible', 'Fuel made from plants or waste.', 'ˈbaɪoʊfjuəl'),
 'biodegradable': ('degradable', 'biodiversity', 'biodegradable', 'Able to rot away and go back into the earth.', 'baɪoʊdɪˈgɹeɪdəbəl'),
 'geoscience': ('science', 'geothermal', 'geociencia', 'The study of the earth and how it works.', 'dʒioʊˈsaɪəns'),
 'topographic': ('photographic', 'topography', 'topográfico', 'Showing how high and low the land is.', 'tɑpəˈgɹæfɪk'),
 'altimeter': ('perimeter', 'altitude', 'altímetro', 'A tool that tells how high up you are.', 'ælˈtɪmətɚ'),
 'graphed': ('laughed', 'graphing', 'graficó', 'Showed numbers with lines or bars.', 'gɹæft'),
}
WORDS = {**LATIN, **GREEK}
NOT_COGNATE = {'imprint', 'autofocus', 'photoshoot'}
# made-up word: (near = another made-up word on the same base, far = the same part on another base, IPA). Every choice is built.
RUNES = {
 'comzump': ('inzump', 'comblap', 'kɑmˈzʌmp'), 'teleclug': ('autoclug', 'teleflimp', 'tɛləˈklʌg'), 'autoflimp': ('geoflimp', 'autoblap', 'ɔtoʊˈflɪmp'),
 'imvump': ('exvump', 'imflotch', 'ɪmˈvʌmp'), 'photoclug': ('bioclug', 'photoshog', 'foʊtoʊˈklʌg'), 'microzump': ('telezump', 'microplish', 'maɪkɹoʊˈzʌmp'),
 'exshog': ('inshog', 'exflimp', 'ɛksˈʃɑg'), 'subplish': ('implish', 'subshog', 'sʌbˈplɪʃ'), 'geovump': ('biovump', 'geoshog', 'dʒioʊˈvʌmp'),
 'interclug': ('transclug', 'interflimp', 'ɪntɚˈklʌg'), 'transvump': ('convump', 'transblap', 'tɹænsˈvʌmp'), 'plishmeter': ('clugmeter', 'zumpgraph', 'ˈplɪʃmitɚ'),
}
RUNE_SAY = {'comzump': 'com-ZUMP', 'teleclug': 'tell-uh-CLUG', 'autoflimp': 'aw-toe-FLIMP', 'imvump': 'im-VUMP', 'photoclug': 'foe-toe-CLUG', 'microzump': 'my-crow-ZUMP',
            'exshog': 'eks-SHOG', 'subplish': 'sub-PLISH', 'geovump': 'jee-oh-VUMP', 'interclug': 'in-ter-CLUG', 'transvump': 'trans-VUMP', 'plishmeter': 'PLISH-meeter'}
OWN = L3.OWN
# The four locks: plan name -> (the pattern that names the lock, the pattern that joins it, short name, name)
LOCKS = {'con_com': ('con_com', 'tele_auto', 'con-, tele-', 'con-, com-, tele- and auto-'), 'in_im': ('in_im', 'photo_micro', 'in-, photo-', 'in-, im-, photo- and micro-'),
         'ex_sub': ('ex_sub', 'bio_geo', 'ex-, bio-', 'ex-, sub-, bio- and geo-'), 'inter_trans': ('inter_trans', 'graph_meter', 'inter-, -meter', 'inter-, trans-, graph and -meter')}
SHARED = ('communicate', 'immigrate')  # one m for the end of the prefix and the start of the base
SHIFT = ['telepathy', 'altimeter']
# What is left when the first part comes off, when that is a word a student may read in its place.
BASE = dict(inhabit='habit', imprint='print', subtotal='total', intersection='section', interface='face', autofocus='focus', autocomplete='complete', photoshoot='shoot',
            photocopies='copies', microplastic='plastic', biofuel='fuel', biodegradable='degradable', geoscience='science')
PLAIN = {'print', 'shoot', 'face', 'fuel', 'top'} | L3.PLAIN  # tiles that play a word's own clip
SAME = dict(L3.SAME, ze='syl:ze')
del SAME['mi']; del SAME['la']
# Tiles that share a recording with the same sound: mi is "muh" in immigrate, to is "toe", grad is "grade", cent is "sent",
# sci is "sigh", ence is "unss" (balance), the o of topographic is "uh", the ti of altimeter is "tih", and the ed of graphed says t.
PARTS = {'immigrate': {1: 'syl:ma'}, 'subtotal': {1: 'base:toe'}, 'biodegradable': {2: 'base:grade'}, 'translucent': {2: 'base:sent'},
         'geoscience': {1: 'base:sigh', 2: 'syl:ance'}, 'topographic': {1: 'syl:o_soft'}, 'altimeter': {1: 'syl:ti_soft'}, 'graphed': {1: 't'}}
SYL_NEW = {
 'syl:cate': ('keɪt', 'kate, like the name Kate, as at the end of communicate'), 'syl:pa': ('pə', 'puh, very short, as in the middle of telepathy'),
 'syl:thy': ('θi', 'thee, with the th of thin, as at the end of telepathy'), 'syl:hab': ('hæb', 'hab, rhymes with cab, as at the start of habit'),
 'syl:grate': ('gɹeɪt', 'great, as at the end of immigrate'), 'syl:lu': ('lu', 'loo, like the start of lucid, as in the middle of translucent'), 'syl:ies': ('iz', 'eez, rhymes with bees, as at the end of copies'),
}
# Tap choices, bases and one-word tiles with no clip in the Studio yet (all real words).
NEW_IPA = {
 'dedicate': 'ˈdɛdəkeɪt', 'community': 'kəˈmjunəti', 'habit': 'ˈhæbət', 'migrate': 'ˈmaɪgɹeɪt', 'immigrant': 'ˈɪməgɹənt', 'implore': 'ɪmˈplɔɹ', 'section': 'ˈsɛkʃən',
 'recent': 'ˈɹisənt', 'sympathy': 'ˈsɪmpəθi', 'copies': 'ˈkɑpiz', 'degradable': 'dɪˈgɹeɪdəbəl', 'science': 'ˈsaɪəns', 'topography': 'təˈpɑgɹəfi', 'laughed': 'læft',
}
NO_LOUD = {'immigrate'}  # its loud vowel is the prefix, which has its own check

BACK = {**L1.WORDS, **L2.WORDS, **L3.WORDS}
for k in ('LATIN', 'GREEK', 'WORDS', 'RUNES', 'RUNE_SAY', 'LOCKS', 'SHARED', 'SHIFT', 'BASE', 'PLAIN', 'SAME', 'PARTS', 'SYL_NEW', 'NEW_IPA', 'NO_LOUD', 'NOT_COGNATE'): setattr(L3, k, globals()[k])
tables, gloss, ts_rows, part_keys = L3.tables, L3.gloss, L3.ts_rows, L3.part_keys
# The checker sends the "yoo" sound as one sound (robot voice test, Dec 27).
YOO = ('communicate', 'biofuel')
second_card = L3.second_card


def clips(real, runes, have): return L3.clips(real, runes, set(have) | {'t'})  # the ed of graphed plays the letter sound t


def ipa_of(w): return BACK[w][4] if w in BACK else L3.ipa_of(w)


def mic_sounds(w):
    s = sounds(ipa_of(w))
    if w in YOO: i = s.index('j'); s[i:i + 2] = ['ju']
    return s


def vowel_places():
    out = L3.vowel_places(); fix = {'communicate: [4, 10]': 'communicate: [3, 9]', 'biofuel: [1, 8]': 'biofuel: [1, 7]'}
    out = [[fix.pop(x, x) for x in part] for part in out]; assert not fix, fix
    return out


def rows():
    """(names that come back, new real words, made-up words), in the order of the plan."""
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w8-l4'][0]
    back, real, runes = [], [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'
        if pe.get('back'): back.append(w); assert w in BACK, w; continue
        src = RUNES[w] if rune else WORDS[w]; t = pe['tiles']; assert ''.join(t) == w, w
        near, far = src[:2]; assert len({w, near, far}) == 3, w
        own = pe['own']; assert own == OWN[pe.get('prefix') or pe['part']] and own in LOCKS[pe['pattern']][:2], w
        latin = 'prefix' in pe; assert rune or latin == (w in LATIN), w
        e = dict(w=w, kind=pe['kind'], pattern=own, tiles=t, target=1 if latin else pe['targetTileIdx'], options=[near, far], latin=latin, part=pe.get('prefix') or pe['part'], lock=pe['pattern'])
        if w in BASE: e['base'] = BASE[w]; assert w.endswith(BASE[w]), w
        if rune: assert pe.get('noSpeak'), w; e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            e['es'] = src[2]
            if w not in NOT_COGNATE: e['cognate'] = True
            real.append(e)
    assert (len(back), len(real), len(runes)) == (40, 24, 12) and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    assert set(SHIFT) == {pe['w'] for pe in me['realWords'] if pe.get('stressShift') and not pe.get('back')}
    from check_decodable import blocked, sounds_blocked
    bad = [w for w in {o for e in real + runes for o in [e['w'], *e['tiles'], *e['options']]} if blocked(w) or sounds_blocked(w)]
    print('look at by hand:', bad, file=sys.stderr)
    return back, real, runes


if __name__ == '__main__':
    back, real, runes = rows()
    if '--mic' in sys.argv: open(sys.argv[sys.argv.index('--mic') + 1], 'w', encoding='utf-8').write(json.dumps({w: mic_sounds(w) for w in back + list(WORDS)}, ensure_ascii=False))
    for t in tables(real + runes): print(*t, sep='\n')
    print(*vowel_places(), sep='\n')
    have = set()
    if '--studio' in sys.argv:
        for x in ('words', 'words2'): have |= set(json.load(open(f"{sys.argv[sys.argv.index('--studio') + 1]}/public/assets/audio/{x}/manifest.json"))['en'])
        c = clips(real, runes, have); print(len(c), sorted(c))
