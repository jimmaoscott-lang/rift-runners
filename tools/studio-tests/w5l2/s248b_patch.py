# S-248 (Claude, Dec 15, W5-L2 stage 2): the Lava Drake and the Spark Mite (code id cinderswarm). Intel in English and
# Spanish, Lab Intel lists, banked sprites. No level lists them yet (S-251 adds the waves).
# Usage: python3 -I s248b_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'magmaslug'
  | 'ashimp';

export interface CreatureDef {""", """  | 'magmaslug'
  | 'ashimp'
  | 'lavadrake'
  | 'cinderswarm';

export interface CreatureDef {""")
rep(L, """    flying: true,
    fireResist: 1,
  },
};
""", """    flying: true,
    fireResist: 1,
  },
  // S-248: World 5 Level 2 creatures, the planned numbers (Power Plan, locked Dec 9; the Spark Mite's name is Mr.
  // Scott's, Dec 15; its id stays cinderswarm). Do not change without Claude. The Lava Drake flies, has thick plates
  // (armor) and resists fire (fire does 40%). The Spark Mite is small, quick, fireproof and comes by the dozen.
  lavadrake: {
    id: 'lavadrake',
    name: 'Lava Drake',
    hp: 320,
    speed: 1.3,
    anchor: 3,
    shards: 9,
    hit: 18,
    size: 1.2,
    flying: true,
    armor: 0.45,
    fireResist: 0.6,
  },
  cinderswarm: {
    id: 'cinderswarm',
    name: 'Spark Mite',
    hp: 60,
    speed: 2.2,
    anchor: 1,
    shards: 1,
    hit: 10,
    size: 1.0,
    fireResist: 1,
  },
};
""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """        : cr.type === 'cinderimp' || cr.type === 'ashimp'
        ? 64
        : cr.type === 'magmaslug'
        ? 100""", """        : cr.type === 'cinderimp' || cr.type === 'ashimp'
        ? 64
        : cr.type === 'cinderswarm'
        ? 50
        : cr.type === 'lavadrake'
        ? 108
        : cr.type === 'magmaslug'
        ? 100""")

P = 'src/game/sprites.ts'
rep(P, """  | 'magmaslug'
  | 'ashimp'
""", """  | 'magmaslug'
  | 'ashimp'
  | 'lavadrake'
  | 'cinderswarm'
""")
rep(P, """  ashimp: '/src/assets/images/sprite_ash_imp_1797305663455.jpg',
""", """  ashimp: '/src/assets/images/sprite_ash_imp_1797305663455.jpg',
  lavadrake: '/src/assets/images/sprite_lava_drake_1797364416877.jpg',
  cinderswarm: '/src/assets/images/sprite_spark_mite_1797365397994.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  ashimp: ['flak', 'harpoon', 'tesla'],
};""", """  ashimp: ['flak', 'harpoon', 'tesla'],
  lavadrake: ['rocket', 'harpoon', 'laser'],
  cinderswarm: ['rocket', 'tesla', 'fog'],
};""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'Las llamas no le hacen daño. Usa Flak, un Harpoon o una Tesla.',
  },
};""", """    esBeats: 'Las llamas no le hacen daño. Usa Flak, un Harpoon o una Tesla.',
  },
  // S-248 (Claude, W5-L2 brief). New Spanish lines for the Spanish teacher review.
  lavadrake: {
    id: 'lavadrake',
    does: 'A drake with plates of cooled lava. It flies, and its thick plates turn aside weak shots.',
    beats: 'Flame does less harm to it. Use a Rocket or a Harpoon.',
    esDoes: 'Un dragón con placas de lava fría. Vuela, y sus placas gruesas desvían los disparos débiles.',
    esBeats: 'Las llamas le hacen menos daño. Usa un Rocket o un Harpoon.',
  },
  cinderswarm: {
    id: 'cinderswarm',
    does: 'Small bugs of hot cinder that rush in by the dozen. Flame can not harm them.',
    beats: 'Hit the whole pack at once.',
    esDoes: 'Pequeños bichos de ceniza caliente que llegan por docenas. Las llamas no les hacen daño.',
    esBeats: 'Golpea a todo el grupo a la vez.',
  },
};""")
print('S-248 applied')
