"""W5-L3 Obsidian Hall word list (Claude, Dec 16, stage 2, prompt S-253). Locks ore, oar and the w rule.
Pool from docs/word-plan.json (level w5-l3). Tap choices (docs/DESIGN.md section 24): never another spelling of the
sound, never a homophone. ore, oar: near = ar in the same frame (or the word plan's swap choice). w rule: near swaps the
w for another consonant so the plain vowel comes back (it is also the tap check partner), far = another pattern.
The w rule reuses four tile clips already recorded: vowelSound o (want), or (war), er (word), aw (wall).
Run:  python3 -I tools/studio-tests/w5l3_list.py [--ts OUT.ts] [--words OUT.txt] [--gloss OUT.ts]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.path.insert(0, HERE)

# word: ([near, far], Spanish, English meaning)
REAL = {
 'more': (['mar', 'mow'], 'más', 'A bigger amount.'),
 'store': (['star', 'stone'], 'tienda o guardar', 'A shop, or to keep for later.'),
 'score': (['scar', 'scone'], 'puntos o anotar', 'The points in a game.'),
 'core': (['car', 'cone'], 'núcleo o centro', 'The middle part of something.'),
 'shore': (['chore', 'shire'], 'orilla', 'Land at the edge of the sea or a lake.'),
 'wore': (['wire', 'woke'], 'usó (ropa)', 'Had on, like clothes.'),
 'ore': (['are', 'oat'], 'mineral', 'Rock that has metal in it.'),
 'tore': (['tar', 'tone'], 'rompió', 'Pulled apart.'),
 'lore': (['lar', 'low'], 'leyendas o saber', 'Old stories and facts.'),
 'chore': (['shore', 'chire'], 'quehacer', 'A small job you must do.'),
 'swore': (['swire', 'sweep'], 'juró', 'Made a firm promise.'),
 'spore': (['spar', 'spoke'], 'espora', 'A tiny seed of a mushroom or mold.'),
 'snore': (['snar', 'snow'], 'roncar', 'To breathe loudly while you sleep.'),
 'bore': (['vore', 'bire'], 'aburrir o taladrar', 'To make someone tired, or to drill a hole.'),
 'sore': (['sar', 'soap'], 'adolorido', 'Hurting.'),
 'board': (['voard', 'burd'], 'tabla', 'A long flat piece of wood.'),
 'roar': (['rar', 'row'], 'rugido o rugir', 'A loud deep sound.'),
 'soar': (['sar', 'soak'], 'elevarse', 'To fly high.'),
 'boar': (['voar', 'bur'], 'jabalí', 'A wild pig.'),
 'hoard': (['hard', 'hood'], 'tesoro guardado o acumular', 'A hidden pile of saved things.'),
 'coarse': (['carse', 'close'], 'áspero o grueso', 'Rough, not smooth.'),
 'oar': (['are', 'oak'], 'remo', 'A long pole used to row a boat.'),
 'want': (['pant', 'went'], 'querer', 'To wish for something.'),
 'work': (['cork', 'week'], 'trabajo o trabajar', 'A job, or to do a job.'),
 'world': (['torld', 'wild'], 'mundo', 'The earth and all that is on it.'),
 'war': (['jar', 'wire'], 'guerra', 'A long fight between sides.'),
 'watch': (['match', 'wash'], 'mirar o reloj', 'To look at, or a small clock you wear.'),
 'word': (['cord', 'weed'], 'palabra', 'A group of letters that means something.'),
 'worth': (['north', 'with'], 'valor', 'How much something is good for.'),
 'wash': (['cash', 'wish'], 'lavar', 'To clean with water.'),
 'worst': (['forst', 'west'], 'peor', 'The most bad.'),
 'worse': (['horse', 'wise'], 'peor', 'More bad.'),
 'squad': (['scad', 'squid'], 'escuadrón', 'A small team.'),
 'warm': (['farm', 'wim'], 'tibio', 'A little hot.'),
 'ward': (['card', 'weed'], 'sala o proteger', 'A part of a hospital, or to keep away.'),
 'warn': (['barn', 'win'], 'advertir', 'To tell about danger.'),
 'swap': (['slap', 'sweep'], 'intercambiar', 'To trade one thing for another.'),
 'swamp': (['stamp', 'swim'], 'pantano', 'Wet, muddy land.'),
 'swan': (['scan', 'swim'], 'cisne', 'A large water bird with a long neck.'),
 'wand': (['band', 'wind'], 'varita', 'A thin stick used for magic.'),
 'swarm': (['starm', 'swim'], 'enjambre', 'A big group that moves together.'),
 'wasp': (['gasp', 'wisp'], 'avispa', 'A flying bug that stings.'),
 'worm': (['form', 'warm'], 'gusano', 'A long, soft animal with no legs.'),
 'squash': (['stash', 'squish'], 'aplastar o calabaza', 'To press flat, or a kind of vegetable.'),
 'warp': (['carp', 'wipe'], 'deformar', 'To bend out of shape.'),
 'squat': (['scat', 'squid'], 'ponerse en cuclillas', 'To bend your knees and sit low.'),
 'wall': (['pal', 'well'], 'pared o muro', 'A side of a room or a tall barrier.'),
 'wart': (['cart', 'wit'], 'verruga', 'A small hard bump on the skin.'),
 'swab': (['slab', 'swim'], 'hisopo', 'A small stick with cotton on the end.'),
 'harsh': (['harch', 'heersh'], 'duro o severo', 'Rough and unkind.'),
 'marsh': (['march', 'mash'], 'ciénaga', 'Soft wet land with tall grass.'),
 'starch': (['storch', 'stash'], 'almidón', 'A white food part in bread and potatoes.'),
 'scorch': (['scarch', 'scotch'], 'chamuscar', 'To burn the top of something.'),
 'stark': (['stork', 'stack'], 'desolado o marcado', 'Bare and plain to see.'),
 'dorm': (['darm', 'dome'], 'dormitorio', 'A building where students sleep.'),
 'gorge': (['garge', 'gage'], 'desfiladero', 'A deep, narrow valley.'),
 'tarp': (['torp', 'tap'], 'lona', 'A large waterproof cloth.'),
}
# Runes: near = ar in the same frame, far = ee in the same frame.
def rune_opts(tiles, t):
    a, z = ''.join(tiles[:t]), ''.join(tiles[t + 1:])
    return [a + 'ar' + z, a + 'ee' + z]
# Same-sound spellings Chrome's backup transcript may write. Azure is the main checker.
SAY_ALSO = {'ore': ['or', 'oar'], 'oar': ['or', 'ore'], 'bore': ['boar'], 'boar': ['bore'], 'sore': ['soar'],
            'soar': ['sore'], 'hoard': ['horde'], 'core': ['corps'], 'coarse': ['course'], 'wore': ['war'],
            'war': ['wore'], 'warn': ['worn'], 'board': ['bored'], 'word': ['whirred']}

def w_sound(w, tile):
    if tile == 'ar': return 'or'
    if tile == 'or': return 'er'
    if tile == 'a': return 'aw' if w.endswith('all') else 'o'
    raise ValueError(w)

def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w5-l3'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w, tiles, t, pat = pe['w'], pe['tiles'], pe['targetTileIdx'], pe['pattern']
        opts, es, _ = REAL[w]
        e = dict(w=w, kind='real', pattern=pat, tiles=tiles, targetTileIdx=t, options=opts, es=es)
        if pe.get('cognate'): e['cognate'] = True
        if w in SAY_ALSO: e['sayAlso'] = SAY_ALSO[w]
        e['vowelSound'] = 'or' if pat in ('ore', 'oar') else w_sound(w, tiles[t]) if pat == 'w_rule' else pat
        assert ''.join(tiles) == w, w
        real.append(e)
    for pe in me['runes']:
        runes.append(dict(w=pe['w'], kind='rune', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=pe['targetTileIdx'],
                          options=rune_opts(pe['tiles'], pe['targetTileIdx']), azureRef=pe['w'], vowelSound='or'))
    assert sorted(x['w'] for x in real) == sorted(REAL), 'REAL and the plan differ'
    pool = {e['w'] for e in real + runes}
    for e in real + runes:
        for o in e['options']:
            assert o != e['w'], e['w']
            if e['kind'] == 'rune': assert o not in pool, (e['w'], o)
        assert len(set(e['options'])) == 2, e['w']
    return real, runes

def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def row(e):
    p = ['w: %s' % q(e['w']), "kind: '%s'" % e['kind'], "pattern: '%s'" % e['pattern'],
         'tiles: [%s]' % ', '.join(q(t) for t in e['tiles']), 'targetTileIdx: %d' % e['targetTileIdx'],
         'options: [%s]' % ', '.join(q(t) for t in e['options'])]
    if 'es' in e: p.append('es: %s' % q(e['es']))
    if e.get('cognate'): p.append('cognate: true')
    if 'sayAlso' in e: p.append('sayAlso: [%s]' % ', '.join(q(t) for t in e['sayAlso']))
    if 'azureRef' in e: p.append('azureRef: %s' % q(e['azureRef']))
    p.append("vowelSound: '%s'" % e['vowelSound'])
    return '  { ' + ', '.join(p) + ' },'

def ts(real, runes):
    return '\n'.join(['export const W5_L3_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W5_L3_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])

def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(es), q(en)) for w, (_, es, en) in REAL.items())

if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w').write(text)
    out('--ts', '// Written by tools/studio-tests/w5l3_list.py --ts. Copy exactly; do not retype, reorder or fix any row.\n' + ts(real, runes))
    out('--words', ' '.join(sorted({w for e in real + runes for w in [e['w'], *e['options']]})))
    out('--gloss', gloss() + '\n')
    print(len(real), 'words,', len(runes), 'runes ok')
