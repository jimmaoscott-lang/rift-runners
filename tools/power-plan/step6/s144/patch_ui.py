import sys
root = sys.argv[1]
def patch(path, pairs):
    p = root + path; s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70]); s = s.replace(a, b)
    open(p, 'w').write(s)
patch('/src/game/sprites.ts', [
("  | 'lens'\n", "  | 'lens'\n  | 'flak'\n"),
("  | 'avalancheram'\n", "  | 'avalancheram'\n  | 'stormhawk'\n  | 'icegargoyle'\n"),
("  lens: '/src/assets/images/sprite_sentinel_lens_1796656766483.jpg',\n",
 "  lens: '/src/assets/images/sprite_sentinel_lens_1796656766483.jpg',\n  flak: '/src/assets/images/sprite_flak_cannon_1796658262190.jpg',\n"),
("  avalancheram: '/src/assets/images/sprite_avalanche_ram_1796657260204.jpg',\n",
 "  avalancheram: '/src/assets/images/sprite_avalanche_ram_1796657260204.jpg',\n  stormhawk: '/src/assets/images/sprite_storm_hawk_1796658353099.jpg',\n  icegargoyle: '/src/assets/images/sprite_ice_gargoyle_1796658468606.jpg',\n"),
])
patch('/src/balance/testPlans.ts', [("  lens: 'b',\n};\n", "  lens: 'b',\n  flak: 'b',\n};\n")])
patch('/src/data/intel.ts', [(
"""      'El ácido derrite su piel para que todas las torres le hagan daño completo. Una Rail Turret la atraviesa.',
  },
};
""", """      'El ácido derrite su piel para que todas las torres le hagan daño completo. Una Rail Turret la atraviesa.',
  },
  stormhawk: {
    id: 'stormhawk',
    does: 'Storm Hawks are fast fliers that come in big flocks. Towers that only hit the ground cannot touch them.',
    beats: 'One Flak Cannon burst can catch the whole flock. Tesla chains jump between them too.',
    esDoes:
      'Los Storm Hawks son voladores rápidos que llegan en bandadas grandes. Las torres que solo atacan por tierra no los pueden tocar.',
    esBeats:
      'Una sola ráfaga del Flak Cannon puede atrapar a toda la bandada. Las cadenas de la Tesla también saltan entre ellos.',
  },
  icegargoyle: {
    id: 'icegargoyle',
    does: 'The Ice Gargoyle is a slow stone flier with thick armor. Towers that only hit the ground cannot touch it.',
    beats: 'Seeker Flak and the Rail Turret punch through its armor. Acid cannot reach it in the air.',
    esDoes:
      'El Ice Gargoyle es un volador de piedra, lento y con armadura gruesa. Las torres que solo atacan por tierra no lo pueden tocar.',
    esBeats: 'El Seeker Flak y la Rail Turret atraviesan su armadura. El ácido no lo alcanza en el aire.',
  },
};
""")])
patch('/src/data/ellSpanish.ts', [(
"""        descEs: 'Disparos lentos y fuertes que van primero por las criaturas escondidas.',
      },
    },
  },
};
""", """        descEs: 'Disparos lentos y fuertes que van primero por las criaturas escondidas.',
      },
    },
  },
  flak: {
    nameEs: 'Cañón Antiaéreo',
    descEs: 'Solo aire. Ráfagas de metralla derriban a las criaturas voladoras.',
    spec: {
      a: {
        nameEs: 'Antiaéreo de Tormenta',
        descEs: 'Ráfagas más grandes sobre un cielo más amplio.',
      },
      b: {
        nameEs: 'Antiaéreo Rastreador',
        descEs: 'Un proyectil pesado que sigue a una sola criatura voladora.',
      },
    },
  },
};
""")])
patch('/src/components/BattleHUD.tsx', [
("  LevelConfig,\n  PatternKey,\n} from '../data/level1';", "  LevelConfig,\n  PatternKey,\n  specOpensLabel,\n} from '../data/level1';"),
("['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam'].includes", "['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam', 'flak'].includes"),
("""                  const sp = selectedDefCfg.spec[spKey];
                  const afford = snap.crystals >= sp.cost;""", """                  const sp = selectedDefCfg.spec[spKey];
                  // S-144 reward rule: a locked specialty shows "Opens in World 4" and cannot be picked (look: AI Studio may restyle).
                  const opens = specOpensLabel(level, snap.selectedDef!.type, spKey);
                  const afford = !opens && snap.crystals >= sp.cost;"""),
("""                        <span className="font-tabular text-amber-300">{sp.cost}</span>""",
 """                        <span className="font-tabular text-amber-300">{opens ?? sp.cost}</span>"""),
])
print('ok')
