"""W5-L4 Charger Ridge word list (Claude, Dec 17, stage 2, prompt S-266). Locks air, are, ear (near) and eer.
Pool from docs/word-plan.json (level w5-l4), minus "rear" (teen classroom, BRIEF-W5-L4 section 6). Tap choices follow
docs/DESIGN.md section 25: a choice never sounds like its word (never the other spelling of the same sound, never a
homophone). The near choice swaps one sound for the other in the same frame (chair and cheer); the far choice uses
another known pattern (ar). Ten words use the word plan's Spanish swap choices (sh/ch and b/v) instead.
The tap check partner (the word that shows the other sound) is PARTNER; it is the near choice except for the plan's
swap words.
Review words (ar, or, er, ir, ur, ore, oar, w rule) keep the rows earlier levels already use.
Run:  python3 -I tools/studio-tests/w5l4_list.py [--ts OUT.ts] [--words OUT.txt] [--gloss OUT.ts] [--partners OUT.ts]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))

# word: ([near, far], Spanish, English meaning, sayAlso, partner)
NEW = {
 'air': (['ear', 'or'], 'aire', 'The gas all around us that we breathe.', ['heir'], 'ear'),
 'hair': (['hear', 'her'], 'pelo o cabello', 'The soft thin strands that grow on your head.', ['hare'], 'hear'),
 'fair': (['fear', 'fur'], 'justo o feria', 'Right and equal for all, or a fun event with games.', ['fare'], 'fear'),
 'pair': (['peer', 'par'], 'par', 'Two things that go together.', ['pare', 'pear'], 'peer'),
 'chair': (['shair', 'chur'], 'silla', 'A seat for one person.', [], 'cheer'),
 'stair': (['steer', 'star'], 'escalón', 'One step in a set of steps.', ['stare'], 'steer'),
 'flair': (['fleer', 'flur'], 'talento o estilo', 'A natural skill, or a stylish way of doing something.', ['flare'], 'fleer'),
 'lair': (['lear', 'lur'], 'guarida', 'The den of a wild animal.', [], 'lear'),
 'care': (['keer', 'car'], 'cuidado o cuidar', 'To look after, or to mind.', [], 'keer'),
 'share': (['chare', 'shore'], 'compartir', 'To give some to another person.', [], 'sheer'),
 'rare': (['reer', 'rar'], 'raro o poco común', 'Not often found.', [], 'reer'),
 'square': (['squeer', 'squar'], 'cuadrado', 'A shape with four equal sides.', [], 'squeer'),
 'dare': (['dear', 'dar'], 'atreverse', 'To be brave enough to try.', [], 'dear'),
 'spare': (['spear', 'spar'], 'de repuesto o perdonar', 'Extra, or to let someone go unharmed.', [], 'spear'),
 'bare': (['vare', 'bore'], 'desnudo o vacío', 'Not covered.', ['bear'], 'bier'),
 'scare': (['sceer', 'scar'], 'asustar', 'To make someone afraid.', [], 'sceer'),
 'stare': (['steer', 'star'], 'mirar fijamente', 'To look at something for a long time.', ['stair'], 'steer'),
 'flare': (['fleer', 'flur'], 'llamarada', 'A bright flame or light that burns for a short time.', ['flair'], 'fleer'),
 'glare': (['gleer', 'glar'], 'mirada de enojo o brillo fuerte', 'A hard, angry look, or very bright light.', [], 'gleer'),
 'snare': (['sneer', 'snar'], 'trampa', 'A trap for catching an animal.', [], 'sneer'),
 'hare': (['hear', 'her'], 'liebre', 'An animal like a big rabbit with long ears.', ['hair'], 'hear'),
 'mare': (['meer', 'mar'], 'yegua', 'A grown female horse.', [], 'meer'),
 'fare': (['fear', 'far'], 'tarifa', 'The money you pay to ride a bus or train.', ['fair'], 'fear'),
 'year': (['yair', 'yur'], 'año', 'Twelve months.', [], 'yair'),
 'near': (['nare', 'nur'], 'cerca', 'Not far away.', [], 'nare'),
 'clear': (['clair', 'clar'], 'claro', 'Easy to see through or to understand.', [], 'clair'),
 'fear': (['fair', 'far'], 'miedo', 'The feeling you get when you are afraid.', [], 'fair'),
 'dear': (['dare', 'dar'], 'querido', 'Loved, or a kind way to start a letter.', ['deer'], 'dare'),
 'ear': (['air', 'or'], 'oreja u oído', 'The part of the body used for hearing.', [], 'air'),
 'gear': (['gare', 'gar'], 'equipo', 'The tools and things you need for a job or a sport.', [], 'gare'),
 'spear': (['spare', 'spar'], 'lanza', 'A long pole with a sharp point.', [], 'spare'),
 'smear': (['smair', 'smar'], 'manchar o untar', 'To spread something sticky across a surface.', [], 'smair'),
 'beard': (['veard', 'bard'], 'barba', 'The hair that grows on a chin and cheeks.', [], 'baird'),
 'shear': (['chear', 'shor'], 'esquilar', 'To cut off wool or hair with big scissors.', ['sheer'], 'share'),
 'peer': (['pair', 'per'], 'compañero o mirar de cerca', 'A person your age, or to look hard at something.', ['pier'], 'pair'),
 'deer': (['dare', 'dar'], 'venado o ciervo', 'A wild animal with four legs. A male has antlers.', ['dear'], 'dare'),
 'cheer': (['sheer', 'char'], 'vitorear o ánimo', 'To shout with joy.', [], 'chair'),
 'steer': (['stair', 'star'], 'dirigir o guiar', 'To guide where something goes.', [], 'stair'),
 'sheer': (['cheer', 'shor'], 'total o muy fino', 'Very steep, or so thin you can see through it.', ['shear'], 'share'),
 'veer': (['vair', 'var'], 'desviarse', 'To turn suddenly to one side.', [], 'vair'),
 'sneer': (['snare', 'snar'], 'burlarse', 'To make a face that shows you think something is bad.', [], 'snare'),
}
# Review words: rows as earlier levels use them (es, options, sayAlso). burn uses the word plan's b/v swap choices.
REVIEW = {
 'farm': (['form', 'furm'], 'granja', []),
 'storm': (['starm', 'sturm'], 'tormenta', []),
 'bird': (['vird', 'bard'], 'pájaro o ave', []),
 'burn': (['vurn', 'barn'], 'quemar', ['bern']),
 'more': (['mar', 'mow'], 'más', []),
 'board': (['voard', 'burd'], 'tabla', ['bored']),
 'star': (['stor', 'stur'], 'estrella', []),
 'shirt': (['chirt', 'short'], 'camisa', []),
 'church': (['shursh', 'charch'], 'iglesia', []),
 'shore': (['chore', 'shire'], 'orilla', []),
 'warm': (['farm', 'wim'], 'tibio', []),
 'north': (['narth', 'nurth'], 'norte', []),
 'turn': (['torn', 'tan'], 'girar o turno', ['tern']),
 'first': (['forst', 'fist'], 'primero', []),
 'dark': (['durk', 'dack'], 'oscuro', []),
 'roar': (['rar', 'row'], 'rugido o rugir', []),
 'score': (['scar', 'scone'], 'puntos o anotar', []),
}
SOUND = {'air': 'air', 'are': 'air', 'ear': 'ear', 'eer': 'ear'}
REVIEW_SOUND = {'ar': 'ar', 'or': 'or', 'ir': 'er', 'ur': 'er', 'ore': 'or', 'oar': 'or', 'w_rule': 'or'}
COGNATE = {'air', 'pair', 'rare'}
NORTH_COGNATE = {'north'}
LEAVES = {'rear'}

REAL_POOL = set()

def rune_opts(pattern, tiles, t):
    a, z = ''.join(tiles[:t]), ''.join(tiles[t + 1:])
    near = 'eer' if pattern in ('air', 'are') else 'air'
    far = a + 'ar' + z
    if far in REAL_POOL: far = a + 'ur' + z  # fairm: farm is a real word, so furm
    return [a + near + z, far]

def rows():
    d = json.load(open(os.path.join(ROOT, 'docs', 'word-plan.json'), encoding='utf-8'))
    me = [l for l in d['levels'] if l['id'] == 'w5-l4'][0]
    real, runes = [], []
    REAL_POOL.update(x['w'] for x in me['realWords'])
    for pe in me['realWords']:
        w, tiles, t, pat = pe['w'], pe['tiles'], pe['targetTileIdx'], pe['pattern']
        if w in LEAVES: continue
        if w in NEW:
            opts, es, _, say, _p = NEW[w]
            vs = SOUND[pat]
        else:
            opts, es, say = REVIEW[w]
            vs = 'or' if pat == 'w_rule' else REVIEW_SOUND[pat]
        e = dict(w=w, kind='real', pattern=pat, tiles=tiles, targetTileIdx=t, options=opts, es=es)
        if w in COGNATE or w in NORTH_COGNATE: e['cognate'] = True
        if say: e['sayAlso'] = say
        e['vowelSound'] = vs
        assert ''.join(tiles) == w, w
        real.append(e)
    for pe in me['runes']:
        pat = pe['pattern']
        runes.append(dict(w=pe['w'], kind='rune', pattern=pat, tiles=pe['tiles'], targetTileIdx=pe['targetTileIdx'],
                          options=rune_opts(pat, pe['tiles'], pe['targetTileIdx']), azureRef=pe['w'], vowelSound=SOUND[pat]))
    pool = {e['w'] for e in real + runes}
    for e in real + runes:
        for o in e['options']:
            assert o != e['w'], e['w']
            if e['kind'] == 'rune': assert o not in pool, (e['w'], o)
        assert len(set(e['options'])) == 2, e['w']
    assert len(real) == 58 and len(runes) == 24, (len(real), len(runes))
    # every swap set in the plan is what the rows show
    for s in me['swapSets']:
        e = [x for x in real if x['w'] == s['w']][0]
        assert e['options'] == s['options'], (s['w'], e['options'], s['options'])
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
    return '\n'.join(['export const W5_L4_REAL_WORDS: WordEntry[] = ['] + [row(e) for e in real] + ['];', '',
                      'export const W5_L4_RUNES: WordEntry[] = ['] + [row(e) for e in runes] + ['];', ''])

def gloss():
    return '\n'.join('  %s: { es: %s, enDef: %s },' % (w, q(v[1]), q(v[2])) for w, v in NEW.items())

def partners():
    return '\n'.join("  %s: %s," % (w, q(v[4])) for w, v in NEW.items() if w != 'rear')

if __name__ == '__main__':
    real, runes = rows()
    def out(flag, text):
        if flag in sys.argv: open(sys.argv[sys.argv.index(flag) + 1], 'w').write(text)
    out('--ts', '// Written by tools/studio-tests/w5l4_list.py --ts. Copy exactly; do not retype, reorder or fix any row.\n' + ts(real, runes))
    out('--words', ' '.join(sorted({w for e in real + runes for w in [e['w'], *e['options']]} | {v[4] for v in NEW.values()})))
    out('--gloss', gloss() + '\n')
    out('--partners', partners() + '\n')
    print(len(real), 'words,', len(runes), 'runes ok')
