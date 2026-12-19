# S-306 (Claude, Dec 19): Sonic Cannon, Jet Trooper and Riot Mech. Apply once to a scratch Studio copy that has S-302
# and S-303. Usage: python3 s306_patch.py ROOT
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'w6l1'))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'plasma'\n  | 'drone';", "  | 'plasma'\n  | 'drone'\n  | 'sonic';")
rep(R, L, "  | 'skyglider'\n  | 'hoverbot';", "  | 'skyglider'\n  | 'hoverbot'\n  | 'jettrooper'\n  | 'riotmech';")
rep(R, L, """        stats: { dmg: 42.2, range: 15.0, rate: 1.1, multi: 1 },
      },
    },
  },
};
""", """        stats: { dmg: 42.2, range: 15.0, rate: 1.1, multi: 1 },
      },
    },
  },
  // S-306: Sonic Cannon (World 6 Level 2). A road defender like the Gravity Snare (behavior 'gravity'): it sits on the
  // road and works on everything inside its ring, ground and air. Every pullEvery seconds it knocks each creature in the
  // ring back pullStrength of its road (about 55 px), then that creature cannot be pushed again for 5.5 s; bosses are
  // pushed less. Plain damage (Claude, W6-L2 brief): a shell halves it and a metal coat cuts it. The Resonator takes the
  // metal coat and shell off for 3 s. Ember Hounds do not leap it. At most 2 on the field. Both specialties open with
  // the tower. The planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  sonic: {
    id: 'sonic',
    name: 'Sonic Cannon',
    shortName: 'Sonic',
    desc: 'Set it on the road. The blast will slow a robot and push it back up the road. It can reach up in the air, too.',
    kind: 'trail',
    cost: 160,
    up: [110, 160],
    behavior: 'gravity',
    damageType: 'physical',
    levels: [
      { dps: 15, radius: 3.0, slow: 0.5, pullEvery: 2.4, pullStrength: 0.03, hitsAir: true },
      { dps: 21.6, radius: 3.0, slow: 0.5, pullEvery: 2.4, pullStrength: 0.03, hitsAir: true },
      { dps: 30, radius: 3.0, slow: 0.5, pullEvery: 2.4, pullStrength: 0.03, hitsAir: true },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Shockwave',
        desc: 'A big blast. It can push hard and reach far.',
        cost: 230,
        stats: { dps: 34, radius: 3.6, slow: 0.5, pullEvery: 2.0, pullStrength: 0.035, hitsAir: true },
      },
      b: {
        id: 'b',
        name: 'Resonator',
        desc: 'A sharp blast. It can crack a metal coat.',
        cost: 230,
        stats: { dps: 50, radius: 3.0, slow: 0.45, pullEvery: 2.6, pullStrength: 0.03, hitsAir: true, armorShred: 3 },
      },
    },
  },
};
""")
rep(R, L, "  'plasma',\n  'drone',\n];", "  'plasma',\n  'drone',\n  'sonic',\n];")
rep(R, L, """    size: 1.2,
    shielded: true,
  },
};""", """    size: 1.2,
    shielded: true,
  },
  // S-306: World 6 Level 2 creatures, the planned numbers (Power Plan, locked Dec 9). The Jet Trooper flies fast with a
  // metal coat (25% off every hit). The Riot Mech is slow, with a metal coat (40% off) and the Hover Bot's shell (halves
  // every hit except zaps, beams of light and blasts). Do not change without Claude.
  jettrooper: {
    id: 'jettrooper',
    name: 'Jet Trooper',
    hp: 200,
    speed: 2.0,
    anchor: 2,
    shards: 5,
    hit: 18,
    size: 1.0,
    flying: true,
    armor: 0.25,
  },
  riotmech: {
    id: 'riotmech',
    name: 'Riot Mech',
    hp: 520,
    speed: 0.9,
    anchor: 4,
    shards: 12,
    hit: 18,
    size: 1.2,
    armor: 0.4,
    shielded: true,
  },
};""")

SIM = 'src/balance/sim.ts'
rep(R, SIM, "  // S-205: Net Boat, at most 2 (the game reads this list too).\n  net: 2,\n};",
    "  // S-205: Net Boat, at most 2 (the game reads this list too).\n  net: 2,\n  // S-306: Sonic Cannon, at most 2 (the game reads this list too).\n  sonic: 2,\n};")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, """      } else if (def.type === 'gravity') {
        const rangePx = (st.radius || 2.25) * this.RANGE_UNIT_PX;""", """      } else if (def.type === 'gravity' || def.type === 'sonic') {
        // S-306: the Sonic Cannon runs the Gravity Snare's code with its own numbers: plain damage (a shell halves it,
        // a metal coat cuts it), pale blue rings of sound, no tug line. The Balance Lab does the same.
        const isSonic = def.type === 'sonic';
        const rangePx = (st.radius || 2.25) * this.RANGE_UNIT_PX;""")
rep(R, E, """            this.damageCreature(cr, (st.dps || 9) * rateBoost * dt, {
              armorPierce: Boolean(st.armorPierce),
              damageType: 'gravity',
              isDot: true,
              source: def.type,
              sourceDef: def,
            });""", """            this.damageCreature(cr, (st.dps || 9) * rateBoost * dt, {
              armorPierce: Boolean(st.armorPierce),
              damageType: isSonic ? 'physical' : 'gravity',
              isDot: true,
              source: def.type,
              sourceDef: def,
            });""")
rep(R, E, """            r0: rangePx * 0.85,
            r1: 18,
            color: def.spec === 'a' ? '#c084fc' : '#a855f7',""", """            // S-306: the Sonic Cannon's ring of sound spreads out from the cannon (pale blue); the Snare's pulls in.
            r0: isSonic ? 18 : rangePx * 0.85,
            r1: isSonic ? rangePx : 18,
            color: isSonic ? '#bae6fd' : def.spec === 'a' ? '#c084fc' : '#a855f7',""")
rep(R, E, """            r0: 14,
            r1: rangePx * 0.65,
            color: def.spec === 'a' ? '#7e22ce' : '#38e0ff',""", """            r0: 14,
            r1: rangePx * 0.65,
            color: isSonic ? '#7dd3fc' : def.spec === 'a' ? '#7e22ce' : '#38e0ff',""")
rep(R, E, """                // S-245 look: Singularity Well visible tug line on a creature when pulled
                if (def.spec === 'a') {""", """                // S-245 look: Singularity Well visible tug line on a creature when pulled
                if (def.spec === 'a' && !isSonic) {""")
rep(R, E, """                if (!calm) {
                  this.spawnBurst(cr.x, cr.y - 16, '#c084fc', 7);
                }""", """                if (!calm) {
                  this.spawnBurst(cr.x, cr.y - 16, isSonic ? '#bae6fd' : '#c084fc', 7);
                }""")
rep(R, E, "            : this.buildSel === 'golem'\n            ? 86\n            : this.buildSel === 'gravity'\n            ? 66\n",
          "            : this.buildSel === 'golem'\n            ? 86\n            : this.buildSel === 'sonic'\n            ? 84\n            : this.buildSel === 'gravity'\n            ? 66\n")
rep(R, E, "        : def.type === 'golem'\n        ? 86\n        : def.type === 'gravity'\n        ? 66\n",
          "        : def.type === 'golem'\n        ? 86\n        : def.type === 'sonic'\n        ? 84\n        : def.type === 'gravity'\n        ? 66\n")

S = 'src/game/sprites.ts'
rep(R, S, "  | 'skyglider'\n  | 'hoverbot'\n", "  | 'skyglider'\n  | 'hoverbot'\n  | 'sonic'\n  | 'jettrooper'\n  | 'riotmech'\n")
rep(R, S, "  hoverbot: '/src/assets/images/sprite_hover_bot_1797556363695.jpg',\n",
          "  hoverbot: '/src/assets/images/sprite_hover_bot_1797556363695.jpg',\n  sonic: '/src/assets/images/sprite_sonic_cannon_1797714828016.jpg', // S-306\n  jettrooper: '/src/assets/images/sprite_jet_trooper_1797714912478.jpg',\n  riotmech: '/src/assets/images/sprite_riot_mech_1797714983074.jpg',\n")

T = 'src/balance/testPlans.ts'
rep(R, T, "  drone: 'b',\n  shocktrap: 'a',", "  drone: 'b',\n  sonic: 'b',\n  shocktrap: 'a',")
rep(R, T, "  skyglider: [],\n  hoverbot: ['drone', 'tesla', 'plasma'],\n};",
    "  skyglider: [],\n  hoverbot: ['drone', 'tesla', 'plasma'],\n  // S-306: the Jet's card says it flies; the Mech's card says a zap or a big blast passes its shell.\n  jettrooper: ['drone', 'rocket', 'tesla'],\n  riotmech: ['tesla', 'plasma', 'rocket'],\n};")

P = 'src/balance/planned/plannedLevels.ts'
rep(R, P, "t !== 'plasma' && t !== 'drone'\n);", "t !== 'plasma' && t !== 'drone' && t !== 'sonic'\n);")

I = 'src/data/intel.ts'
rep(R, I, "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-306 (Claude, W6-L2 brief). New Spanish lines for the Spanish teacher review.
  jettrooper: {
    id: 'jettrooper',
    does: 'A robot with a jet pack. It can fly fast.',
    beats: 'The metal coat will block part of a hit.',
    esDoes: 'Un robot con una mochila propulsora. Puede volar rápido.',
    esBeats: 'La capa de metal bloquea parte de un golpe.',
  },
  riotmech: {
    id: 'riotmech',
    does: 'A heavy robot with a metal coat and a hard shell. It is slow, but it can take a big hit and keep on.',
    beats: 'A zap or a big blast will pass the shell.',
    esDoes: 'Un robot pesado con una capa de metal y un caparazón duro. Es lento, pero aguanta un golpe fuerte y sigue adelante.',
    esBeats: 'Una descarga o una gran explosión atraviesa el caparazón.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, """        nameEs: 'Drones Cazadores',
        descEs: 'Un dron grande. Puede golpear fuerte.',
      },
    },
  },
""", """        nameEs: 'Drones Cazadores',
        descEs: 'Un dron grande. Puede golpear fuerte.',
      },
    },
  },
  // S-306 (Claude). New lines for the Spanish teacher review.
  sonic: {
    nameEs: 'Cañón Sónico',
    descEs: 'Ponlo en el camino. La onda frena a un robot y lo empuja hacia atrás por el camino. También alcanza el aire.',
    spec: {
      a: {
        nameEs: 'Onda Expansiva',
        descEs: 'Una onda grande. Puede empujar fuerte y llegar lejos.',
      },
      b: {
        nameEs: 'Resonador',
        descEs: 'Una onda aguda. Puede romper una capa de metal.',
      },
    },
  },
""")
print('S-306 applied')
