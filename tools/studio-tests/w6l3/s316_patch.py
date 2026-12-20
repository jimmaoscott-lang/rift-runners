"""S-316 (Claude, Dec 20): Radar Tower, Cloud Ray and Storm Mech. Apply once to a scratch Studio copy with S-312 and
S-313. Usage: python3 -I s316_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'drone'\n  | 'sonic';", "  | 'drone'\n  | 'sonic'\n  | 'radar';")
rep(R, L, "  | 'jettrooper'\n  | 'riotmech';", "  | 'jettrooper'\n  | 'riotmech'\n  | 'cloudray'\n  | 'stormmech';")
rep(R, L, """        stats: { dps: 50, radius: 3.0, slow: 0.45, pullEvery: 2.6, pullStrength: 0.03, hitsAir: true, armorShred: 3 },
      },
    },
  },
};
""", """        stats: { dps: 50, radius: 3.0, slow: 0.45, pullEvery: 2.6, pullStrength: 0.03, hitsAir: true, armorShred: 3 },
      },
    },
  },
  // S-316: Radar Tower (World 6 Level 3). It fires like the Archer Tower (one plain shot, ground and air) and has the
  // Sentinel Lens's seeing ring (detects): while a hidden creature is inside its ring, every tower can aim at it. Its
  // ring is big (reach 11 against the Lens's 8). A helper by design: it does little damage of its own. Both
  // specialties open with the tower. The planned numbers (Power Plan, locked Dec 9); the Balance Lab reads the same
  // behavior and damage type. Do not change without Claude.
  radar: {
    id: 'radar',
    name: 'Radar Tower',
    shortName: 'Radar',
    desc: 'Set it by the road. If a ray is in the ring, you can see it and hit it. The radar can hit, too.',
    kind: 'tower',
    cost: 120,
    up: [80, 120],
    behavior: 'archer',
    damageType: 'physical',
    detects: true,
    levels: [
      { dmg: 9, range: 11.0, rate: 1.0 },
      { dmg: 12.96, range: 11.0, rate: 1.0 },
      { dmg: 18, range: 11.0, rate: 1.0 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Wide Radar',
        desc: 'A wide ring. It can see far.',
        cost: 180,
        stats: { dmg: 18, range: 14.0, rate: 1.0 },
      },
      b: {
        id: 'b',
        name: 'Target Lock',
        desc: 'A hard hit on a single target.',
        cost: 180,
        stats: { dmg: 60, range: 12.0, rate: 0.9 },
      },
    },
  },
};
""")
rep(R, L, "  'drone',\n  'sonic',\n];", "  'drone',\n  'sonic',\n  'radar',\n];")
rep(R, L, """    armor: 0.4,
    shielded: true,
  },
};""", """    armor: 0.4,
    shielded: true,
  },
  // S-316: World 6 Level 3 creatures, the planned numbers (Power Plan, locked Dec 9). The Cloud Ray flies and is hidden
  // (camo): towers can aim at it only inside a Radar Tower's or a Sentinel Lens's ring. It is plainly visible on Easy
  // (Mr. Scott, Dec 20), as the Pirate Wraith and the Smoke Phantom. The Storm Mech has a metal coat (35% off every hit)
  // and a zap does nothing to it (zapCannotHurt). Do not change without Claude.
  cloudray: {
    id: 'cloudray',
    name: 'Cloud Ray',
    hp: 240,
    speed: 1.5,
    anchor: 2,
    shards: 6,
    hit: 18,
    size: 1.0,
    flying: true,
    camo: true,
    camoEasyVisible: true,
  },
  stormmech: {
    id: 'stormmech',
    name: 'Storm Mech',
    hp: 480,
    speed: 1.0,
    anchor: 4,
    shards: 11,
    hit: 18,
    size: 1.2,
    armor: 0.35,
    electricResist: 1,
  },
};""")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, """      // S-290: the Drone Bay fires like the Archer Tower (two targets), with zap damage and its own shot look.
      if (def.type === 'archer' || def.type === 'lens' || def.type === 'drone') {""",
"""      // S-290: the Drone Bay fires like the Archer Tower (two targets), with zap damage and its own shot look.
      // S-316: the Radar Tower fires like the Archer Tower too (one plain shot, pale green); its ring is a Lens ring.
      if (def.type === 'archer' || def.type === 'lens' || def.type === 'drone' || def.type === 'radar') {""")
rep(R, E, """            const shotLook: ProjectileRuntime['look'] = def.type === 'drone'
              ? 'drone'
              : isLens""", """            const shotLook: ProjectileRuntime['look'] = def.type === 'drone'
              ? 'drone'
              : def.type === 'radar'
              ? undefined
              : isLens""")
rep(R, E, """            const shotColor = isLens
              ? def.spec === 'b'
                ? '#f59e0b'""", """            const shotColor = def.type === 'radar'
              ? def.spec === 'b'
                ? '#4ade80'
                : '#86efac'
              : isLens
              ? def.spec === 'b'
                ? '#f59e0b'""")
rep(R, E, """              damageType: p.sourceDef?.type === 'drone' ? 'electric' : 'arrow',
              // S-211: the Sentinel Lens shoots the same arrow; book its kills to the Lens. S-290: and the Drone Bay's.
              source: p.sourceDef?.type === 'lens' ? 'lens' : p.sourceDef?.type === 'drone' ? 'drone' : 'archer',""",
"""              // S-316: a Radar Tower's shot is plain damage (not an arrow), as in the Balance Lab.
              damageType: p.sourceDef?.type === 'drone' ? 'electric' : p.sourceDef?.type === 'radar' ? 'physical' : 'arrow',
              // S-211: the Sentinel Lens shoots the same arrow; book its kills to the Lens. S-290: and the Drone Bay's.
              // S-316: and the Radar Tower's.
              source: p.sourceDef?.type === 'lens' ? 'lens' : p.sourceDef?.type === 'drone' ? 'drone' : p.sourceDef?.type === 'radar' ? 'radar' : 'archer',""")
rep(R, E, """          this.buildSel === 'archer' || this.buildSel === 'lens'
            ? 106""", """          this.buildSel === 'archer' || this.buildSel === 'lens' || this.buildSel === 'radar'
            ? 106""")
rep(R, E, """      def.type === 'archer' || def.type === 'lens'
        ? 106""", """      def.type === 'archer' || def.type === 'lens' || def.type === 'radar'
        ? 106""")

H = 'src/components/BattleHUD.tsx'
rep(R, H, "'rocket', 'prism', 'plasma', 'drone'].includes(snap.selectedDef.type)", "'rocket', 'prism', 'plasma', 'drone', 'radar'].includes(snap.selectedDef.type)")

S = 'src/game/sprites.ts'
rep(R, S, "  | 'jettrooper'\n  | 'riotmech'\n", "  | 'jettrooper'\n  | 'riotmech'\n  | 'radar'\n  | 'cloudray'\n  | 'stormmech'\n")
rep(R, S, "  riotmech: '/src/assets/images/sprite_riot_mech_1797714983074.jpg',\n",
    "  riotmech: '/src/assets/images/sprite_riot_mech_1797714983074.jpg',\n"
    "  radar: '/src/assets/images/sprite_radar_tower_1797726016668.jpg', // S-316\n"
    "  cloudray: '/src/assets/images/sprite_cloud_ray_1797726443490.jpg',\n"
    "  stormmech: '/src/assets/images/sprite_storm_mech_1797726560912.jpg',\n")

T = 'src/balance/testPlans.ts'
rep(R, T, "  sonic: 'b',\n", "  sonic: 'b',\n  radar: 'a',\n")
rep(R, T, "  riotmech: ['tesla', 'plasma', 'rocket'],\n};",
    "  riotmech: ['tesla', 'plasma', 'rocket'],\n"
    "  // S-316: the Ray's card says a radar sees it and a big blast still harms it; the Storm Mech's says frost, a flame or a blast.\n"
    "  cloudray: ['radar', 'lens', 'rocket'],\n  stormmech: ['frost', 'flame', 'rocket'],\n};")

P = 'src/balance/planned/plannedLevels.ts'
rep(R, P, "t !== 'plasma' && t !== 'drone' && t !== 'sonic'\n);", "t !== 'plasma' && t !== 'drone' && t !== 'sonic' && t !== 'radar'\n);")

I = 'src/data/intel.ts'
rep(R, I, "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-316 (Claude, W6-L3 brief). New Spanish lines for the Spanish teacher review.
  cloudray: {
    id: 'cloudray',
    does: 'A robot that can fly and hide in a cloud. No one can aim at it until a radar can see it.',
    beats: 'A big blast can still harm it.',
    esDoes: 'Un robot que puede volar y esconderse en una nube. Nadie puede apuntarle hasta que un radar lo vea.',
    esBeats: 'Una gran explosión todavía puede dañarlo.',
  },
  stormmech: {
    id: 'stormmech',
    does: 'A robot tank with a metal coat. It can soak up a zap, so a zap will not harm it.',
    beats: 'Hit it with frost, a flame or a blast.',
    esDoes: 'Un tanque robot con una capa de metal. Absorbe las descargas, así que una descarga no le hace daño.',
    esBeats: 'Golpéalo con hielo, fuego o una explosión.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, """        descEs: 'Una onda aguda. Puede romper una capa de metal.',
      },
    },
  },
};""", """        descEs: 'Una onda aguda. Puede romper una capa de metal.',
      },
    },
  },
  // S-316 (Claude). New lines for the Spanish teacher review.
  radar: {
    nameEs: 'Torre de Radar',
    descEs: 'Ponla junto al camino. Si una raya está en el anillo, puedes verla y golpearla. El radar también golpea.',
    spec: {
      a: {
        nameEs: 'Radar Amplio',
        descEs: 'Un anillo grande. Puede ver lejos.',
      },
      b: {
        nameEs: 'Fijar Blanco',
        descEs: 'Un golpe fuerte a un solo blanco.',
      },
    },
  },
};""")
print('S-316 applied')
