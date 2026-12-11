# S-169 (Claude, Dec 11): Laser Turret (beam lock and heat-up, laser damage, never aims at a creature it cannot hurt),
# laser resist, Mirror Crab, Deep Lurker, Intel, Spanish, Lab lists. The three sprite lines are AI Studio's (banked art);
# for testing, SPRITES=stand-in points them at existing pictures. Usage: python3 -I s169_patch.py ROOT [stand-in]
import os, sys
ROOT = sys.argv[1]
STAND_IN = len(sys.argv) > 2 and sys.argv[2] == 'stand-in'

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:100])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'flame'
  | 'harpoon';

export interface DefenderDef {""", """  | 'flame'
  | 'harpoon'
  | 'laser';

export interface DefenderDef {""")
rep(L, """  | 'reefcrab'
  | 'gullswarm';

export interface CreatureDef {""", """  | 'reefcrab'
  | 'gullswarm'
  | 'mirrorcrab'
  | 'deeplurker';

export interface CreatureDef {""")
rep(L, """  electricResist?: number;
  arrowResist?: number;
  regen?: number;""", """  electricResist?: number;
  arrowResist?: number;
  // S-169: share of laser damage it shrugs off. 1 = lasers do nothing (the Mirror Crab), so a laser never aims at it.
  laserResist?: number;
  regen?: number;""")
rep(L, """export const HARPOON_RULES = {
  pinSeconds: 1.5,
  pinCooldown: 4,
} as const;
""", """export const HARPOON_RULES = {
  pinSeconds: 1.5,
  pinCooldown: 4,
} as const;

// S-169 (Claude, W4-L2 brief, Mr. Scott Dec 11): a laser never aims at a creature it cannot hurt (laserResist 1, the
// Mirror Crab); it picks another target. The game engine and the Balance Lab both follow this. Do not change without
// Claude.
export function laserCannotHurt(c: { laserResist?: number } | undefined): boolean {
  return (c?.laserResist || 0) >= 1;
}
""")
rep(L, """        desc: 'A heavy harpoon that punches through armor.',
        cost: 195,
        stats: { dmg: 60.8, range: 11.0, rate: 0.72, armorPierce: true },
      },
    },
  },
};""", """        desc: 'A heavy harpoon that punches through armor.',
        cost: 195,
        stats: { dmg: 60.8, range: 11.0, rate: 0.72, armorPierce: true },
      },
    },
  },
  // S-169: Laser Turret (World 4 Level 2). Numbers from the Balance Lab's planned data (Power Plan, locked Dec 9).
  // It locks a beam on one creature; each hit on the same creature adds beamRamp (up to 7 steps). Laser damage, so
  // Mirror Crabs take none, and it never aims at them (laserCannotHurt). Twin Laser opens in World 5.
  // The Balance Lab fights it as a Tesla beam (behavior 'tesla') with laser damage. Do not change without Claude.
  laser: {
    id: 'laser',
    name: 'Laser Turret',
    shortName: 'Laser',
    desc: 'Locks a beam on one creature. The longer it holds, the harder it burns. Mirror Crabs reflect it.',
    kind: 'tower',
    cost: 140,
    up: [95, 140],
    behavior: 'tesla',
    damageType: 'laser',
    levels: [
      { dmg: 10.2, range: 9.0, rate: 1.5, chain: 1, beamRamp: 0.4 },
      { dmg: 14.7, range: 9.0, rate: 1.5, chain: 1, beamRamp: 0.4 },
      { dmg: 20.4, range: 9.0, rate: 1.5, chain: 1, beamRamp: 0.4 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Twin Laser',
        desc: 'Splits the beam onto a second creature.',
        cost: 200,
        stats: { dmg: 21.9, range: 9.4, rate: 1.5, chain: 2, chainRange: 4.0, beamRamp: 0.4 },
      },
      b: {
        id: 'b',
        name: 'Focus Laser',
        desc: 'A tighter beam that heats up faster.',
        cost: 200,
        stats: { dmg: 23.5, range: 9.8, rate: 1.6, chain: 1, beamRamp: 0.65 },
      },
    },
  },
};""")
rep(L, """  harpoon: 'World 5',
};""", """  harpoon: 'World 5',
  laser: 'World 5',
};""")
rep(L, """  'flame',
  'harpoon',
];""", """  'flame',
  'harpoon',
  'laser',
];""")
rep(L, """  gullswarm: {
    id: 'gullswarm',
    name: 'Gull Swarm',
    hp: 40,
    speed: 2.6,
    anchor: 1,
    shards: 1,
    hit: 10,
    size: 1.0,
    flying: true,
  },
};""", """  gullswarm: {
    id: 'gullswarm',
    name: 'Gull Swarm',
    hp: 40,
    speed: 2.6,
    anchor: 1,
    shards: 1,
    hit: 10,
    size: 1.0,
    flying: true,
  },
  // S-169: World 4 Level 2 creatures, the planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  mirrorcrab: {
    id: 'mirrorcrab',
    name: 'Mirror Crab',
    hp: 280,
    speed: 1.0,
    anchor: 3,
    shards: 7,
    hit: 18,
    size: 1.2,
    armor: 0.35,
    laserResist: 1.0,
  },
  deeplurker: {
    id: 'deeplurker',
    name: 'Deep Lurker',
    hp: 1100,
    speed: 0.55,
    anchor: 6,
    shards: 20,
    hit: 18,
    size: 1.2,
    slowResist: 0.4,
    gravityResist: 0.8,
    armor: 0.2,
  },
};""")
rep(L, """  vowels: ['igh', 'oa', 'ow', 'ou'],
  runeRate: 0.28,
  realWords: W4_L2_REAL_WORDS,""", """  vowels: ['igh', 'oa', 'ow', 'ou'],
  runeRate: 0.28,
  // S-169: the Laser Turret joins. Chain Harpoon and Twin Laser open in World 5.
  defenders: [...W4_LEVEL1.defenders, 'laser'],
  lockedSpecs: { harpoon: 'a', laser: 'a' },
  realWords: W4_L2_REAL_WORDS,""")

G = 'src/game/CanvasBattleEngine.ts'
rep(G, """  FROSTFANG_RULES,
  HARPOON_RULES,
  WaveDef,
} from '../data/level1';""", """  FROSTFANG_RULES,
  HARPOON_RULES,
  laserCannotHurt,
  WaveDef,
} from '../data/level1';""")
rep(G, """      damageType?: 'arrow' | 'fire' | 'electric' | 'frost' | 'gravity' | 'physical' | 'rail' | 'acid' | 'true';
      isDot?: boolean;""", """      damageType?: 'arrow' | 'fire' | 'electric' | 'frost' | 'gravity' | 'physical' | 'rail' | 'acid' | 'laser' | 'true';
      isDot?: boolean;""")
rep(G, """    } else if (dType === 'gravity') {
      typeResist = cfg.gravityResist || 0;
      resistLabel = 'GRAV RESIST';
    }

    const ignoresArmor""", """    } else if (dType === 'gravity') {
      typeResist = cfg.gravityResist || 0;
      resistLabel = 'GRAV RESIST';
    } else if (dType === 'laser') {
      // S-169: laser resist. A creature lasers cannot hurt takes nothing (lasers never aim at it anyway).
      typeResist = cfg.laserResist || 0;
      resistLabel = 'LASER RESIST';
      if (laserCannotHurt(cfg)) return;
    }

    const ignoresArmor""")
rep(G, """      } else if (def.type === 'harpoon') {
        // S-163 Harpoon Gun""", """      } else if (def.type === 'laser') {
        // S-169 Laser Turret: locks a beam on one creature. Each hit on the same creature adds beamRamp (up to 7
        // steps); a new target starts cold. Laser damage, never aimed at a creature it cannot hurt (laserCannotHurt,
        // the Mirror Crab). No armor pierce. The Balance Lab fights the same way (behavior 'tesla', laser damage).
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 9) * this.RANGE_UNIT_PX;
          const canHit = (cr: CreatureRuntime) =>
            cr.alive &&
            this.canTarget(cr) &&
            !laserCannotHurt(CREATURES[cr.type]) &&
            Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx;
          let target: CreatureRuntime | null = null;
          if (def.beamTargetId) {
            target = this.creatures.find((cr) => cr.id === def.beamTargetId && canHit(cr)) || null;
          }
          if (!target) {
            target = this.sortTargetsByPriority(this.creatures.filter(canHit), def.targetMode)[0] || null;
          }
          if (target) {
            if (def.beamTargetId === target.id) {
              def.beamStacks = Math.min(7, (def.beamStacks || 0) + 1);
            } else {
              def.beamTargetId = target.id;
              def.beamStacks = 0;
            }
            const stacks = def.beamStacks || 0;
            const hitDmg = Math.round((st.dmg || 10.2) * (1 + stacks * (st.beamRamp || 0.4)));
            def.cd = 1 / (st.rate || 1.5);
            def.recoil = 0.2;
            def.facingLeft = target.x < def.pad.x;
            const lensX = def.pad.x;
            const lensY = def.pad.y - 72;
            const ty = target.y - (this.isFlying(target) ? 34 : 22);
            // S-169 look: AI Studio may restyle (the beam: thin and pale when cold, thicker and brighter as it heats)
            this.lightningArcs.push({
              points: [
                { x: lensX, y: lensY },
                { x: target.x, y: ty },
              ],
              color: stacks >= 5 ? '#f97316' : stacks >= 2 ? '#fb7185' : '#fda4af',
              coreColor: '#fff7ed',
              width: 1.6 + stacks * 0.55,
              age: 0,
              life: 1 / (st.rate || 1.5) + 0.04,
            });
            if (stacks >= 3) this.spawnBurst(target.x, ty, '#fdba74', 2 + Math.floor(stacks / 2));
            this.damageCreature(target, hitDmg, {
              damageType: 'laser',
              source: def.type,
              sourceDef: def,
            });
            sound.sfx('zap', 35);
          } else {
            def.beamTargetId = null;
            def.beamStacks = 0;
          }
        }
      } else if (def.type === 'harpoon') {
        // S-163 Harpoon Gun""")
rep(G, """            : this.buildSel === 'rail' || this.buildSel === 'harpoon'
            ? 104""", """            : this.buildSel === 'rail' || this.buildSel === 'harpoon' || this.buildSel === 'laser'
            ? 104""")
rep(G, """        : def.type === 'rail' || def.type === 'harpoon'
        ? 104""", """        : def.type === 'rail' || def.type === 'harpoon' || def.type === 'laser'
        ? 104""")
rep(G, """        : cr.type === 'gullswarm'
        ? 64
        : 58;""", """        : cr.type === 'gullswarm'
        ? 64
        : cr.type === 'mirrorcrab'
        ? 98
        : cr.type === 'deeplurker'
        ? 108
        : 58;""")

SIM = 'src/balance/sim.ts'
rep(SIM, """  HARPOON_RULES,
  getLevelWaves,""", """  HARPOON_RULES,
  getLevelWaves,
  laserCannotHurt,""")
rep(SIM, """          if (st.beamRamp) {
            let target: CreatureRuntime | null = null;
            if (def.beamTargetId) {
              const existing = this.creatures.find(
                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  cr.id === def.beamTargetId &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
              );
              if (existing) target = existing;
            }
            if (!target) {
              const inRange = this.sortTargetsByPriority(
                this.creatures.filter(
                  (cr) =>
                    cr.alive &&
                    this.canTarget(cr) &&
                    within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
                ),
                def.targetMode
              );
              target = inRange[0] || null;
            }
""", """          if (st.beamRamp) {
            let target: CreatureRuntime | null = null;
            // S-169: a laser never aims at a creature it cannot hurt (the Mirror Crab), as in the game.
            const isLaser = this.getDefenderDef(def.type)?.damageType === 'laser';
            if (def.beamTargetId) {
              const existing = this.creatures.find(
                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  cr.id === def.beamTargetId &&
                  !(isLaser && laserCannotHurt(cr.cfg)) &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
              );
              if (existing) target = existing;
            }
            if (!target) {
              const inRange = this.sortTargetsByPriority(
                this.creatures.filter(
                  (cr) =>
                    cr.alive &&
                    this.canTarget(cr) &&
                    !(isLaser && laserCannotHurt(cr.cfg)) &&
                    within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
                ),
                def.targetMode
              );
              target = inRange[0] || null;
            }
""")

H = 'src/components/BattleHUD.tsx'
rep(H, """'foam', 'flak', 'flame', 'harpoon'].includes(snap.selectedDef.type)""", """'foam', 'flak', 'flame', 'harpoon', 'laser'].includes(snap.selectedDef.type)""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'El Flak rompe la bandada. El Harpoon Gun ataca primero a los voladores.',
  },
};""", """    esBeats: 'El Flak rompe la bandada. El Harpoon Gun ataca primero a los voladores.',
  },
  // S-169 (Claude, W4-L2 brief, Mr. Scott Dec 11: the card says why a Laser will not aim at it). New Spanish lines for
  // the Spanish teacher review.
  mirrorcrab: {
    id: 'mirrorcrab',
    does: 'A sea beast with a shell like a mirror. Lasers bounce off it, so a Laser will not aim at it.',
    beats: 'Use flame, acid or the Tesla Spire. Acid melts right through the shell.',
    esDoes: 'Una bestia marina con un caparazón como un espejo. Los láseres rebotan, así que un Laser no le apunta.',
    esBeats: 'Usa fuego, ácido o la Tesla Spire. El ácido atraviesa el caparazón.',
  },
  deeplurker: {
    id: 'deeplurker',
    does: 'A huge, slow beast from the deep. Frost and gravity barely slow it down.',
    beats: 'Lock a Laser on it. The longer the beam holds, the harder it burns.',
    esDoes: 'Una bestia enorme y lenta de las profundidades. El hielo y la gravedad casi no la frenan.',
    esBeats: 'Fija un Laser en ella. Mientras más tiempo dura el rayo, más fuerte quema.',
  },
};""")

E = 'src/data/ellSpanish.ts'
rep(E, """      b: {
        nameEs: 'Arpón Ancla',
        descEs: 'Un arpón pesado que atraviesa la armadura.',
      },
    },
  },""", """      b: {
        nameEs: 'Arpón Ancla',
        descEs: 'Un arpón pesado que atraviesa la armadura.',
      },
    },
  },
  // S-169 (Claude, Dec 11). New lines for the Spanish teacher review.
  laser: {
    nameEs: 'Torreta Láser',
    descEs: 'Fija un rayo en una criatura. Mientras más tiempo lo sostiene, más fuerte quema. Los Mirror Crabs lo reflejan.',
    spec: {
      a: {
        nameEs: 'Láser Doble',
        descEs: 'Divide el rayo hacia una segunda criatura.',
      },
      b: {
        nameEs: 'Láser Enfocado',
        descEs: 'Un rayo más fino que se calienta más rápido.',
      },
    },
  },""")

T = 'src/balance/testPlans.ts'
rep(T, """  harpoon: 'b',
};""", """  harpoon: 'b',
  laser: 'b',
};""")
rep(T, """const DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'harpoon', 'archer'];""",
    """// S-169: the Laser Turret joins the damage list.
const DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'harpoon', 'laser', 'archer'];""")
rep(T, """  gullswarm: ['flak', 'harpoon', 'tesla'],
};""", """  gullswarm: ['flak', 'harpoon', 'tesla'],
  mirrorcrab: ['flame', 'acid', 'tesla'],
  deeplurker: ['laser', 'tesla', 'rail'],
};""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """// the Flamethrower the second (S-152), the Harpoon Gun the third (S-163).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon'
);""", """// the Flamethrower the second (S-152), the Harpoon Gun the third (S-163), the Laser Turret the fourth (S-169).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser'
);""")

if STAND_IN:
    P = 'src/game/sprites.ts'
    rep(P, """  | 'harpoon'
  | 'thornback'""", """  | 'harpoon'
  | 'laser'
  | 'thornback'""")
    rep(P, """  | 'gullswarm'
  | 'warden';""", """  | 'gullswarm'
  | 'mirrorcrab'
  | 'deeplurker'
  | 'warden';""")
    rep(P, """  harpoon: '/src/assets/images/sprite_harpoon_gun_1796921119202.jpg',
""", """  harpoon: '/src/assets/images/sprite_harpoon_gun_1796921119202.jpg',
  laser: '/src/assets/images/sprite_harpoon_gun_1796921119202.jpg',
""")
    rep(P, """  gullswarm: '/src/assets/images/sprite_gull_swarm_1796921123206.jpg',
""", """  gullswarm: '/src/assets/images/sprite_gull_swarm_1796921123206.jpg',
  mirrorcrab: '/src/assets/images/sprite_reef_crab_1796921121809.jpg',
  deeplurker: '/src/assets/images/sprite_reef_crab_1796921121809.jpg',
""")
print('patched', 'with stand-in sprites' if STAND_IN else '')
