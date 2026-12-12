# S-183 (Claude, Dec 12): the Tide Mortar (lobbed shell, ground only, physical splash), the Siren (heals like the Forge
# Weaver: any creature marked healer), the Tide Runner, Intel, Spanish, Lab lists. The three sprite lines are AI
# Studio's (banked art); for testing, 'stand-in' points them at existing pictures.
# Usage: python3 -I s183_patch.py ROOT [stand-in]
import os, sys
ROOT = sys.argv[1]
STAND_IN = len(sys.argv) > 2 and sys.argv[2] == 'stand-in'

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:100])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'harpoon'
  | 'laser';

export interface DefenderDef {""", """  | 'harpoon'
  | 'laser'
  | 'mortar';

export interface DefenderDef {""")
rep(L, """  | 'mirrorcrab'
  | 'deeplurker';

export interface CreatureDef {""", """  | 'mirrorcrab'
  | 'deeplurker'
  | 'siren'
  | 'tiderunner';

export interface CreatureDef {""")
rep(L, """  laserResist?: number;
  regen?: number;""", """  laserResist?: number;
  // S-183: a healer pulses like the Forge Weaver (HEALER_RULES). The Balance Lab already reads this field.
  healer?: number;
  regen?: number;""")
rep(L, """        name: 'Focus Laser',
        desc: 'A tighter beam that heats up faster.',
        cost: 200,
        stats: { dmg: 23.5, range: 9.8, rate: 1.6, chain: 1, beamRamp: 0.65 },
      },
    },
  },
};""", """        name: 'Focus Laser',
        desc: 'A tighter beam that heats up faster.',
        cost: 200,
        stats: { dmg: 23.5, range: 9.8, rate: 1.6, chain: 1, beamRamp: 0.65 },
      },
    },
  },
  // S-183: Tide Mortar (World 4 Level 3; name: Mr. Scott, Dec 12). Numbers from the Balance Lab's planned data (Power
  // Plan, locked Dec 9). Ground only. It lobs a heavy shell the longest range in the game; the shell hits every ground
  // creature where it lands (physical damage, so armor counts). Cluster Mortar opens in World 5.
  // The Balance Lab fights it as an Ember Cannon shot (behavior 'ember') with physical damage. Do not change without Claude.
  mortar: {
    id: 'mortar',
    name: 'Tide Mortar',
    shortName: 'Mortar',
    desc: 'Lobs a heavy shell a long way. The blast hits a whole group. Cannot hit fliers.',
    kind: 'tower',
    cost: 135,
    up: [95, 140],
    groundOnly: true,
    behavior: 'ember',
    damageType: 'physical',
    levels: [
      { dmg: 42.5, range: 12.5, rate: 0.45, splash: 3.0 },
      { dmg: 61.1, range: 12.5, rate: 0.45, splash: 3.0 },
      { dmg: 84.9, range: 12.5, rate: 0.45, splash: 3.0 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Cluster Mortar',
        desc: 'Splits into small shells over a wider blast.',
        cost: 200,
        stats: { dmg: 90.8, range: 13.0, rate: 0.45, splash: 3.9 },
      },
      b: {
        id: 'b',
        name: 'Siege Mortar',
        desc: 'One huge shell. Slower, but it hits very hard.',
        cost: 200,
        stats: { dmg: 161.0, range: 13.5, rate: 0.4, splash: 2.3 },
      },
    },
  },
};""")
rep(L, """export function laserCannotHurt(c: { laserResist?: number } | undefined): boolean {
  return (c?.laserResist || 0) >= 1;
}
""", """export function laserCannotHurt(c: { laserResist?: number } | undefined): boolean {
  return (c?.laserResist || 0) >= 1;
}

// S-183 (Claude, W4-L3 brief): every healer pulses the way the Forge Weaver does. Every 3.4 seconds (the first pulse
// 2.4 seconds after it appears) it heals the 3 most hurt creatures within 2.9 of it by 14% of their health (at least
// 8) and shields them for 3 seconds. The game engine and the Balance Lab both use these numbers. Do not change without
// Claude.
export const HEALER_RULES = {
  firstPulse: 2.4,
  every: 3.4,
  range: 2.9,
  count: 3,
  healShare: 0.14,
  minHeal: 8,
  shieldSeconds: 3.0,
} as const;
export function isHealer(type: string, c: { healer?: number } | undefined): boolean {
  return type === 'weaver' || Boolean(c?.healer);
}
""")
rep(L, """  harpoon: 'World 5',
  laser: 'World 5',
};""", """  harpoon: 'World 5',
  laser: 'World 5',
  mortar: 'World 5',
};""")
rep(L, """  'harpoon',
  'laser',
];""", """  'harpoon',
  'laser',
  'mortar',
];""")
rep(L, """    slowResist: 0.4,
    gravityResist: 0.8,
    armor: 0.2,
  },
};""", """    slowResist: 0.4,
    gravityResist: 0.8,
    armor: 0.2,
  },
  // S-183: World 4 Level 3 creatures, the planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  // The Siren heals like the Forge Weaver (HEALER_RULES). The Tide Runner is fast; frost slows it only half as much.
  siren: {
    id: 'siren',
    name: 'Siren',
    hp: 170,
    speed: 1.2,
    anchor: 2,
    shards: 6,
    hit: 18,
    size: 1.0,
    healer: 1,
  },
  tiderunner: {
    id: 'tiderunner',
    name: 'Tide Runner',
    hp: 100,
    speed: 2.6,
    anchor: 1,
    shards: 3,
    hit: 10,
    size: 1.0,
    slowResist: 0.5,
  },
};""")
rep(L, """  vowels: ['oi', 'oy', 'aw', 'au'],
  runeRate: 0.30,
  realWords: W4_L3_REAL_WORDS,""", """  vowels: ['oi', 'oy', 'aw', 'au'],
  runeRate: 0.30,
  // S-183: the Tide Mortar joins. Chain Harpoon, Twin Laser and Cluster Mortar open in World 5.
  defenders: [...W4_LEVEL2.defenders, 'mortar'],
  lockedSpecs: { harpoon: 'a', laser: 'a', mortar: 'a' },
  realWords: W4_L3_REAL_WORDS,""")

G = 'src/game/CanvasBattleEngine.ts'
rep(G, """  HARPOON_RULES,
  laserCannotHurt,
  WaveDef,
} from '../data/level1';""", """  HARPOON_RULES,
  HEALER_RULES,
  isHealer,
  laserCannotHurt,
  WaveDef,
} from '../data/level1';""")
rep(G, """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame';
  sourceDef?: DefenderRuntime;""", """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame' | 'mortar';
  sourceDef?: DefenderRuntime;""")
rep(G, """      abilityCd: type === 'weaver' ? 2.4 : type === 'ironwarden' ? 4.8 : type === 'galewraith' ? 3.2 : 0,
      dashTimer: 0,
      summonsUsed: 0,
      heldBy: null,""", """      abilityCd: isHealer(type, CREATURES[type]) ? HEALER_RULES.firstPulse : type === 'ironwarden' ? 4.8 : type === 'galewraith' ? 3.2 : 0,
      dashTimer: 0,
      summonsUsed: 0,
      heldBy: null,""")
rep(G, """      // Forge Weaver: periodic Golden Forge Pulse heals & shields up to 3 nearby allies
      if (cr.type === 'weaver') {
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = 3.4;
          const auraR = 2.9 * this.RANGE_UNIT_PX;
          const allies = this.creatures
            .filter(
              (a) =>
                a.alive &&
                a !== cr &&
                Math.hypot(a.x - cr.x, a.y - cr.y) <= auraR
            )
            .sort((a, b) => a.hp / Math.max(1, a.maxHp) - b.hp / Math.max(1, b.maxHp))
            .slice(0, 3);
          if (allies.length > 0) {
            this.rings.push({
              x: cr.x,
              y: cr.y - 24,
              r0: 12,
              r1: auraR * 0.72,
              color: '#fbbf24',
              lineWidth: 3.5,
              age: 0,
              life: 0.48,
              fillAlpha: 0.08,
            });
            for (const ally of allies) {
              const healAmt = Math.max(8, Math.round(ally.maxHp * 0.14));
              ally.hp = Math.min(ally.maxHp, ally.hp + healAmt);
              ally.shieldTimer = Math.max(ally.shieldTimer, 3.0);
              this.spawnBurst(ally.x, ally.y - 28, '#fde047', 6);
              this.spawnFloatingText(ally.x, ally.y - 54, `+${healAmt}`, '#fde047', 0.9);
            }
          }
        }
      } else if (crCfg.frostWard) {""", """      // Forge Weaver: periodic Golden Forge Pulse heals & shields up to 3 nearby allies.
      // S-183: every healer (the Siren too) pulses the same way (HEALER_RULES). The Weaver's pulse is gold; the
      // Siren's is a soft teal ring, and the creatures it heals flash teal. No sound (Claude's pick, Mr. Scott Dec 12).
      if (isHealer(cr.type, crCfg)) {
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = HEALER_RULES.every;
          const auraR = HEALER_RULES.range * this.RANGE_UNIT_PX;
          const allies = this.creatures
            .filter(
              (a) =>
                a.alive &&
                a !== cr &&
                Math.hypot(a.x - cr.x, a.y - cr.y) <= auraR
            )
            .sort((a, b) => a.hp / Math.max(1, a.maxHp) - b.hp / Math.max(1, b.maxHp))
            .slice(0, HEALER_RULES.count);
          if (allies.length > 0) {
            // S-183 look: AI Studio may restyle (the Siren's teal ring and flash)
            const teal = cr.type !== 'weaver';
            this.rings.push({
              x: cr.x,
              y: cr.y - 24,
              r0: 12,
              r1: auraR * 0.72,
              color: teal ? '#2dd4bf' : '#fbbf24',
              lineWidth: 3.5,
              age: 0,
              life: 0.48,
              fillAlpha: 0.08,
            });
            for (const ally of allies) {
              const healAmt = Math.max(HEALER_RULES.minHeal, Math.round(ally.maxHp * HEALER_RULES.healShare));
              ally.hp = Math.min(ally.maxHp, ally.hp + healAmt);
              ally.shieldTimer = Math.max(ally.shieldTimer, HEALER_RULES.shieldSeconds);
              this.spawnBurst(ally.x, ally.y - 28, teal ? '#5eead4' : '#fde047', 6);
              this.spawnFloatingText(ally.x, ally.y - 54, `+${healAmt}`, teal ? '#99f6e4' : '#fde047', 0.9);
            }
          }
        }
      } else if (crCfg.frostWard) {""")
rep(G, """      } else if (def.type === 'flak') {
        // S-144 Flak Cannon: aims at flying creatures only.""", """      } else if (def.type === 'mortar') {
        // S-183 Tide Mortar: ground only. Lobs a heavy shell; every ground creature within the splash where it lands
        // takes physical damage (armor counts). The timing matches the Balance Lab (an Ember Cannon shot).
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 12.5) * this.RANGE_UNIT_PX;
          const inRange = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) =>
                cr.alive &&
                !this.isFlying(cr) &&
                this.canTarget(cr) &&
                Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
            ),
            def.targetMode
          );
          const target = inRange[0] || null;
          if (target) {
            def.cd = 1 / (st.rate || 0.45);
            def.recoil = 0.85;
            def.facingLeft = target.x < def.pad.x;
            this.projectiles.push({
              kind: 'mortar',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 62,
              x: def.pad.x,
              y: def.pad.y - 62,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              // S-183 look: AI Studio may restyle (a high arc)
              arcHeight: 150,
              dmg: st.dmg || 42.5,
              splashRadius: (st.splash || 3.0) * this.RANGE_UNIT_PX,
              color: '#475569',
            });
            this.spawnBurst(def.pad.x, def.pad.y - 62, '#cbd5e1', 6);
            sound.sfx('cannonFire', 70);
          }
        }
      } else if (def.type === 'flak') {
        // S-144 Flak Cannon: aims at flying creatures only.""")
rep(G, """        p.ty = p.target.y - (p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' || p.kind === 'flame' ? 14 : p.kind === 'flak' ? 34 : 22);""",
    """        p.ty = p.target.y - (p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' || p.kind === 'flame' || p.kind === 'mortar' ? 14 : p.kind === 'flak' ? 34 : 22);""")
rep(G, """        } else if (p.kind === 'flame') {
          // S-152: the fire lands.""", """        } else if (p.kind === 'mortar') {
          // S-183: the shell lands. Ground creatures within the splash take physical damage; fliers take none.
          const r = p.splashRadius || 0;
          // S-183 look: AI Studio may restyle (a gray splash ring)
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: 10,
            r1: r * 1.05,
            color: '#94a3b8',
            lineWidth: 6,
            age: 0,
            life: 0.45,
            fillAlpha: 0.18,
          });
          if (!this.isCalmMotion()) this.spawnBurst(p.tx, p.ty, '#cbd5e1', 10);
          for (const cr of this.creatures) {
            if (!cr.alive || this.isFlying(cr)) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'physical', source: 'mortar', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 60);
        } else if (p.kind === 'flame') {
          // S-152: the fire lands.""")
rep(G, """      if (p.kind === 'flak') {
        // S-144 look: AI Studio may restyle (small bright shell)""", """      if (p.kind === 'mortar') {
        // S-183 look: AI Studio may restyle (a dark round shell)
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.fillStyle = p.color;
        ctx.strokeStyle = '#0f172a';
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.arc(0, 0, 9, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();
        continue;
      }

      if (p.kind === 'flak') {
        // S-144 look: AI Studio may restyle (small bright shell)""")
rep(G, """            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak' || this.buildSel === 'flame'
            ? 104""", """            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak' || this.buildSel === 'flame' || this.buildSel === 'mortar'
            ? 104""")
rep(G, """        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak' || def.type === 'flame'
        ? 104""", """        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak' || def.type === 'flame' || def.type === 'mortar'
        ? 104""")
rep(G, """        : cr.type === 'deeplurker'
        ? 108
        : 58;""", """        : cr.type === 'deeplurker'
        ? 108
        : cr.type === 'siren'
        ? 82
        : cr.type === 'tiderunner'
        ? 74
        : 58;""")

SIM = 'src/balance/sim.ts'
rep(SIM, """  HARPOON_RULES,
  getLevelWaves,
  laserCannotHurt,""", """  HARPOON_RULES,
  HEALER_RULES,
  isHealer,
  getLevelWaves,
  laserCannotHurt,""")
rep(SIM, """      abilityCd: type === 'weaver' ? 2.4 : type === 'ironwarden' ? 4.8 : type === 'galewraith' ? 3.2 : 0,""",
    """      abilityCd: isHealer(type, cfg) ? HEALER_RULES.firstPulse : type === 'ironwarden' ? 4.8 : type === 'galewraith' ? 3.2 : 0,""")
rep(SIM, """      // Forge Weaver: periodic Golden Forge Pulse heals & shields up to 3 nearby allies (lines 2203-2237)
      if (cr.type === 'weaver' || Boolean(crCfg.healer)) {
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = 3.4;
          const auraR = 2.9 * RANGE_UNIT_PX;""", """      // Forge Weaver: periodic Golden Forge Pulse heals & shields up to 3 nearby allies (lines 2203-2237)
      // S-183: every healer (the Siren too) pulses the same way, with the game's HEALER_RULES.
      if (isHealer(cr.type, crCfg)) {
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          cr.abilityCd = HEALER_RULES.every;
          const auraR = HEALER_RULES.range * RANGE_UNIT_PX;""")
rep(SIM, """            .sort((a, b) => a.hp / Math.max(1, a.maxHp) - b.hp / Math.max(1, b.maxHp))
            .slice(0, 3);
          for (const ally of allies) {
            const healAmt = Math.max(8, Math.round(ally.maxHp * 0.14));
            ally.hp = Math.min(ally.maxHp, ally.hp + healAmt);
            ally.shieldTimer = Math.max(ally.shieldTimer, 3.0);
          }""", """            .sort((a, b) => a.hp / Math.max(1, a.maxHp) - b.hp / Math.max(1, b.maxHp))
            .slice(0, HEALER_RULES.count);
          for (const ally of allies) {
            const healAmt = Math.max(HEALER_RULES.minHeal, Math.round(ally.maxHp * HEALER_RULES.healShare));
            ally.hp = Math.min(ally.maxHp, ally.hp + healAmt);
            ally.shieldTimer = Math.max(ally.shieldTimer, HEALER_RULES.shieldSeconds);
          }""")

H = 'src/components/BattleHUD.tsx'
rep(H, """'foam', 'flak', 'flame', 'harpoon', 'laser'].includes(snap.selectedDef.type)""", """'foam', 'flak', 'flame', 'harpoon', 'laser', 'mortar'].includes(snap.selectedDef.type)""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'Fija un Laser en ella. Mientras más tiempo dura el rayo, más fuerte quema.',
  },
};""", """    esBeats: 'Fija un Laser en ella. Mientras más tiempo dura el rayo, más fuerte quema.',
  },
  // S-183 (Claude, W4-L3 brief). New Spanish lines for the Spanish teacher review.
  siren: {
    id: 'siren',
    does: 'Its song heals the creatures near it and shields them for a moment.',
    beats: 'Hit it first, or hit the whole group with a Tide Mortar.',
    esDoes: 'Su canto cura a las criaturas cercanas y las protege por un momento.',
    esBeats: 'Atácala primero, o golpea a todo el grupo con un Tide Mortar.',
  },
  tiderunner: {
    id: 'tiderunner',
    does: 'Very fast. Frost slows it only half as much.',
    beats: 'Catch it with Tesla, flame or a wide blast.',
    esDoes: 'Muy rápido. El hielo solo lo frena la mitad.',
    esBeats: 'Atrápalo con Tesla, fuego o una explosión amplia.',
  },
};""")

E = 'src/data/ellSpanish.ts'
rep(E, """      b: {
        nameEs: 'Láser Enfocado',
        descEs: 'Un rayo más fino que se calienta más rápido.',
      },
    },
  },
};""", """      b: {
        nameEs: 'Láser Enfocado',
        descEs: 'Un rayo más fino que se calienta más rápido.',
      },
    },
  },
  // S-183 (Claude, Dec 12). New lines for the Spanish teacher review.
  mortar: {
    nameEs: 'Mortero de Marea',
    descEs: 'Lanza un proyectil pesado muy lejos. La explosión golpea a todo un grupo. No puede golpear a los voladores.',
    spec: {
      a: {
        nameEs: 'Mortero de Racimo',
        descEs: 'Se divide en proyectiles pequeños en una explosión más amplia.',
      },
      b: {
        nameEs: 'Mortero de Asedio',
        descEs: 'Un proyectil enorme. Más lento, pero golpea muy fuerte.',
      },
    },
  },
};""")

T = 'src/balance/testPlans.ts'
rep(T, """  harpoon: 'b',
  laser: 'b',
};""", """  harpoon: 'b',
  laser: 'b',
  mortar: 'b',
};""")
rep(T, """// S-169: the Laser Turret joins the damage list.
const DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'harpoon', 'laser', 'archer'];""",
    """// S-169: the Laser Turret joins the damage list. S-183: the Tide Mortar too.
const DMG: readonly DefenderType[] = ['rail', 'tesla', 'ember', 'flame', 'acid', 'flak', 'harpoon', 'laser', 'mortar', 'archer'];""")
rep(T, """  deeplurker: ['laser', 'tesla', 'rail'],
};""", """  deeplurker: ['laser', 'tesla', 'rail'],
  siren: ['mortar', 'rail'],
  tiderunner: ['tesla', 'flame', 'mortar'],
};""")
rep(T, """  const aoe: DefenderType[] = (['tesla', 'ember', 'flame'] as DefenderType[]).filter((t) => D.includes(t));""",
    """  const aoe: DefenderType[] = (['tesla', 'ember', 'flame', 'mortar'] as DefenderType[]).filter((t) => D.includes(t));""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """// the Flamethrower the second (S-152), the Harpoon Gun the third (S-163), the Laser Turret the fourth (S-169).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser'
);""", """// the Flamethrower the second (S-152), the Harpoon Gun the third (S-163), the Laser Turret the fourth (S-169), the
// Tide Mortar the fifth (S-183).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar'
);""")

if STAND_IN:
    P = 'src/game/sprites.ts'
    rep(P, """  | 'laser'
  | 'thornback'""", """  | 'laser'
  | 'mortar'
  | 'thornback'""")
    rep(P, """  | 'deeplurker'
  | 'warden';""", """  | 'deeplurker'
  | 'siren'
  | 'tiderunner'
  | 'warden';""")
    rep(P, """  laser: '/src/assets/images/sprite_laser_turret_1796956696480.jpg',
""", """  laser: '/src/assets/images/sprite_laser_turret_1796956696480.jpg',
  mortar: '/src/assets/images/sprite_harpoon_gun_1796921119202.jpg',
""")
    rep(P, """  deeplurker: '/src/assets/images/sprite_deep_lurker_1796956922219.jpg',
""", """  deeplurker: '/src/assets/images/sprite_deep_lurker_1796956922219.jpg',
  siren: '/src/assets/images/sprite_mirror_crab_1796956833380.jpg',
  tiderunner: '/src/assets/images/sprite_reef_crab_1796921121809.jpg',
""")
print('patched', 'with stand-in sprites' if STAND_IN else '')
