# S-152 and S-152B prewrite (data files). Usage: python3 -I s152_data.py STUDIO_ROOT PART   (PART A = S-152 the Flamethrower, B = S-152B the Frost Witch and the Wyrm; run A then B)
# Flamethrower, Frost Witch and the Frostfang Wyrm in level1.ts, sprites, intel, Spanish text, Lab lists.
import sys
root = sys.argv[1]; PART = sys.argv[2]
def patch(rel, pairs):
    pairs = [x[1:] for x in pairs if x[0] == PART]
    if not pairs: return
    p = root + '/' + rel; s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (rel, a[:70], s.count(a))
        s = s.replace(a, b)
    open(p, 'w').write(s); print('patched', rel, len(pairs))

patch('src/data/level1.ts', [
("A", "  | 'lens'\n  | 'flak';", "  | 'lens'\n  | 'flak'\n  | 'flame';"),
("A", "  airOnly?: boolean;\n  behavior?: DefenderType;",
 "  airOnly?: boolean;\n  // S-152: Flamethrower. groundOnly: aims at and damages creatures on the ground only (its splash too).\n  groundOnly?: boolean;\n  behavior?: DefenderType;"),
("B", "  | 'stormhawk'\n  | 'icegargoyle';", "  | 'stormhawk'\n  | 'icegargoyle'\n  | 'frostwitch'\n  | 'frostwyrm';"),
("B", "  splitsInto?: { type: CreatureType; count: number };\n}\n\nexport interface WaveGroup {\n  type: CreatureType;\n  count: number;\n  gap: number;\n  delay?: number;\n}",
 "  splitsInto?: { type: CreatureType; count: number };\n  // S-152B: Frost Witch. Casts Frost Ward on nearby creatures (FROSTFANG_RULES).\n  frostWard?: boolean;\n}\n\nexport interface WaveGroup {\n  type: CreatureType;\n  count: number;\n  gap: number;\n  delay?: number;\n  // S-152B: this group comes only when the wave is the Final Wave (the boss). Never in an extra or bonus wave.\n  finalOnly?: boolean;\n}"),
("A", "export const SPEC_OPENS_IN: Partial<Record<DefenderType, string>> = {\n  flak: 'World 4',\n};",
 "export const SPEC_OPENS_IN: Partial<Record<DefenderType, string>> = {\n  flak: 'World 4',\n  flame: 'World 4',\n};"),
("A", "  'flak',\n", "  'flak',\n  'flame',\n"),
("B", "// S-144 reward rule (Mr. Scott, Dec 9): each new tower's first specialty opens at Level 1 of the next world.",
 """// S-152B (Claude, W3-L6 brief): the Frost Witch's ward and the Frostfang Wyrm's three rules. The game engine and
// the Balance Lab both read these, so they agree. Do not change without Claude.
export const FROSTFANG_RULES = {
  /** Frost Ward: every wardEvery seconds a Frost Witch wards up to wardCount creatures within wardRange (the boss first, then the toughest). */
  wardEvery: 4,
  wardRange: 3.0,
  wardCount: 3,
  /** The ward lasts wardSeconds and adds wardArmor (armor still tops out at 0.65). Any fire hit melts it. */
  wardSeconds: 3.5,
  wardArmor: 0.25,
  /** Frost Breath: with a tower (not a trap) within breathRange, every breathEvery seconds the Wyrm freezes the closest one for breathFreeze seconds. */
  breathRange: 4.0,
  breathEvery: 9,
  breathFreeze: 2.5,
  /** Each breath, the Wyrm swoops to the ground for swoopSeconds (ground towers can hit it). */
  swoopSeconds: 3,
  /** Torn wing: under this share of its health the Wyrm lands for good. */
  landAt: 0.75,
  /** Witch call: under each of these shares of its health it calls callCount Frost Witches (health multiplier callHp). */
  callAt: [0.67, 0.34],
  callCount: 2,
  callHp: 1.6,
} as const;

// S-144 reward rule (Mr. Scott, Dec 9): each new tower's first specialty opens at Level 1 of the next world."""),
("A", "        stats: { dmg: 69.2, range: 11.0, rate: 0.8 },\n      },\n    },\n  },\n};",
 """        stats: { dmg: 69.2, range: 11.0, rate: 0.8 },
      },
    },
  },
  // S-152: Flamethrower. Numbers from the Balance Lab's planned data (Power Plan, locked Dec 9). Ground only.
  // Each shot hits its target and every ground creature within its splash. Fire: stops troll healing for
  // 2 seconds and melts Frost Ward. Firestorm opens in World 4 (its burn is written then). Do not change without Claude.
  flame: {
    id: 'flame',
    name: 'Flamethrower',
    shortName: 'Flame',
    desc: 'Ground only. A short blast of fire that burns packs, stops troll healing and melts Frost Ward.',
    kind: 'tower',
    cost: 125,
    up: [85, 130],
    groundOnly: true,
    behavior: 'ember',
    damageType: 'fire',
    levels: [
      { dmg: 12.0, range: 4.2, rate: 3.0, splash: 2.0 },
      { dmg: 17.3, range: 4.2, rate: 3.0, splash: 2.0 },
      { dmg: 24.0, range: 4.2, rate: 3.0, splash: 2.0 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Firestorm',
        desc: 'A wider fire that keeps burning. Opens in World 4.',
        cost: 185,
        stats: { dmg: 25.8, range: 4.6, rate: 3.0, splash: 2.8, burnDps: 17.1 },
      },
      b: {
        id: 'b',
        name: 'Blue Flame',
        desc: 'A hotter, narrower flame that hits harder.',
        cost: 185,
        stats: { dmg: 37.8, range: 4.4, rate: 3.2, splash: 1.6 },
      },
    },
  },
};"""),
("B", "    flying: true,\n    armor: 0.4,\n  },\n};\n",
 """    flying: true,
    armor: 0.4,
  },
  // S-152B: Stormspire Keep. Frost Witch from the planned data. The Wyrm's health is 1,400 (planned 2,200): see
  // docs/BRIEF-W3-L6.md section 3 in jimmaoscott-lang/rift-runners. Do not change without Claude.
  frostwitch: {
    id: 'frostwitch',
    name: 'Frost Witch',
    hp: 180,
    speed: 1.1,
    anchor: 3,
    shards: 8,
    hit: 18,
    size: 1.0,
    slowResist: 0.4,
    frostWard: true,
  },
  frostwyrm: {
    id: 'frostwyrm',
    name: 'The Frostfang Wyrm',
    hp: 1400,
    speed: 0.6,
    anchor: 12,
    shards: 80,
    hit: 18,
    size: 1.6,
    flying: true,
    isBoss: true,
    slowResist: 0.6,
    gravityResist: 0.95,
    armor: 0.4,
  },
};
"""),
("A", "  cutscenes: W3_L6_CUTSCENES,\n};\n",
 "  cutscenes: W3_L6_CUTSCENES,\n};\n\n// S-152: the Flamethrower joins Stormspire Keep. Firestorm opens in World 4 (Storm Flak stays locked here too).\nW3_LEVEL6.defenders = [...W3_LEVEL5.defenders, 'flame'];\nW3_LEVEL6.lockedSpecs = { ...W3_LEVEL5.lockedSpecs, flame: 'a' };\n"),
])

patch('src/game/sprites.ts', [
("A", "  | 'flak'\n", "  | 'flak'\n  | 'flame'\n"),
("B", "  | 'stormhawk'\n  | 'icegargoyle'\n", "  | 'stormhawk'\n  | 'icegargoyle'\n  | 'frostwitch'\n  | 'frostwyrm'\n"),
("A", "  flak: '/src/assets/images/sprite_flak_cannon_1796658262190.jpg',\n",
 "  flak: '/src/assets/images/sprite_flak_cannon_1796658262190.jpg',\n  flame: '/src/assets/images/sprite_flamethrower_1796667916928.jpg',\n"),
("B", "  icegargoyle: '/src/assets/images/sprite_ice_gargoyle_1796658468606.jpg',\n",
 "  icegargoyle: '/src/assets/images/sprite_ice_gargoyle_1796658468606.jpg',\n  frostwitch: '/src/assets/images/sprite_frost_witch_1796668130445.jpg',\n  frostwyrm: '/src/assets/images/sprite_frostfang_wyrm_boss_1796668042902.jpg',\n"),
])
patch('src/data/intel.ts', [
("B", "    esBeats: 'El Seeker Flak y la Rail Turret atraviesan su armadura. El ácido no lo alcanza en el aire.',\n  },\n};",
 """    esBeats: 'El Seeker Flak y la Rail Turret atraviesan su armadura. El ácido no lo alcanza en el aire.',
  },
  frostwitch: {
    id: 'frostwitch',
    does: 'Frost Witches shield nearby creatures with ice, so they take less damage.',
    beats: 'Fire melts the shield, so a Flamethrower near the road helps. Stop her first.',
    esDoes: 'Las Frost Witches cubren con un escudo de hielo a las criaturas cercanas, y así reciben menos daño.',
    esBeats: 'El fuego derrite el escudo, así que un Flamethrower cerca del camino ayuda. Detenla primero.',
  },
  frostwyrm: {
    id: 'frostwyrm',
    does: 'A frost serpent the size of a bridge. Its breath freezes one tower for a moment, and it calls Frost Witches to help.',
    beats:
      'It swoops low when it breathes, so ground towers get a turn. Wound it and it falls to the ground, where every tower can hit it.',
    esDoes:
      'Una serpiente de hielo del tamaño de un puente. Su aliento congela una torre por un momento, y llama a Frost Witches para que la ayuden.',
    esBeats:
      'Baja en picada cuando lanza su aliento, así que las torres de tierra tienen su turno. Hiérela y cae al suelo, donde todas las torres pueden golpearla.',
  },
};"""),
])
patch('src/data/ellSpanish.ts', [
("A", "        descEs: 'Un proyectil pesado que sigue a una sola criatura voladora.',\n      },\n    },\n  },\n};",
 """        descEs: 'Un proyectil pesado que sigue a una sola criatura voladora.',
      },
    },
  },
  flame: {
    nameEs: 'Lanzallamas',
    descEs: 'Solo tierra. Una ráfaga corta de fuego que quema grupos, detiene la curación de los trolls y derrite el escudo de hielo.',
    spec: {
      a: {
        nameEs: 'Tormenta de Fuego',
        descEs: 'Un fuego más amplio que sigue ardiendo. Se abre en el Mundo 4.',
      },
      b: {
        nameEs: 'Llama Azul',
        descEs: 'Una llama más caliente y angosta que golpea más fuerte.',
      },
    },
  },
};"""),
])
patch('src/balance/testPlans.ts', [("A", "  flak: 'b',\n", "  flak: 'b',\n  flame: 'b',\n")])
patch('src/balance/planned/plannedLevels.ts', [
("A", "// Power Plan, so the tower order and every Power Plan number stay as locked. The Flak Cannon is the first.\nexport const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter((t) => t !== 'flak');",
 "// Power Plan, so the tower order and every Power Plan number stay as locked. The Flak Cannon is the first,\n// the Flamethrower the second (S-152).\nexport const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter((t) => t !== 'flak' && t !== 'flame');"),
])
patch('src/components/BattleHUD.tsx', [
("A", "{['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam', 'flak'].includes(snap.selectedDef.type) && (",
 "{['archer', 'lens', 'ember', 'tesla', 'rail', 'acid', 'foam', 'flak', 'flame'].includes(snap.selectedDef.type) && ("),
])
