# S-235 (Claude, Dec 15, W5-L1 stage 2): the Cryo Cannon. A ground-only shell tower with frost damage; every ground
# creature in the blast is slowed 50% for 1 second (CRYO_RULES). Game engine, Balance Lab, Spanish, Lab lists, sprite.
# Deep Freeze is listed and locked ("Opens in World 6"); its ice lock is built with World 6. No level offers the
# tower yet (S-238 adds it to Cinder Gate).
# Usage: python3 -I s235_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'fog'
  | 'net';

export interface DefenderDef {""", """  | 'fog'
  | 'net'
  | 'cryo';

export interface DefenderDef {""")
rep(L, """        name: 'Barbed Nets',
        desc: 'Nets that hurt.',
        cost: 145,
        stats: { range: 8.5, slow: 0.5, dps: 10 },
      },
    },
  },
};
""", """        name: 'Barbed Nets',
        desc: 'Nets that hurt.',
        cost: 145,
        stats: { range: 8.5, slow: 0.5, dps: 10 },
      },
    },
  },
  // S-235: Cryo Cannon (World 5 Level 1). Ground only. Lobs a frost shell: every ground creature in the blast takes
  // frost damage (a creature with slow resist takes less) and is slowed by `slow` for CRYO_RULES.slowSeconds. The
  // planned numbers (Power Plan, locked Dec 9). Deep Freeze opens in World 6 (SPEC_OPENS_IN); its ice lock
  // (freezeEvery, freezeTime) is built then. The Balance Lab fights it as an Ember Cannon (behavior 'ember') with
  // frost damage and the same slow. Do not change without Claude.
  cryo: {
    id: 'cryo',
    name: 'Cryo Cannon',
    shortName: 'Cryo',
    desc: 'Shoots frost that hurts and slows a ground beast. Frost stops a slug from healing.',
    kind: 'tower',
    cost: 150,
    up: [100, 150],
    groundOnly: true,
    behavior: 'ember',
    damageType: 'frost',
    levels: [
      { dmg: 40.6, range: 9.5, rate: 0.6, splash: 2.4, slow: 0.5 },
      { dmg: 58.4, range: 9.5, rate: 0.6, splash: 2.4, slow: 0.5 },
      { dmg: 81.2, range: 9.5, rate: 0.6, splash: 2.4, slow: 0.5 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Deep Freeze',
        desc: 'Locks a beast in ice for a moment.',
        cost: 215,
        stats: { dmg: 87.5, range: 10.0, rate: 0.6, splash: 3.0, slow: 0.5, freezeEvery: 5, freezeTime: 1.2 },
      },
      b: {
        id: 'b',
        name: 'Ice Lance',
        desc: 'A big frost shot that hits one spot hard.',
        cost: 215,
        stats: { dmg: 148.3, range: 10.5, rate: 0.55, splash: 1.4, slow: 0.5 },
      },
    },
  },
};

// S-235 (Claude, W5-L1 brief): how long a Cryo Cannon shell slows the ground creatures in its blast. A creature with
// slow resist is slowed less and for a shorter time (the Frost Totem's rule); a frostproof creature is never slowed.
// The game engine and the Balance Lab both read this. Do not change without Claude.
export const CRYO_RULES = {
  slowSeconds: 1.0,
} as const;
""")
rep(L, """  laser: 'World 5',
  mortar: 'World 5',
};""", """  laser: 'World 5',
  mortar: 'World 5',
  cryo: 'World 6',
};""")
rep(L, """  'fog',
  'net',
];
""", """  'fog',
  'net',
  'cryo',
];
""")

S = 'src/balance/sim.ts'
rep(S, """  FORGE_CONFIG,
  FROSTFANG_RULES,
  HARPOON_RULES,""", """  FORGE_CONFIG,
  CRYO_RULES,
  FROSTFANG_RULES,
  HARPOON_RULES,""")
rep(S, """  foamSlow?: number;
  burnDps?: number;
  owner?: DefenderRuntime;
}""", """  foamSlow?: number;
  burnDps?: number;
  // S-235: a Cryo Cannon shell slows the ground creatures in its blast by this share.
  chill?: number;
  owner?: DefenderRuntime;
}""")
rep(S, """              dmg: st.dmg || 22,
              // S-144: an air-only cannon with no splash (Seeker Flak) hits one target, as in the game.
              splashRadius: (st.splash || (defCfg.airOnly ? 0 : 2.3)) * RANGE_UNIT_PX,
            });""", """              dmg: st.dmg || 22,
              // S-144: an air-only cannon with no splash (Seeker Flak) hits one target, as in the game.
              splashRadius: (st.splash || (defCfg.airOnly ? 0 : 2.3)) * RANGE_UNIT_PX,
              // S-235: a frost shell (the Cryo Cannon) also slows, as in the game.
              chill: defCfg.damageType === 'frost' ? st.slow : undefined,
            });""")
rep(S, """        if (p.kind === 'ember' && p.splashRadius) {
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (within(cr.x - p.tx, cr.y - p.ty, p.splashRadius)) {
              this.damageCreature(cr, p.dmg, { damageType: 'fire' });
            }""", """        if (p.kind === 'ember' && p.splashRadius) {
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (within(cr.x - p.tx, cr.y - p.ty, p.splashRadius)) {
              this.damageCreature(cr, p.dmg, { damageType: 'fire' });
              // S-235: the Cryo Cannon's slow (ground creatures only; CRYO_RULES).
              if (p.chill && cr.alive && !this.isCreatureFlying(cr) && !cr.cfg.frostproof) {
                const resist = cr.cfg.slowResist || 0;
                const mult = 1 - p.chill * (1 - resist);
                if (mult < cr.slowMult) cr.slowMult = mult;
                cr.slowTimer = Math.max(cr.slowTimer, CRYO_RULES.slowSeconds * (1 - resist * 0.5));
              }
            }""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """  specOpensLabel,
  FROSTFANG_RULES,
  LEVIATHAN_RULES,""", """  specOpensLabel,
  CRYO_RULES,
  FROSTFANG_RULES,
  LEVIATHAN_RULES,""")
rep(E, """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame' | 'mortar';
  sourceDef?: DefenderRuntime;""", """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame' | 'mortar' | 'cryo';
  // S-235: a Cryo Cannon shell slows the ground creatures in its blast by this share.
  chill?: number;
  sourceDef?: DefenderRuntime;""")
rep(E, """              color: '#475569',
            });
            this.spawnBurst(def.pad.x, def.pad.y - 62, '#cbd5e1', 6);
            sound.sfx('cannonFire', 70);
          }
        }
      } else if (def.type === 'flak') {""", """              color: '#475569',
            });
            this.spawnBurst(def.pad.x, def.pad.y - 62, '#cbd5e1', 6);
            sound.sfx('cannonFire', 70);
          }
        }
      } else if (def.type === 'cryo') {
        // S-235 Cryo Cannon: ground only. Lobs a frost shell; every ground creature within the splash where it lands
        // takes frost damage and is slowed. The timing matches the Balance Lab (an Ember Cannon shot).
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 9.5) * this.RANGE_UNIT_PX;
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
            def.cd = 1 / (st.rate || 0.6);
            def.recoil = 0.8;
            def.facingLeft = target.x < def.pad.x;
            this.projectiles.push({
              kind: 'cryo',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 58,
              x: def.pad.x,
              y: def.pad.y - 58,
              tx: target.x,
              ty: target.y - 16,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              // S-235 look: AI Studio may restyle (the arc and the shell color)
              arcHeight: 82,
              dmg: st.dmg || 40.6,
              splashRadius: (st.splash || 2.4) * this.RANGE_UNIT_PX,
              chill: st.slow || 0,
              color: def.spec === 'b' ? '#e0f2fe' : '#7dd3fc',
            });
            this.spawnBurst(def.pad.x, def.pad.y - 58, '#bae6fd', 6);
            sound.sfx('cannonFire', 55);
          }
        }
      } else if (def.type === 'flak') {""")
rep(E, """        p.ty = p.target.y - (p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' || p.kind === 'flame' || p.kind === 'mortar' ? 14 : p.kind === 'flak' ? 34 : 22);""",
    """        p.ty = p.target.y - (p.kind === 'ember' || p.kind === 'acid' || p.kind === 'foam' || p.kind === 'flame' || p.kind === 'mortar' || p.kind === 'cryo' ? 14 : p.kind === 'flak' ? 34 : 22);""")
rep(E, """              this.damageCreature(cr, p.dmg, { damageType: 'physical', source: 'mortar', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 60);
        } else if (p.kind === 'flame') {""", """              this.damageCreature(cr, p.dmg, { damageType: 'physical', source: 'mortar', sourceDef: p.sourceDef });
            }
          }
          sound.sfx('explosion', 60);
        } else if (p.kind === 'cryo') {
          // S-235: the frost shell lands. Ground creatures within the splash take frost damage and are slowed
          // (CRYO_RULES); fliers take nothing.
          const r = p.splashRadius || 0;
          // S-235 look: AI Studio may restyle (a pale blue frost ring and ice specks)
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: 10,
            r1: r * 1.05,
            color: '#7dd3fc',
            lineWidth: 6,
            age: 0,
            life: 0.45,
            fillAlpha: 0.22,
          });
          if (!this.isCalmMotion()) this.spawnBurst(p.tx, p.ty, '#e0f2fe', 10);
          for (const cr of this.creatures) {
            if (!cr.alive || this.isFlying(cr)) continue;
            if (Math.hypot(cr.x - p.tx, cr.y - p.ty) <= r) {
              this.damageCreature(cr, p.dmg, { damageType: 'frost', source: 'cryo', sourceDef: p.sourceDef });
              if (p.chill && cr.alive && !CREATURES[cr.type].frostproof) {
                const resist = CREATURES[cr.type].slowResist || 0;
                const mult = 1 - p.chill * (1 - resist);
                if (mult < cr.slowMult) cr.slowMult = mult;
                cr.slowTimer = Math.max(cr.slowTimer, CRYO_RULES.slowSeconds * (1 - resist * 0.5));
              }
            }
          }
          sound.sfx('explosion', 40);
        } else if (p.kind === 'flame') {""")
rep(E, """            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak' || this.buildSel === 'flame' || this.buildSel === 'mortar'""",
    """            : this.buildSel === 'ember' || this.buildSel === 'acid' || this.buildSel === 'foam' || this.buildSel === 'flak' || this.buildSel === 'flame' || this.buildSel === 'mortar' || this.buildSel === 'cryo'""")
rep(E, """        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak' || def.type === 'flame' || def.type === 'mortar'""",
    """        : def.type === 'ember' || def.type === 'acid' || def.type === 'foam' || def.type === 'flak' || def.type === 'flame' || def.type === 'mortar' || def.type === 'cryo'""")
rep(E, """      if (p.kind === 'mortar') {
        // S-183 look: AI Studio may restyle (a dark round shell)""", """      if (p.kind === 'cryo') {
        // S-235 look: AI Studio may restyle (a pale blue round frost shell)
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.fillStyle = p.color;
        ctx.strokeStyle = '#0369a1';
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.arc(0, 0, 8, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();
        ctx.restore();
        continue;
      }

      if (p.kind === 'mortar') {
        // S-183 look: AI Studio may restyle (a dark round shell)""")

H = 'src/components/BattleHUD.tsx'
rep(H, """'flak', 'flame', 'harpoon', 'laser', 'mortar'].includes(snap.selectedDef.type)""",
    """'flak', 'flame', 'harpoon', 'laser', 'mortar', 'cryo'].includes(snap.selectedDef.type)""")

P = 'src/game/sprites.ts'
rep(P, """  | 'fog'
  | 'net'
  | 'thornback'""", """  | 'fog'
  | 'net'
  | 'cryo'
  | 'thornback'""")
rep(P, """  net: '/src/assets/images/sprite_net_boat_1797142475609.jpg',
""", """  net: '/src/assets/images/sprite_net_boat_1797142475609.jpg',
  cryo: '/src/assets/images/sprite_cryo_cannon_1797305271622.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  fog: 'b',
  net: 'a',
};""", """  fog: 'b',
  net: 'a',
  cryo: 'b',
};""")
rep(T, """'harpoon', 'laser', 'mortar', 'archer'];""", """'harpoon', 'laser', 'mortar', 'cryo', 'archer'];""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """// Tide Mortar the fifth (S-183), the Poison Fog the sixth (S-198).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog' && t !== 'net'
);""", """// Tide Mortar the fifth (S-183), the Poison Fog the sixth (S-198), the Cryo Cannon the eighth (S-235; the Net Boat was the seventh).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog' && t !== 'net' && t !== 'cryo'
);""")

ES = 'src/data/ellSpanish.ts'
rep(ES, """        nameEs: 'Redes de Púas',
        descEs: 'Redes que hacen daño.',
      },
    },
  },
};""", """        nameEs: 'Redes de Púas',
        descEs: 'Redes que hacen daño.',
      },
    },
  },
  // S-235 (Claude, Dec 15). New lines for the Spanish teacher review.
  cryo: {
    nameEs: 'Cañón Criogénico',
    descEs: 'Lanza escarcha que hiere y frena a una bestia de tierra. La escarcha no deja que una babosa se cure.',
    spec: {
      a: {
        nameEs: 'Congelación Profunda',
        descEs: 'Encierra a una bestia en hielo por un momento.',
      },
      b: {
        nameEs: 'Lanza de Hielo',
        descEs: 'Un gran disparo de escarcha que golpea fuerte en un solo punto.',
      },
    },
  },
};""")
print('S-235 applied')

# The Cryo Cannon is a damage tower that also slows: its card and the Level Report count its kills, in the game and
# in the Lab's report. Every other tower counts what it counted before.
M = 'src/lib/metrics.ts'
rep(M, """  const base = DEFENDERS[type]?.levels[0];
  if (!base) return 'kills';
  if ((base.hold ?? 0) > 0) return 'held';""", """  const base = DEFENDERS[type]?.levels[0];
  if (!base) return 'kills';
  // S-235: the Cryo Cannon slows, but it is a damage tower: it counts kills.
  if (type === 'cryo') return 'kills';
  if ((base.hold ?? 0) > 0) return 'held';""")
rep(S, """    const base = this.getDefenderDef(type)?.levels[0];
    if (!base) return 'kills';
    if ((base.hold ?? 0) > 0) return 'held';""", """    const base = this.getDefenderDef(type)?.levels[0];
    if (!base) return 'kills';
    // S-235: the Cryo Cannon slows, but it is a damage tower: it counts kills.
    if (type === 'cryo') return 'kills';
    if ((base.hold ?? 0) > 0) return 'held';""")
print('S-235 kills rule applied')
