"""W8-L3 Hydra Pools word list (Claude, Dec 27, stage 2, prompts S-478 and S-480). Four locks, each made of two older locks of
Rift Edge (W8-L1) or Null Field (W8-L2). Pool from docs/word-plan.json (level w8-l3, written by tools/word_plan/w8l3_mkpool.py):
32 words that come back, 32 new words made of the same parts, 12 made-up words (tap only). docs/DESIGN.md section 40; brief
docs/BRIEF-W8-L3.md section 10.
Every word keeps the pattern of its own older lock (con_com, tele_auto ...), so its rule card, tiles and mic rule are the built ones.
The level's lockGroups puts two older patterns under one lock. The 32 words that come back are picked by name from the built banks.
Tap choices are sound buttons: near = the same ending with another part or none, far = the same part with another ending.
Run: python3 -I tools/studio-tests/w8l3_list.py [--mic OUT.json]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path[:0] = [HERE, os.path.join(ROOT, 'tools')]
from w7l1_list import q, row
from w7l2_list import sounds
import w8l1_list as L1, w8l2_list as L2

# new word: (near, far, Spanish, English meaning, IPA)
LATIN = {
 'confirm': ('firm', 'confess', 'confirmar', 'To make sure, or say for sure, that something is true.', 'kənˈfɝm'),
 'confess': ('profess', 'confirm', 'confesar', 'To admit that you did something wrong.', 'kənˈfɛs'),
 'comment': ('moment', 'commit', 'comentario', 'Something you say or write about a topic.', 'ˈkɑmɛnt'),
 'compose': ('expose', 'compete', 'componer', 'To write or make something, like a song or a letter.', 'kəmˈpoʊz'),
 'insist': ('consist', 'inspect', 'insistir', 'To say something firmly and not give in.', 'ɪnˈsɪst'),
 'inform': ('perform', 'invent', 'informar', 'To tell someone facts.', 'ɪnˈfɔɹm'),
 'incomplete': ('complete', 'indirect', 'incompleto', 'Not finished; a part is missing.', 'ɪnkəmˈplit'),
 'imbalance': ('balance', 'impact', 'desequilibrio', 'When two sides are not equal.', 'ɪmˈbæləns'),
 'explain': ('complain', 'explode', 'explicar', 'To make something clear so others understand it.', 'ɪkˈspleɪn'),
 'extinct': ('instinct', 'extend', 'extinto', 'Gone forever, with none left alive.', 'ɪkˈstɪŋkt'),
 'subside': ('inside', 'submerge', 'disminuir', 'To calm down or get less strong.', 'səbˈsaɪd'),
 'subplot': ('plot', 'subset', 'trama secundaria', 'A smaller story inside a bigger story.', 'ˈsʌbplɑt'),
 'interpret': ('intercept', 'internet', 'interpretar', 'To work out or tell what something means.', 'ɪnˈtɝpɹɪt'),
 'interval': ('internal', 'interact', 'intervalo', 'The time or space between two things.', 'ˈɪntɚvəl'),
 'translation': ('relation', 'transaction', 'traducción', 'Words changed from one language into another.', 'tɹænzˈleɪʃən'),
 'transatlantic': ('atlantic', 'transaction', 'transatlántico', 'Going across the Atlantic Ocean.', 'tɹænzətˈlæntɪk'),
}
GREEK = {
 'telescopic': ('microscopic', 'telepathic', 'telescópico', 'Able to make far things look near, like a telescope.', 'tɛləˈskɑpɪk'),
 'telethon': ('marathon', 'telephone', 'teletón', 'A long TV show that raises money.', 'ˈtɛləθɑn'),
 'automated': ('automotive', 'automate', 'automatizado', 'Run by machines, with little help from people.', 'ˈɔtəmeɪtɪd'),
 'autonomy': ('economy', 'automatic', 'autonomía', 'The freedom to make your own choices.', 'ɔˈtɑnəmi'),
 'photographer': ('geographer', 'photography', 'fotógrafo', 'A person who takes pictures with a camera.', 'fəˈtɑgɹəfɚ'),
 'photons': ('protons', 'photon', 'fotones', 'Tiny bits of light.', 'ˈfoʊtɑnz'),
 'microbes': ('probes', 'microbe', 'microbios', 'Living things too tiny to see without a microscope.', 'ˈmaɪkɹoʊbz'),
 'microscopes': ('telescopes', 'microscope', 'microscopios', 'Tools that make tiny things look big.', 'ˈmaɪkɹəskoʊps'),
 'biome': ('genome', 'biomass', 'bioma', 'A big area with its own weather, plants and animals, like a desert.', 'ˈbaɪoʊm'),
 'biotech': ('tech', 'biomass', 'biotecnología', 'The use of living things to make products.', 'ˈbaɪoʊtɛk'),
 'geographic': ('photographic', 'geometric', 'geográfico', 'About places on the earth.', 'dʒiəˈgɹæfɪk'),
 'geographer': ('photographer', 'geography', 'geógrafo', 'A person who studies the earth and its places.', 'dʒiˈɑgɹəfɚ'),
 'zoology': ('biology', 'geology', 'zoología', 'The study of animals.', 'zoʊˈɑlədʒi'),
 'methodology': ('technology', 'method', 'metodología', 'The set of steps used to study or do something.', 'mɛθəˈdɑlədʒi'),
 'odometer': ('thermometer', 'perimeter', 'odómetro', 'The tool in a car that shows how far it has gone.', 'oʊˈdɑmətɚ'),
 'graphical': ('magical', 'graphic', 'gráfico', 'Shown with pictures or graphs.', 'ˈgɹæfɪkəl'),
}
WORDS = {**LATIN, **GREEK}
NOT_COGNATE = {'subside', 'subplot', 'imbalance'}
# made-up word: (near = another made-up word on the same base, far = the same part on another base, IPA). Every choice is built.
RUNES = {
 'conshog': ('unshog', 'conflimp', 'kɑnˈʃɑg'), 'imflotch': ('misflotch', 'implish', 'ɪmˈflɑtʃ'), 'inzump': ('unzump', 'inshog', 'ɪnˈzʌmp'),
 'exflimp': ('reflimp', 'exclug', 'ɛksˈflɪmp'), 'subshog': ('reshog', 'subflotch', 'sʌbˈʃɑg'), 'transclug': ('disclug', 'transblap', 'tɹænsˈklʌg'),
 'telezump': ('photozump', 'televump', 'tɛləˈzʌmp'), 'autoclug': ('bioclug', 'autoblap', 'ɔtoʊˈklʌg'), 'microvump': ('biovump', 'microplish', 'maɪkɹoʊˈvʌmp'),
 'geoshog': ('photoshog', 'geoflimp', 'dʒioʊˈʃɑg'), 'bioplish': ('microplish', 'bioclug', 'baɪoʊˈplɪʃ'), 'flimpmeter': ('clugmeter', 'blapgraph', 'ˈflɪmpmitɚ'),
}
RUNE_SAY = {'conshog': 'con-SHOG', 'imflotch': 'im-FLOTCH', 'inzump': 'in-ZUMP', 'exflimp': 'eks-FLIMP', 'subshog': 'sub-SHOG', 'transclug': 'trans-CLUG',
            'telezump': 'tell-uh-ZUMP', 'autoclug': 'aw-toe-CLUG', 'microvump': 'my-crow-VUMP', 'geoshog': 'jee-oh-SHOG', 'bioplish': 'by-oh-PLISH', 'flimpmeter': 'FLIMP-meeter'}
# The game's own pattern of a word: the older lock its part belongs to.
OWN = {'con': 'con_com', 'com': 'con_com', 'in': 'in_im', 'im': 'in_im', 'ex': 'ex_sub', 'sub': 'ex_sub', 'inter': 'inter_trans', 'trans': 'inter_trans',
       'tele': 'tele_auto', 'auto': 'tele_auto', 'photo': 'photo_micro', 'micro': 'photo_micro', 'bio': 'bio_geo', 'geo': 'bio_geo', 'ology': 'bio_geo', 'graph': 'graph_meter', 'meter': 'graph_meter'}
# The four locks: plan name -> (the pattern that names the lock, the pattern that joins it, short name, name)
LOCKS = {'latin_a': ('con_com', 'in_im', 'con-, in-', 'con-, com-, in- and im-'), 'latin_b': ('ex_sub', 'inter_trans', 'ex-, inter-', 'ex-, sub-, inter- and trans-'),
         'greek_a': ('tele_auto', 'photo_micro', 'tele-, photo-', 'tele-, auto-, photo- and micro-'), 'greek_b': ('bio_geo', 'graph_meter', 'bio-, -meter', 'bio-, geo-, -ology, graph and -meter')}
SHARED = ('comment',)          # one m for the end of the prefix and the start of the base
NOT = ['incomplete', 'imbalance']  # in- and im- mean not
SHIFT = ['autonomy', 'photographer', 'geographer', 'odometer']
# What is left when the first part comes off, when that is a word a student may read in its place.
BASE = dict(confirm='firm', compose='pose', inform='form', incomplete='complete', imbalance='balance', explain='plain', subside='side', subplot='plot',
            transatlantic='atlantic', microscopes='scopes', biotech='tech', geographic='graphic')
PLAIN = {'firm', 'form', 'side', 'plot', 'auto', 'photo', 'graph', 'scopes', 'method', 'meter'} | L1.PLAIN | L2.PLAIN  # tiles that play a word's own clip
SAME = {'pho': 'syl:fo', 'pher': 'syl:fer', 'mi': 'base:my', 'bi': 'base:by', 'la': 'base:lay'}  # tiles that share a recording with the same sound
PARTS = {'automated': {1: 'base:may'}, 'graphical': {1: 'syl:i_soft'}, 'odometer': {1: 'syl:do'}}
SYL_NEW = {
 'syl:fess': ('fɛs', 'fess, rhymes with less, as at the end of confess'), 'syl:sist': ('sɪst', 'sist, as at the end of insist'),
 'syl:bal': ('bæl', 'bal, rhymes with pal, as at the start of balance'), 'syl:ance': ('əns', 'unss, as at the end of balance'),
 'syl:tinct': ('tɪŋkt', 'tinkt, as at the end of extinct'), 'syl:pret': ('pɹɛt', 'pret, the first part of pretzel, rhymes with bet'),
 'syl:val': ('væl', 'val, like the name Val, rhymes with pal'), 'syl:lan': ('læn', 'lan, rhymes with plan, as in the middle of atlantic'),
 'syl:thon': ('θɑn', 'thon, rhymes with on, with the th of thin, as at the end of marathon'), 'syl:ted': ('tɛd', 'ted, like the name Ted, rhymes with bed'),
 'syl:tons': ('tɑnz', 'tahnz, rhymes with the name Ron with a z, as at the end of photons'), 'syl:crobes': ('kɹoʊbz', 'crobes, rhymes with robes, as at the end of microbes'),
 'syl:ome': ('oʊm', 'ohm, rhymes with home, as at the end of biome'), 'syl:zo': ('zoʊ', 'zoh, rhymes with go, as at the start of zoology'),
}
# Tap choices, bases and one-word tiles with no clip in the Studio yet (all real words).
NEW_IPA = {
 'profess': 'pɹəˈfɛs', 'consist': 'kənˈsɪst', 'pose': 'poʊz', 'balance': 'ˈbæləns', 'instinct': 'ˈɪnstɪŋkt', 'plot': 'plɑt', 'internal': 'ɪnˈtɝnəl',
 'relation': 'ɹɪˈleɪʃən', 'atlantic': 'ətˈlæntɪk', 'marathon': 'ˈmæɹəθɑn', 'economy': 'ɪˈkɑnəmi', 'protons': 'ˈpɹoʊtɑnz', 'probes': 'pɹoʊbz',
 'telescopes': 'ˈtɛləskoʊps', 'scopes': 'skoʊps', 'genome': 'ˈdʒinoʊm', 'tech': 'tɛk', 'method': 'ˈmɛθəd', 'magical': 'ˈmædʒɪkəl',
}
NO_LOUD = {'interpret'}  # its first beat after the prefix is weak in fast speech and full in a careful one: both are right


def vowel_places():
    """TypeScript rows of the loud vowels: (latin loud, latin r, greek loud, greek r)."""
    keep = (L1.WORDS, L1.CHECKER, L1.SHARED, L2.WORDS)
    L1.WORDS, L1.CHECKER, L1.SHARED = {w: v for w, v in LATIN.items() if w not in NO_LOUD}, {}, SHARED; L2.WORDS = GREEK
    a, b = L1.vowel_places(); c, d = L2.vowel_places()
    L1.WORDS, L1.CHECKER, L1.SHARED, L2.WORDS = keep
    return a, b, c, d


def rows():
    """(names that come back, new real words, made-up words), in the order of the plan."""
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w8-l3'][0]
    back, real, runes = [], [], []
    for pe in me['realWords'] + me['runes']:
        w = pe['w']; rune = pe['kind'] == 'rune'
        if pe.get('back'): back.append(w); assert w in (L1.WORDS if pe['back'] == 'w8-l1' else L2.WORDS), w; continue
        src = RUNES[w] if rune else WORDS[w]; t = pe['tiles']; assert ''.join(t) == w, w
        near, far = src[:2]; assert len({w, near, far}) == 3, w
        own = OWN[pe.get('prefix') or pe['part']]; assert own in LOCKS[pe['pattern']][:2], w
        latin = 'prefix' in pe; assert latin == (w in LATIN) or rune
        # A Latin word's split mark sits after the prefix (tile 1), as on Rift Edge.
        e = dict(w=w, kind=pe['kind'], pattern=own, tiles=t, target=1 if latin else pe['targetTileIdx'], options=[near, far], latin=latin, part=pe.get('prefix') or pe['part'], lock=pe['pattern'])
        if w in BASE: e['base'] = BASE[w]; assert w.endswith(BASE[w]), w
        if rune: assert pe.get('noSpeak'), w; e.update(azureRef=w, noSpeak=True); runes.append(e)
        else:
            e['es'] = src[2]
            if w not in NOT_COGNATE: e['cognate'] = True
            real.append(e)
    assert (len(back), len(real), len(runes)) == (32, 32, 12) and set(WORDS) == {e['w'] for e in real} and set(RUNES) == {e['w'] for e in runes}
    assert set(SHIFT) == {pe['w'] for pe in me['realWords'] if pe.get('stressShift') and not pe.get('back')}
    from check_decodable import blocked, sounds_blocked
    bad = [w for w in {o for e in real + runes for o in [e['w'], *e['tiles'], *e['options']]} if blocked(w) or sounds_blocked(w)]
    print('look at by hand:', bad, file=sys.stderr)
    return back, real, runes


def part_keys(e):
    mine = PARTS.get(e['w'], {})
    return [mine.get(i) or SAME.get(t) or ('base:' + t if t in PLAIN else 'syl:' + t) for i, t in enumerate(e['tiles'])]


def ts_rows(es): return '\n'.join(row(e).replace('targetTileIdx: 1', 'targetTileIdx: %d' % e['target']) for e in es)


def second_card(w):
    if w == 'biotech': return 'ch_k'
    if w in ('zoology', 'methodology'): return 'ology'
    if w in SHIFT: return 'strong_beat'
    return 'ph_f' if 'ph' in w else None


def ipa_of(w):
    for t in (WORDS, L1.WORDS, L2.WORDS):
        if w in t: return t[w][4]
    return NEW_IPA.get(w) or json.load(open(os.path.join(ROOT, 'docs', 'word-ipa.json'), encoding='utf-8'))[w]


def tables(es):
    """(rows for latinWords.ts, rows for greekWords.ts)"""
    la, gr = [], []
    for e in es:
        if e['latin']:
            p = ["prefix: '%s'" % e['part']]
            if 'base' in e: p.append('base: %s' % q(e['base']))
            if e['w'] in SHARED: p.append('shared: true')
        else:
            p = ["part: '%s'" % e['part']]
            if 'base' in e: p += ['first: %d' % (len(sounds(WORDS[e['w']][4])) - len(sounds(ipa_of(e['base'])))), 'base: %s' % q(e['base'])]
            c = second_card(e['w']) if e['kind'] == 'real' else None
            if c: p.append("card: '%s'" % c)
            if e['w'] in SHIFT: p.append('shift: true')
        p.append('sounds: [%s]' % ', '.join(q(k) for k in part_keys(e)))
        (la if e['latin'] else gr).append('  %s: { %s },' % (e['w'], ', '.join(p)))
    return la, gr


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
    back, real, runes = rows()
    if '--mic' in sys.argv: open(sys.argv[sys.argv.index('--mic') + 1], 'w', encoding='utf-8').write(json.dumps({w: sounds(ipa_of(w)) for w in back + list(WORDS)}, ensure_ascii=False))
    print(len(back), 'back,', len(real), 'new,', len(runes), 'runes')
    if '-v' in sys.argv: print(*[r for t in tables(real + runes) for r in t], *vowel_places(), ts_rows(real + runes), sep='\n')
