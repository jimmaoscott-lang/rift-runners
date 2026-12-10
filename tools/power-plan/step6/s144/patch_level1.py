import sys
p = sys.argv[1] + '/src/data/level1.ts'
s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

rep("  | 'foam'\n  | 'lens';\n", "  | 'foam'\n  | 'lens'\n  | 'flak';\n")
rep("""  // S-134: Sentinel Lens. Its attack range is also its camo detection ring.
  detects?: boolean;
""", """  // S-134: Sentinel Lens. Its attack range is also its camo detection ring.
  detects?: boolean;
  // S-144: Flak Cannon. airOnly: aims at and damages flying creatures only (its splash too).
  // behavior and damageType tell the Balance Lab which tower it fights like (the game reads def.type).
  airOnly?: boolean;
  behavior?: DefenderType;
  damageType?: 'arrow' | 'fire' | 'electric' | 'frost' | 'gravity' | 'physical' | 'rail' | 'acid' | 'laser' | 'true';
""")
rep("  | 'miststalker'\n  | 'avalancheram';\n", "  | 'miststalker'\n  | 'avalancheram'\n  | 'stormhawk'\n  | 'icegargoyle';\n")
rep("""  // Optional wave list for one difficulty. Uses only creature types already in waves. Missing = use waves.
  wavesByDifficulty?: Partial<Record<DifficultyId, WaveDef[]>>;
""", """  // Optional wave list for one difficulty. Uses only creature types already in waves. Missing = use waves.
  wavesByDifficulty?: Partial<Record<DifficultyId, WaveDef[]>>;
  // S-144 reward rule: a specialty that is shown but cannot be bought on this level (see specOpensLabel).
  lockedSpecs?: Partial<Record<DefenderType, 'a' | 'b'>>;
""")
rep("""        stats: { dmg: 40, range: 10.0, rate: 0.8 },
      },
    },
  },
};
""", """        stats: { dmg: 40, range: 10.0, rate: 0.8 },
      },
    },
  },
  // S-144: Flak Cannon. Numbers from the Balance Lab's planned data (Power Plan, locked Dec 9). Do not change without Claude.
  flak: {
    id: 'flak',
    name: 'Flak Cannon',
    shortName: 'Flak',
    desc: 'Air only. Bursts of shrapnel blast flying creatures out of the sky.',
    kind: 'tower',
    cost: 120,
    up: [85, 125],
    airOnly: true,
    behavior: 'ember',
    damageType: 'physical',
    levels: [
      { dmg: 16.3, range: 10.0, rate: 0.9, splash: 2.6 },
      { dmg: 23.5, range: 10.0, rate: 0.9, splash: 2.6 },
      { dmg: 32.7, range: 10.0, rate: 0.9, splash: 2.6 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Storm Flak',
        desc: 'Bigger bursts over a wider sky.',
        cost: 180,
        stats: { dmg: 38.4, range: 10.5, rate: 0.95, splash: 3.4 },
      },
      b: {
        id: 'b',
        name: 'Seeker Flak',
        desc: 'One heavy shell that tracks a single flier.',
        cost: 180,
        stats: { dmg: 69.2, range: 11.0, rate: 0.8 },
      },
    },
  },
};

// S-144 reward rule (Mr. Scott, Dec 9): each new tower's first specialty opens at Level 1 of the next world.
// Where it is still locked, the specialty shows this label in place of its price and cannot be bought.
export const SPEC_OPENS_IN: Partial<Record<DefenderType, string>> = {
  flak: 'World 4',
};

export function specOpensLabel(level: LevelConfig, type: DefenderType, spec: 'a' | 'b'): string | null {
  if (level.lockedSpecs?.[type] !== spec) return null;
  return `Opens in ${SPEC_OPENS_IN[type] ?? 'a later world'}`;
}
""")
rep("  'foam',\n  'lens',\n];\n", "  'foam',\n  'lens',\n  'flak',\n];\n")
rep("""    armor: 0.45,
    slowResist: 0.5,
    gravityResist: 0.8,
  },
};
""", """    armor: 0.45,
    slowResist: 0.5,
    gravityResist: 0.8,
  },
  // S-144: The Silver Crown fliers. Numbers from the Balance Lab's planned data (locked Dec 9).
  stormhawk: {
    id: 'stormhawk',
    name: 'Storm Hawk',
    hp: 55,
    speed: 2.8,
    anchor: 1,
    shards: 2,
    hit: 10,
    size: 1.0,
    flying: true,
  },
  icegargoyle: {
    id: 'icegargoyle',
    name: 'Ice Gargoyle',
    hp: 260,
    speed: 1.1,
    anchor: 3,
    shards: 8,
    hit: 18,
    size: 1.2,
    flying: true,
    armor: 0.4,
  },
};
""")
rep("""  runeRate: 0.33,
  realWords: W3_L5_REAL_WORDS,
""", """  runeRate: 0.33,
  // S-144: Flak Cannon joins (W3-L6 copies this list). Storm Flak opens in World 4.
  defenders: [...W3_LEVEL4.defenders, 'flak'],
  lockedSpecs: { flak: 'a' },
  realWords: W3_L5_REAL_WORDS,
""")
open(p, 'w').write(s)
print('ok')
