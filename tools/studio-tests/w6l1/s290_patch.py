# S-290 (Claude, Dec 18): Drone Bay, Sky Glider and Hover Bot, plus the contact choice fix. Apply once to a scratch
# Studio copy that has S-287. Usage: python3 s290_patch.py ROOT
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'shocktrap'\n  | 'plasma';", "  | 'shocktrap'\n  | 'plasma'\n  | 'drone';")
rep(R, L, "  | 'ashtitan'\n  | 'fireelemental';", "  | 'ashtitan'\n  | 'fireelemental'\n  | 'skyglider'\n  | 'hoverbot';")
rep(R, L, """        stats: { dmg: 209.7, range: 11.0, rate: 0.4, splash: 2.2 },
      },
    },
  },
};
""", """        stats: { dmg: 209.7, range: 11.0, rate: 0.4, splash: 2.2 },
      },
    },
  },
  // S-290: Drone Bay (World 6 Level 1). Two drones fly out, each zaps one creature, ground or air, and flies back.
  // Zap damage (W6-L1 brief, Claude): a Hover Bot's shell does not halve it. It fires like the Archer Tower with two
  // targets (multi). The planned numbers (Power Plan, locked Dec 9). Drone Swarm opens in World 7. Do not change
  // without Claude.
  drone: {
    id: 'drone',
    name: 'Drone Bay',
    shortName: 'Drone',
    desc: 'It can send a drone a long way, out past the edge of the dock. The drone will zap a beast on the land or in the air.',
    kind: 'tower',
    cost: 170,
    up: [115, 170],
    behavior: 'archer',
    damageType: 'electric',
    levels: [
      { dmg: 10.9, range: 14.0, rate: 1.2, multi: 2 },
      { dmg: 15.6, range: 14.0, rate: 1.2, multi: 2 },
      { dmg: 21.7, range: 14.0, rate: 1.2, multi: 2 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Drone Swarm',
        desc: 'A swarm of drone help.',
        cost: 240,
        stats: { dmg: 20.5, range: 15.0, rate: 1.25, multi: 4 },
      },
      b: {
        id: 'b',
        name: 'Hunter Drones',
        desc: 'One big drone. It can hit hard.',
        cost: 240,
        stats: { dmg: 42.2, range: 15.0, rate: 1.1, multi: 1 },
      },
    },
  },
};
""")
rep(R, L, "  plasma: 'World 6',\n};", "  plasma: 'World 6',\n  drone: 'World 7',\n};")
rep(R, L, "  'shocktrap',\n  'plasma',\n];", "  'shocktrap',\n  'plasma',\n  'drone',\n];")
rep(R, L, """    fireResist: 0.5,
    noHold: true,
  },
};""", """    fireResist: 0.5,
    noHold: true,
  },
  // S-290: World 6 Level 1 creatures, the planned numbers (Power Plan, locked Dec 9). The Sky Glider flies fast. The
  // Hover Bot floats just above the road (a ground creature: traps and ground towers hit it) and has a shell that
  // halves every hit except zaps, beams of light and blasts (the S-255 shield rule). Do not change without Claude.
  skyglider: {
    id: 'skyglider',
    name: 'Sky Glider',
    hp: 160,
    speed: 2.2,
    anchor: 2,
    shards: 4,
    hit: 18,
    size: 1.0,
    flying: true,
  },
  hoverbot: {
    id: 'hoverbot',
    name: 'Hover Bot',
    hp: 300,
    speed: 1.3,
    anchor: 3,
    shards: 7,
    hit: 18,
    size: 1.2,
    shielded: true,
  },
};""")
# Test 134: S-287 gave contact the choice cintact, but S-289 recorded cantact (c before i says /s/, a second change).
rep(R, L, "options: ['cintact', 'condact']", "options: ['cantact', 'condact']")

E='src/game/CanvasBattleEngine.ts'
rep(R, E, "      if (def.type === 'archer' || def.type === 'lens') {\n        def.cd -= dt * rateBoost;",
          "      // S-290: the Drone Bay fires like the Archer Tower (two targets), with zap damage and its own shot look.\n      if (def.type === 'archer' || def.type === 'lens' || def.type === 'drone') {\n        def.cd -= dt * rateBoost;")
rep(R, E, """            const isLens = def.type === 'lens';
            const shotLook: ProjectileRuntime['look'] = isLens""", """            const isLens = def.type === 'lens';
            const shotLook: ProjectileRuntime['look'] = def.type === 'drone'
              ? 'drone'
              : isLens""")
rep(R, E, "    | 'archer_b'\n", "    | 'archer_b'\n    | 'drone'\n")
rep(R, E, """            this.damageCreature(p.target, p.dmg, {
              damageType: 'arrow',
              // S-211: the Sentinel Lens shoots the same arrow; book its kills to the Lens.
              source: p.sourceDef?.type === 'lens' ? 'lens' : 'archer',""", """            this.damageCreature(p.target, p.dmg, {
              // S-290: a drone's shot is a zap (it passes a Hover Bot's shell). The Balance Lab does the same.
              damageType: p.sourceDef?.type === 'drone' ? 'electric' : 'arrow',
              // S-211: the Sentinel Lens shoots the same arrow; book its kills to the Lens. S-290: and the Drone Bay's.
              source: p.sourceDef?.type === 'lens' ? 'lens' : p.sourceDef?.type === 'drone' ? 'drone' : 'archer',""")
rep(R, E, "            : this.buildSel === 'tesla' || this.buildSel === 'prism'\n",
          "            : this.buildSel === 'tesla' || this.buildSel === 'prism' || this.buildSel === 'drone'\n")
rep(R, E, "        : def.type === 'tesla' || def.type === 'prism'\n",
          "        : def.type === 'tesla' || def.type === 'prism' || def.type === 'drone'\n")

S='src/game/sprites.ts'
rep(R, S, "  | 'plasma'\n  | 'ashtitan'\n", "  | 'plasma'\n  | 'drone'\n  | 'skyglider'\n  | 'hoverbot'\n  | 'ashtitan'\n")
rep(R, S, "  plasma: '/src/assets/images/sprite_plasma_cannon_1797526724037.jpg', // S-279\n",
          "  plasma: '/src/assets/images/sprite_plasma_cannon_1797526724037.jpg', // S-279\n  drone: '/src/assets/images/sprite_drone_bay_1797556112105.jpg', // S-290\n  skyglider: '/src/assets/images/sprite_sky_glider_1797556244181.jpg',\n  hoverbot: '/src/assets/images/sprite_hover_bot_1797556363695.jpg',\n")

H='src/components/BattleHUD.tsx'
rep(R, H, "'cryo', 'rocket', 'prism', 'plasma'].includes(snap.selectedDef.type)", "'cryo', 'rocket', 'prism', 'plasma', 'drone'].includes(snap.selectedDef.type)")

T='src/balance/testPlans.ts'
rep(R, T, "  plasma: 'b',\n  shocktrap: 'a',", "  plasma: 'b',\n  drone: 'b',\n  shocktrap: 'a',")
rep(R, T, "'harpoon', 'prism', 'plasma'];", "'harpoon', 'prism', 'plasma', 'drone'];")
rep(R, T, "'rocket', 'prism', 'plasma', 'archer'];", "'rocket', 'prism', 'plasma', 'drone', 'archer'];")
rep(R, T, "  fireelemental: ['cryo', 'frost'],\n  ashtitan: [],\n};", "  fireelemental: ['cryo', 'frost'],\n  ashtitan: [],\n  // S-290: the Glider's card says a trap will not stop it; the Bot's card says a zap or a big blast passes its shell.\n  skyglider: [],\n  hoverbot: ['drone', 'tesla', 'plasma'],\n};")

P='src/balance/planned/plannedLevels.ts'
rep(R, P, "t !== 'prism' && t !== 'plasma'\n);", "t !== 'prism' && t !== 'plasma' && t !== 'drone'\n);")

I='src/data/intel.ts'
rep(R, I, "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-290 (Claude, W6-L1 brief). World 6 cards have no audio either. New Spanish lines for the Spanish teacher review.
  skyglider: {
    id: 'skyglider',
    does: 'A wing that can glide fast in the air. It is quick and thin. It will dive at the airport.',
    beats: 'A trap will not stop it.',
    esDoes: 'Un ala que planea rápido por el aire. Es veloz y delgada. Se lanza en picada hacia el aeropuerto.',
    esBeats: 'Una trampa no la detiene.',
  },
  hoverbot: {
    id: 'hoverbot',
    does: 'A bot with a hard shell. With the shell on, a hit will do less harm.',
    beats: 'A zap or a big blast will pass the shell.',
    esDoes: 'Un robot con un caparazón duro. Con el caparazón puesto, un golpe hace menos daño.',
    esBeats: 'Una descarga o una gran explosión atraviesa el caparazón.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")

ES='src/data/ellSpanish.ts'
rep(R, ES, """        nameEs: 'Núcleo Solar',
        descEs: 'Una explosión enorme. Puede herir mucho al señor de la forja.',
      },
    },
  },
""", """        nameEs: 'Núcleo Solar',
        descEs: 'Una explosión enorme. Puede herir mucho al señor de la forja.',
      },
    },
  },
  // S-290 (Claude). New lines for the Spanish teacher review.
  drone: {
    nameEs: 'Bahía de Drones',
    descEs: 'Puede enviar un dron muy lejos, más allá del borde del muelle. El dron da una descarga a una bestia en la tierra o en el aire.',
    spec: {
      a: {
        nameEs: 'Enjambre de Drones',
        descEs: 'Un enjambre de drones que ayudan.',
      },
      b: {
        nameEs: 'Drones Cazadores',
        descEs: 'Un dron grande. Puede golpear fuerte.',
      },
    },
  },
""")
print('S-290 applied')
