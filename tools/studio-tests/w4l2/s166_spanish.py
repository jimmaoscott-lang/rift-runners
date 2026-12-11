# S-166 Spanish part: rule tips, 59 glosses (Spanish from the word rows, English meanings), 3 caption lines.
# Usage: python3 -I s166_spanish.py ROOT   (after s166_patch.py)
import os, sys, json
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import w4l2_list as W

EN = {
    'right': 'Correct, or the side opposite the left.', 'high': 'Far above the ground.',
    'might': 'May possibly, or great strength.', 'night': 'The dark time between evening and morning.',
    'light': 'What lets you see, from the sun or a lamp.', 'fight': 'To battle or struggle against someone.',
    'flight': 'A trip through the air.', 'bright': 'Full of light, or shining strongly.',
    'tight': 'Held firmly, with no room to move.', 'sight': 'The power to see, or something you see.',
    'slight': 'Small or not much.', 'sigh': 'To breathe out long and loud when tired or sad.',
    'fright': 'A sudden feeling of fear.', 'road': 'A wide path for cars and people to travel on.',
    'goal': 'Something you work to reach, or a score in a game.', 'coach': 'A person who trains a team.',
    'coast': 'The land along the edge of the sea.', 'boat': 'A small ship that floats on water.',
    'load': 'Something heavy to carry, or to fill with things.', 'coal': 'A black rock that burns to make heat.',
    'coat': 'A warm piece of clothing you wear over other clothes.',
    'throat': 'The front of the neck, and the tube inside it.', 'oak': 'A large, strong tree with acorns.',
    'soap': 'Something you wash with that makes bubbles.', 'goat': 'A farm animal with horns and a short beard.',
    'toast': 'Bread browned by heat.', 'float': 'To stay on top of water or drift in the air.',
    'roast': 'To cook food in an oven or over a fire.', 'show': 'To let someone see something.',
    'low': 'Close to the ground, or not high.', 'grow': 'To get bigger.',
    'slow': 'Not fast; taking a long time.', 'throw': 'To send something through the air with your hand.',
    'snow': 'Soft white ice that falls from the sky in cold weather.', 'bowl': 'A round, deep dish.',
    'own': 'To have something that belongs to you.', 'how': 'In what way.', 'now': 'At this moment.',
    'down': 'Toward a lower place.', 'town': 'A place where people live, smaller than a city.',
    'brown': 'The color of dirt or wood.', 'crown': 'A ring of gold a king or queen wears on the head.',
    'crowd': 'A large group of people close together.', 'out': 'Away from the inside.',
    'house': 'A building where people live.', 'found': 'Saw or got something you were looking for.',
    'south': 'The direction to your right when you face the sunrise.', 'ground': 'The surface of the earth.',
    'sound': 'Something you hear.', 'round': 'Shaped like a circle or a ball.',
    'mouth': 'The part of the face you eat and speak with.', 'proud': 'Happy about something you did well.',
    'count': 'To say numbers in order, or to find how many.', 'loud': 'Making a big sound.',
    'cloud': 'A white or gray shape of water drops floating in the sky.',
    'mouse': 'A small animal with a long tail.', 'shout': 'To call out in a very loud voice.',
    'scout': 'Someone sent ahead to look around.', 'sprout': 'A new plant just starting to grow.',
}

def rep(path, old, new):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == 1, (path, s.count(old), old[:80])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

E = 'src/data/ellSpanish.ts'
rep(E, """    bridgeEs: 'En español "ay" suena como en "hay". En inglés suena "ei", como en "day" y "play".',
  },
""", """    bridgeEs: 'En español "ay" suena como en "hay". En inglés suena "ei", como en "day" y "play".',
  },
  // S-166 (Claude, Dec 11): igh, oa, ow, ou. New lines for the Spanish teacher review.
  igh: {
    labelEs: 'Equipo de letras "igh"',
    tipEs: 'Las letras "igh" juntas suenan "ai", el nombre de la letra "i" en inglés. La "g" y la "h" no suenan.',
    bridgeEs: 'Suena como "ai" en "baile": "night" suena "nait".',
  },
  oa: {
    labelEs: 'Equipo de vocales "oa"',
    tipEs: 'Las letras "oa" juntas suenan "ou", el nombre de la letra "o" en inglés. No se oye la "a".',
    bridgeEs: 'En español "oa" tiene dos sonidos, como en "boa". En inglés es un solo sonido: "boat" suena "bout".',
  },
  ow: {
    labelEs: 'Equipo "ow" (dos sonidos)',
    tipEs: 'Las letras "ow" pueden sonar "ou", como en "snow", o "au", como en "cow". Prueba un sonido. Si no es una palabra que conoces, prueba el otro.',
    bridgeEs: 'El sonido "au" ya lo tienes en español, como en "causa" y "auto": "down" suena "daun".',
  },
  ou: {
    labelEs: 'Equipo de vocales "ou"',
    tipEs: 'Las letras "ou" juntas casi siempre suenan "au", como en "out".',
    bridgeEs: 'Es el sonido "au" de "causa" y "auto". "Loud" suena "laud", no "lud".',
  },
""")
rows = []
for (w, p, t, i, o, es, fl) in W.REAL:
    g = "  %s: { es: %s, enDef: %s%s }," % (w, json.dumps(es, ensure_ascii=False).replace('"', "'"),
                                          json.dumps(EN[w], ensure_ascii=False).replace('"', "'"),
                                          ", cognate: true" if 'c' in fl.split() else "")
    rows.append(g)
assert len(rows) == 59 and all("'" not in EN[w] for w in EN)
rep(E, """  ray: { es: 'rayo', enDef: 'A thin line of light.' },
};""", """  ray: { es: 'rayo', enDef: 'A thin line of light.' },
  // S-166: World 4 Level 2, The Mirror Shoals (Claude, Dec 11).
""" + "\n".join(rows) + """
};""")
rep(E, """  'w4-l01-def-v1-1': [
    'Las criaturas del rift tomaron la costa. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w4-l01-def-v1-1': [
    'Las criaturas del rift tomaron la costa. Reagrúpate e inténtalo de nuevo.',
  ],
  'w4-l02-open-v1-1': [
    'Los Bajíos Espejo. Lee cada equipo de i larga, o larga y ow para defender la torre de la marea.',
  ],
  'w4-l02-vic-v1-1': [
    'Los Bajíos Espejo están sellados. La marea está cambiando.',
  ],
  'w4-l02-def-v1-1': [
    'Las criaturas del rift tomaron los bajíos. Reagrúpate e inténtalo de nuevo.',
  ],
""")
print('spanish patched')
