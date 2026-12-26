# w8l2_mkpool.py: writes the W8-L2 Null Field pool into docs/word-plan.json and the "### W8-L2 Null Field" part of
# docs/WORD-PLAN.md (Claude, Dec 26, W8-L2 brief). Replaces the Dec 6 punctuation draft. Made-up word share 0.15: pool 64 real
# words and 12 runes. Four locks, 16 real words and 3 runes each: tele- and auto-, photo- and micro-, bio- and geo- (with two
# -ology words), graph and -meter.
# Each word is written "tiles=syllables" (and "=base+ending" for graphics and graphing). The tiles show the word parts: the Greek part is its own tile (the first tile in
# locks 1 to 3; the graph or meter tile in lock 4), a second taught Greek part is one tile too (tele|photo, auto|bio|gra|phy),
# a one-beat rest is one tile and a longer rest is split into its beats. The syllables say how the word sounds, and they can
# differ from the tiles where the stress moves (tiles bio|lo|gy, sounds bi-ol-o-gy). Three words blend the part into the
# rest, so their tiles are beats: pho|ton, mi|crobe, tech|no|lo|gy, and ec|ology, which shows -ology instead.
# Stage 2 (Dec 26): the checker reads ch as k from this level on (key ch_k, tools/phonics.py), so technology took the place of zoology
# and biochemist the place of geographic.
# Left out because the checker cannot read them (tools/word_plan/check_passages.py): chronometer (not in the dictionary),
# television, automobile, biosphere, paragraph, barometer,
# and words the dictionary does not list or that are too rare (autofocus, autocorrect, photocell, photoshoot, microgram,
# biofuel, geode, pictograph, digraph).
# Runes: a Greek part and a made-up base whose clip already works, tap only (noSpeak).
# Env: DRY=1 (do not write), V=1. Do not run tools/word_plan/build.py.
import json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools', 'word_plan')); sys.path.insert(0, os.path.join(R, 'tools'))
import build as B
SETS = {
 'tele_auto': ('tele-phone=tel-e-phone tele-graph=tel-e-graph tele-scope=tel-e-scope tele-gram=tel-e-gram '
               'tele-photo=tel-e-pho-to tele-port=tel-e-port tele-cast=tel-e-cast tele-path-ic=tel-e-path-ic '
               'auto=au-to auto-mat-ic=au-to-mat-ic auto-graph=au-to-graph auto-pi-lot=au-to-pi-lot auto-mate=au-to-mate '
               'auto-ma-tion=au-to-ma-tion auto-mo-tive=au-to-mo-tive auto-bio-gra-phy=au-to-bi-og-ra-phy'),
 'photo_micro': ('photo=pho-to pho-ton=pho-ton photo-graph=pho-to-graph photo-cop-y=pho-to-cop-y '
                 'photo-graph-ic=pho-to-graph-ic photo-gen-ic=pho-to-gen-ic photo-gra-phy=pho-tog-ra-phy '
                 'photo-e-lec-tric=pho-to-e-lec-tric '
                 'micro-scope=mi-cro-scope micro-phone=mi-cro-phone micro-wave=mi-cro-wave micro-chip=mi-cro-chip '
                 'mi-crobe=mi-crobe micro-film=mi-cro-film micro-scop-ic=mi-cro-scop-ic micro-bio-lo-gy=mi-cro-bi-ol-o-gy'),
 'bio_geo': ('bio-lo-gy=bi-ol-o-gy bio-gra-phy=bi-og-ra-phy bio-lo-gist=bi-ol-o-gist bio-mass=bi-o-mass bio-nic=bi-on-ic '
             'bio-met-ric=bi-o-met-ric bio-di-ver-si-ty=bi-o-di-ver-si-ty bio-chem-ist=bi-o-chem-ist '
             'geo-lo-gy=ge-ol-o-gy geo-gra-phy=ge-og-ra-phy geo-me-try=ge-om-e-try geo-lo-gist=ge-ol-o-gist '
             'geo-ther-mal=ge-o-ther-mal geo-met-ric=ge-o-met-ric '
             'ec-ology=e-col-o-gy tech-no-lo-gy=tech-nol-o-gy'),
 'graph_meter': ('graph=graph graph-ic=graph-ic graph-ics=graph-ics=graphic+s graph-ite=graph-ite graph-ing=graph-ing=graph+ing '
                 'pho-no-graph=pho-no-graph pol-y-graph=pol-y-graph in-fo-graph-ic=in-fo-graph-ic '
                 'meter=me-ter ther-mo-meter=ther-mom-e-ter speed-o-meter=speed-om-e-ter ki-lo-meter=ki-lom-e-ter '
                 'cen-ti-meter=cen-ti-me-ter mil-li-meter=mil-li-me-ter di-a-meter=di-am-e-ter per-i-meter=per-im-e-ter')}
RUNES = {'tele_auto': 'tele-flimp=tel-e-flimp auto-blap=au-to-blap tele-vump=tel-e-vump',
         'photo_micro': 'photo-shog=pho-to-shog micro-plish=mi-cro-plish photo-zump=pho-to-zump',
         'bio_geo': 'bio-clug=bi-o-clug geo-flimp=ge-o-flimp bio-vump=bi-o-vump',
         'graph_meter': 'blap-graph=blap-graph clug-meter=clug-me-ter zump-graph=zump-graph'}
PARTS = ['tele', 'auto', 'photo', 'micro', 'bio', 'geo', 'ology', 'graph', 'meter']
LOCK_PARTS = {'tele_auto': ['tele', 'auto'], 'photo_micro': ['photo', 'micro'], 'bio_geo': ['bio', 'geo', 'ology'],
              'graph_meter': ['graph', 'meter']}
# The part blends into the rest of the word, so the tiles are beats and the first beat is the target.
BLENDED = {'photon': 'photo', 'microbe': 'micro', 'technology': 'ology'}
# Everyday words; the other 47 are middle school words (grades 4 to 8 science, math and social studies).
EVERYDAY = set('telephone telecast teleport auto autograph autopilot photo photograph photocopy photogenic microphone '
               'microwave microchip graphic graphics meter speedometer'.split())
# Words where the stress moves and a Greek part changes its sound, and the two readings of kilometer.
SHIFT = {'biology': 'bio', 'biography': 'bio', 'biologist': 'bio', 'bionic': 'bio', 'geology': 'geo', 'geography': 'geo',
         'geometry': 'geo', 'geologist': 'geo', 'photography': 'photo', 'autobiography': 'bio', 'microbiology': 'bio',
         'thermometer': 'meter', 'speedometer': 'meter', 'kilometer': 'meter', 'diameter': 'meter', 'perimeter': 'meter'}
LABEL = {'tele_auto': 'tele- and auto-', 'photo_micro': 'photo- and micro-', 'bio_geo': 'bio- and geo- (with -ology)',
         'graph_meter': 'graph and -meter'}
P = os.path.join(R, 'docs', 'word-plan.json')
MD = os.path.join(R, 'docs', 'WORD-PLAN.md')
d = json.load(open(P))
idx = [k for k, x in enumerate(B.LEVELS) if x['id'] == 'w8-l2'][0]
lvdef = dict(B.LEVELS[idx])
def mk(tok, lock, real):
    tl, syl, morph = (tok.split('=') + [None])[:3]
    tiles = tl.split('-'); w = ''.join(tiles)
    part = BLENDED.get(w) or next(p for p in LOCK_PARTS[lock] if p in tiles)
    ti = 0 if w in BLENDED else tiles.index(part)
    assert ''.join(syl.split('-')) == w, tok
    t = B.parse_token((f'{w}={syl}' if '-' in syl else w) + (f'={morph}' if morph else ''))
    e = B.entry_for(t, idx, lvdef, real=real)
    unread = e.get('pattern') == '?'
    e.update(w=w, part=part, pattern=lock, tiles=tiles, targetTileIdx=ti)
    if '-' in syl: e['syl'] = syl
    for k in ('vowelSound', 'review'): e.pop(k, None)
    if w in SHIFT: e['stressShift'] = SHIFT[w]
    if w == 'kilometer': e['alsoSaid'] = 'kil-o-me-ter'
    if not real: e['noSpeak'] = True
    if unread: e['_unread'] = True
    return e
real = [mk(t, k, True) for k, v in SETS.items() for t in v.split()]
runes = [mk(t, k, False) for k, v in RUNES.items() for t in v.split()]
# graphing is not in the pronouncing dictionary, so its sound cannot be matched here; the checkers read it as graph + ing.
bad = [e['w'] for e in real + runes if e.pop('_unread', False) and B.P.cmu_has(e['w'])]
old = next(x for x in d['levels'] if x['id'] == 'w8-l2')
lv = dict(old)
lv.update(name='Null Field', locks=list(SETS), teaches=[], runeShare=0.15, need={'reads': 49, 'real': 59, 'runes': 11},
          realWords=real, runes=runes, swapSets=[],
          note='Greek word parts tele- and auto-, photo- and micro-, bio- and geo- (with two -ology words), graph and -meter, plus '
               'the "ph says f" card and phrase cards (docs/W8-L2-ORDERS.md). The Greek part is its own tile; "syl" says how the '
               'word sounds and can differ from the tiles where the stress moves ("stressShift" names the part that changes). '
               'Made-up word share 0.15; runes are a Greek part plus a made-up base and tap only (noSpeak). In technology and '
               'biochemist ch says k (key ch_k, stage 2).')
if not os.environ.get('DRY'):
    d['levels'] = [lv if x['id'] == 'w8-l2' else x for x in d['levels']]
    json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
    # the W8-L2 part of docs/WORD-PLAN.md, from its heading to the next "### "
    sec = ['### W8-L2 Null Field', '', '- **Map:** ' + lv['map'], '- **Locks:** ' + ', '.join(LABEL[k] for k in SETS),
           '- **Rune share 0.15.** At least 49 reads: needs 59 real words and 11 runes. Pool: %d real words, %d runes, tap only.' % (len(real), len(runes)),
           '- Rewritten Dec 26 with the W8-L2 brief, `tools/word_plan/w8l2_mkpool.py`. The Greek part is its own tile; a word is '
           'shown here by its tiles. Words marked ^ move the stress, so a part changes its sound (bio in biology). '
           '16 phrase cards are in [docs/W8-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-ORDERS.md).',
           '', '| Pattern | Real words |', '|---|---|']
    for k in SETS:
        sec.append('| %s | %s |' % (LABEL[k], ', '.join('-'.join(e['tiles']) + ('^' if e.get('stressShift') else '') for e in real if e['pattern'] == k)))
    sec += ['', 'Runes: ' + ', '.join('-'.join(e['tiles']) for e in runes), '', '']
    md = open(MD, encoding='utf-8').read()
    a = md.index('### W8-L2 Null Field'); b = md.index('### ', a + 5)
    open(MD, 'w', encoding='utf-8').write(md[:a] + '\n'.join(sec) + md[b:])
from collections import Counter
ws = {e['w'] for e in real}
assert len(ws) == 64 and EVERYDAY <= ws and set(SHIFT) <= ws
print(len(real), 'real', len(runes), 'runes', dict(Counter(e['pattern'] for e in real)), dict(Counter(e['part'] for e in real)),
      'middle school', len(ws - EVERYDAY), 'stress shift', len(SHIFT))
print('the given syllables do not read or do not match the sound:', bad)
if os.environ.get('V'):
    for e in real + runes: print(e)
realset = {e['w'] for l in d['levels'] for e in l['realWords']}
for e in runes:
    if B.P.cmu_has(e['w']) or B.zipf(e['w']) >= 1.5 or B.blocked(e['w']) or B.sounds_blocked(e['w']) or e['w'] in realset: print('RUNE IS A WORD OR UNSAFE', e['w'])
