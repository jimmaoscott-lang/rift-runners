"""W5-L2 Lava Steps word list (Claude, Dec 15, stage 2, prompt S-246). Locks er, ir, ur: one sound, three spellings.
Pool from docs/word-plan.json (level w5-l2). One change at stage 2: herb became perm (American English drops the h in
herb, so it does not decode). Tap choices (docs/DESIGN.md section 23): never another spelling of the sound, never a
homophone; near choice = ar or or in the same frame (or the word plan's swap choice), far choice = another pattern.
Run:  python3 -I tools/studio-tests/w5l2_list.py [--ts OUT.ts] [--words OUT.txt]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
SWAP = {'herb': 'perm'}

# word: ([near, far], Spanish, English meaning)
REAL = {
 'her': (['har', 'hen'], 'su o ella', 'Belonging to a girl or woman.'),
 'per': (['par', 'pen'], 'por o cada', 'For each one.'),
 'term': (['tarm', 'team'], 'término o periodo', 'A word for something, or a length of time.'),
 'serve': (['sarve', 'save'], 'servir', 'To give food or help to someone.'),
 'nerve': (['narve', 'nave'], 'nervio o valor', 'A thread in the body that carries feeling, or courage.'),
 'verse': (['berse', 'varse'], 'verso o estrofa', 'A part of a song or poem.'),
 'clerk': (['clark', 'click'], 'empleado o dependiente', 'A person who works at a desk or a store counter.'),
 'stern': (['starn', 'stain'], 'severo', 'Very serious and strict.'),
 'perm': (['parm', 'pim'], 'permanente (de pelo)', 'A treatment that makes hair curly for a long time.'),
 'herd': (['hard', 'head'], 'manada o rebaño', 'A large group of animals.'),
 'verb': (['berb', 'varb'], 'verbo', 'A word that shows action.'),
 'fern': (['farn', 'fan'], 'helecho', 'A green plant with long leaves and no flowers.'),
 'perch': (['persh', 'porch'], 'posarse o percha', 'To sit up high like a bird.'),
 'germ': (['jarm', 'gem'], 'germen o microbio', 'A tiny living thing that can make you sick.'),
 'perk': (['park', 'peck'], 'beneficio o ventaja', 'A nice extra thing you get.'),
 'merge': (['marge', 'mage'], 'unir o fusionar', 'To join into one.'),
 'swerve': (['swarve', 'sweep'], 'desviarse', 'To turn fast to one side.'),
 'first': (['forst', 'fist'], 'primero', 'Before all the others.'),
 'girl': (['garl', 'gill'], 'niña o muchacha', 'A young female person.'),
 'third': (['thard', 'thud'], 'tercero', 'Number three in line.'),
 'sir': (['sar', 'sit'], 'señor', 'A polite word for a man.'),
 'firm': (['form', 'fin'], 'firme', 'Solid and steady, or not changing your mind.'),
 'birth': (['virth', 'barth'], 'nacimiento', 'The start of a life.'),
 'bird': (['vird', 'bard'], 'pájaro o ave', 'An animal with feathers and wings.'),
 'shirt': (['chirt', 'short'], 'camisa', 'A top with sleeves that you wear.'),
 'dirt': (['dart', 'dit'], 'tierra o suciedad', 'Loose soil or mud.'),
 'skirt': (['skort', 'skit'], 'falda', 'Clothing that hangs from the waist.'),
 'stir': (['star', 'stem'], 'revolver o agitar', 'To mix something around with a spoon or stick.'),
 'thirst': (['thorst', 'thist'], 'sed', 'The need to drink.'),
 'birch': (['virch', 'borch'], 'abedul', 'A tree with thin white bark.'),
 'swirl': (['swarl', 'swill'], 'remolino o girar', 'To move in circles.'),
 'smirk': (['smark', 'smick'], 'sonrisa burlona', 'A smug little smile.'),
 'chirp': (['shirp', 'charp'], 'piar o chirrido', 'A short high sound that a bird makes.'),
 'twirl': (['twarl', 'twill'], 'dar vueltas', 'To spin around.'),
 'whirl': (['wharl', 'whip'], 'girar rápido', 'To spin fast.'),
 'squirm': (['squarm', 'squim'], 'retorcerse', 'To wiggle and twist.'),
 'turn': (['torn', 'tan'], 'girar o turno', 'To move around, or your time to go.'),
 'church': (['shursh', 'charch'], 'iglesia', 'A building where people worship.'),
 'hurt': (['hart', 'hut'], 'lastimar o doler', 'To cause pain.'),
 'burn': (['barn', 'bun'], 'quemar', 'To be on fire, or to harm with heat.'),
 'nurse': (['norse', 'nuse'], 'enfermera o enfermero', 'A person who cares for people who are sick or hurt.'),
 'burst': (['barst', 'best'], 'estallar o ráfaga', 'To break open suddenly.'),
 'curve': (['carve', 'cave'], 'curva', 'A line that bends.'),
 'urge': (['arge', 'age'], 'impulso o animar', 'A strong wish to do something.'),
 'burnt': (['barnt', 'bunt'], 'quemado', 'Harmed by fire or heat.'),
 'fur': (['far', 'fun'], 'pelaje o piel', 'The soft hair on an animal.'),
 'purse': (['parse', 'pulse'], 'bolso o cartera', 'A bag for money and small things.'),
 'surf': (['sarf', 'sum'], 'surfear u olas', 'To ride waves, or the foam of the waves.'),
 'curb': (['carb', 'cub'], 'bordillo o frenar', 'The edge of a street, or to hold back.'),
 'turf': (['tarf', 'tub'], 'césped o territorio', 'Grass and soil, or your own area.'),
 'blur': (['blar', 'blue'], 'borrón o mancha', 'Something you can not see clearly.'),
 'curl': (['carl', 'cull'], 'rizo o enroscar', 'A round bend in hair, or to roll up.'),
 'spur': (['spar', 'spun'], 'espuela o impulsar', 'A sharp tool on a boot, or to push someone to act.'),
 'churn': (['charn', 'chin'], 'agitar o revolver', 'To stir or shake with force.'),
 'lurk': (['lark', 'luck'], 'acechar', 'To hide and wait.'),
 'hurl': (['harl', 'hull'], 'lanzar con fuerza', 'To throw very hard.'),
 'surge': (['sarge', 'sage'], 'oleada', 'A sudden strong rush.'),
 'curt': (['cart', 'cut'], 'cortante o seco', 'Short and a little rude in speech.'),
}
RUNES = {
 'sherb': ['sharb', 'sheb'], 'grirn': ['grarn', 'grin'], 'blurp': ['blarp', 'blup'], 'rerth': ['rarth', 'reth'],
 'smirb': ['smarb', 'smib'], 'jurn': ['jarn', 'jun'], 'plerk': ['plark', 'pleck'], 'virf': ['varf', 'vif'],
 'drurt': ['drart', 'drut'], 'sterd': ['stard', 'sted'], 'pirth': ['parth', 'pith'], 'turch': ['tarch', 'tuch'],
 'frerf': ['frarf', 'fref'], 'flirb': ['flarb', 'flib'], 'rurd': ['rard', 'rud'], 'flerth': ['flarth', 'fleth'],
 'blirt': ['blart', 'blit'], 'crurch': ['crarch', 'cruch'], 'sherl': ['sharl', 'shell'], 'grirp': ['grarp', 'grip'],
 'grurth': ['grarth', 'gruth'], 'trert': ['trart', 'tret'],
}
# Same-sound spellings Chrome's backup transcript may write. Azure is the main checker.
SAY_ALSO = {'per': ['purr'], 'herd': ['heard'], 'fur': ['fir'], 'turn': ['tern'], 'surf': ['serf'], 'curt': ['kurt'],
            'birth': ['berth'], 'burn': ['bern'], 'her': ['herr']}

def sound_key(w):
    for p in ('ear', 'er', 'ir', 'ur'): w = w.replace(p, '3')
    return w

def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w5-l2'][0]
    real, runes = [], []
    for pe in me['realWords']:
        w = SWAP.get(pe['w'], pe['w'])
        tiles = list(pe['tiles'])
        if w == 'perm': tiles = ['p', 'er', 'm']
        opts, es, _ = REAL[w]
        e = dict(w=w, kind='real', pattern=pe['pattern'], tiles=tiles, targetTileIdx=pe['targetTileIdx'], options=opts, es=es)
        if pe.get('cognate') and w != 'perm': e['cognate'] = True
        if w in SAY_ALSO: e['sayAlso'] = SAY_ALSO[w]
        e['vowelSound'] = 'er'
        assert ''.join(tiles) == w and tiles[e['targetTileIdx']] == e['pattern'], w
        real.append(e)
    for pe in me['runes']:
        runes.append(dict(w=pe['w'], kind='rune', pattern=pe['pattern'], tiles=pe['tiles'], targetTileIdx=pe['targetTileIdx'],
                          options=RUNES[pe['w']], azureRef=pe['w'], vowelSound='er'))
    assert sorted(x['w'] for x in real) == sorted(REAL), 'REAL and the plan differ'
    assert sorted(x['w'] for x in runes) == sorted(RUNES)
    pool = {e['w'] for e in real + runes}
    for e in real + runes:
        for o in e['options']:
            assert o != e['w'] and o not in RUNES, (e['w'], o)
            # A choice may keep the spelling (the b/v and sh/ch swaps), but may never sound like the target.
            assert sound_key(o) != sound_key(e['w']), ('sounds like the target', e['w'], o)
        assert len(set(e['options'])) == 2
        if e['kind'] == 'rune': assert not any(o in pool for o in e['options']), e['w']
    return real, runes, me

def q(s): return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"

def ts(real, runes):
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
    return '\n'.join(['export const W5_L2_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W5_L2_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])

def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(es), q(en)) for w, (_, es, en) in REAL.items())

if __name__ == '__main__':
    real, runes, me = rows()
    if '--ts' in sys.argv:
        open(sys.argv[sys.argv.index('--ts') + 1], 'w').write(
            '// Written by tools/studio-tests/w5l2_list.py --ts. Copy exactly; do not retype, reorder or fix any row.\n' + ts(real, runes))
    if '--words' in sys.argv:
        ws = sorted({w for e in real + runes for w in [e['w'], *e['options']]})
        open(sys.argv[sys.argv.index('--words') + 1], 'w').write(' '.join(ws))
    print(len(real), 'words,', len(runes), 'runes ok')
