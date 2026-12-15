# S-248 (Claude, Dec 15, W5-L2 stage 2): the Rocket Launcher. A rocket follows its target, on the ground or in the air,
# and bursts; every creature in the blast takes physical damage (armor counts). Bunker Buster also takes armor off.
# Game engine, Balance Lab, Spanish, Lab lists, sprite. Swarm Rockets is listed and locked ("Opens in World 6"); its
# three rockets are built with World 6. No level offers the tower yet (S-251 adds it to Lava Steps).
# Usage: python3 -I s248a_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'net'
  | 'cryo';

export interface DefenderDef {""", """  | 'net'
  | 'cryo'
  | 'rocket';

export interface DefenderDef {""")
rep(L, """        desc: 'A big frost shot that hits one spot hard.',
        cost: 215,
        stats: { dmg: 148.3, range: 10.5, rate: 0.55, splash: 1.4, slow: 0.5 },
      },
    },
  },
};
""", """        desc: 'A big frost shot that hits one spot hard.',
        cost: 215,
        stats: { dmg: 148.3, range: 10.5, rate: 0.55, splash: 1.4, slow: 0.5 },
      },
    },
  },
  // S-248: Rocket Launcher (World 5 Level 2). Fires a rocket that follows its target, ground or air, and bursts: every
  // creature within the splash takes physical damage (armor counts). Bunker Buster also takes armor off for
  // armorShred seconds. The planned numbers (Power Plan, locked Dec 9). Swarm Rockets opens in World 6 (SPEC_OPENS_IN);
  // its three rockets (multi) are built then. The Balance Lab fights it as an Ember Cannon (behavior 'ember') with
  // physical damage. Do not change without Claude.
  rocket: {
    id: 'rocket',
    name: 'Rocket Launcher',
    shortName: 'Rocket',
    desc: 'Fires a rocket that chases its target, on the ground or in the air, and bursts.',
    kind: 'tower',
    cost: 155,
    up: [105, 155],
    behavior: 'ember',
    damageType: 'physical',
    levels: [
      { dmg: 31.2, range: 11.0, rate: 0.6, splash: 2.2 },
      { dmg: 45.0, range: 11.0, rate: 0.6, splash: 2.2 },
      { dmg: 62.5, range: 11.0, rate: 0.6, splash: 2.2 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Swarm Rockets',
        desc: 'Fires three rockets at once.',
        cost: 220,
        stats: { dmg: 36.8, range: 11.5, rate: 0.6, splash: 2.2, multi: 3 },
      },
      b: {
        id: 'b',
        name: 'Bunker Buster',
        desc: 'A heavy rocket that cracks armor for a moment.',
        cost: 220,
        stats: { dmg: 119.5, range: 11.5, rate: 0.5, splash: 1.6, armorShred: 3 },
      },
    },
  },
};
""")
rep(L, """  cryo: 'World 6',
};""", """  cryo: 'World 6',
  rocket: 'World 6',
};""")
rep(L, """  'net',
  'cryo',
];
""", """  'net',
  'cryo',
  'rocket',
];
""")

S = 'src/balance/sim.ts'
rep(S, """              // S-235: a frost shell (the Cryo Cannon) also slows, as in the game.
              chill: defCfg.damageType === 'frost' ? st.slow : undefined,
            });""", """              // S-235: a frost shell (the Cryo Cannon) also slows, as in the game.
              chill: defCfg.damageType === 'frost' ? st.slow : undefined,
              // S-248: a Bunker Buster rocket takes armor off, as in the game.
              armorShred: st.armorShred,
            });""")
rep(S, """              this.damageCreature(cr, p.dmg, { damageType: 'fire' });
              // S-235: the Cryo Cannon's slow (ground creatures only; CRYO_RULES).""", """              this.damageCreature(cr, p.dmg, { damageType: 'fire', armorShred: p.armorShred });
              // S-235: the Cryo Cannon's slow (ground creatures only; CRYO_RULES).""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame' | 'mortar' | 'cryo';""",
    """  kind: 'arrow' | 'ember' | 'acid' | 'foam' | 'flak' | 'flame' | 'mortar' | 'cryo' | 'rocket';""")
rep(E, """      } else if (def.type === 'flak') {
""", """      } else if (def.type === 'rocket') {
        // S-248 Rocket Launcher: ground and air. The rocket follows its target and bursts where it arrives. The timing
        // matches the Balance Lab (an Ember Cannon shot).
        def.cd -= dt * rateBoost;
        if (def.cd <= 0) {
          const rangePx = (st.range || 11) * this.RANGE_UNIT_PX;
          const inRange = this.sortTargetsByPriority(
            this.creatures.filter(
              (cr) =>
                cr.alive &&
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
              kind: 'rocket',
              sourceDef: def,
              sx: def.pad.x,
              sy: def.pad.y - 62,
              x: def.pad.x,
              y: def.pad.y - 62,
              tx: target.x,
              ty: target.y - 22,
              target,
              progress: 0,
              duration: Math.max(0.28, Math.min(0.58, Math.hypot(target.x - def.pad.x, target.y - def.pad.y) / 560)),
              // S-248 look: AI Studio may restyle (the arc and the rocket color)
              arcHeight: 46,
              dmg: st.dmg || 31.2,
              splashRadius: (st.splash || 2.2) * this.RANGE_UNIT_PX,
              armorShred: st.armorShred,
              color: def.spec === 'b' ? '#f97316' : '#e2e8f0',
            });
            this.spawnBurst(def.pad.x, def.pad.y - 62, '#fdba74', 6);
            sound.sfx('cannonFire', 55);
          }
        }
      } else if (def.type === 'flak') {
""")
rep(E, """        } else if (p.kind === 'cryo') {
          // S-235: the frost shell lands.""", """        } else if (p.kind === 'rocket') {
          // S-248: the rocket bursts. Every creature within the splash, ground or air, takes physical damage.
          const r = p.splashRadius || 0;
          const cx = p.tx;
          const cy = p.ty + 22;
          // S-248 look: AI Studio may restyle (the burst)
          this.spawnExplosion(p.tx, p.ty, Math.max(34, r * 0.7), 'fire', { shake: 0, light: true });
          this.rings.push({
            x: p.tx,
            y: p.ty,
            r0: 8,
            r1: r,
            color: '#fdba74',
            lineWidth: 5,
            age: 0,
            life: 0.4,
            fillAlpha: 0.18,
          });
          for (const cr of this.creatures) {
            if (!cr.alive) continue;
            if (Math.hypot(cr.x - cx, cr.y - cy) <= r) {
              this.damageCreature(cr, p.dmg, {
                damageType: 'physical',
                armorShred: p.armorShred,
                source: 'rocket',
                sourceDef: p.sourceDef,
              });
            }
          }
          sound.sfx('explosion', 55);
        } else if (p.kind === 'cryo') {
          // S-235: the frost shell lands.""")
rep(E, """ || this.buildSel === 'cryo'""", """ || this.buildSel === 'cryo' || this.buildSel === 'rocket'""")
rep(E, """ || def.type === 'mortar' || def.type === 'cryo'""", """ || def.type === 'mortar' || def.type === 'cryo' || def.type === 'rocket'""")
rep(E, """      if (p.kind === 'cryo') {
        // S-235 / S-241 look:""", """      if (p.kind === 'rocket') {
        // S-248 look: AI Studio may restyle (a small rocket pointing where it flies, with a short flame tail)
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(Math.atan2(p.ty - p.y, p.tx - p.x));
        ctx.fillStyle = '#fbbf24';
        ctx.beginPath();
        ctx.moveTo(-10, -3);
        ctx.lineTo(-20, 0);
        ctx.lineTo(-10, 3);
        ctx.fill();
        ctx.fillStyle = p.color;
        ctx.strokeStyle = '#7c2d12';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(14, 0);
        ctx.lineTo(5, -5);
        ctx.lineTo(-10, -5);
        ctx.lineTo(-10, 5);
        ctx.lineTo(5, 5);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
        ctx.restore();
        continue;
      }

      if (p.kind === 'cryo') {
        // S-235 / S-241 look:""")

rep('src/components/BattleHUD.tsx', "'mortar', 'cryo'].includes(snap.selectedDef.type)", "'mortar', 'cryo', 'rocket'].includes(snap.selectedDef.type)")

P = 'src/game/sprites.ts'
rep(P, """  | 'cryo'
""", """  | 'cryo'
  | 'rocket'
""")
rep(P, """  cryo: '/src/assets/images/sprite_cryo_cannon_1797305271622.jpg',
""", """  cryo: '/src/assets/images/sprite_cryo_cannon_1797305271622.jpg',
  rocket: '/src/assets/images/sprite_rocket_launcher_1797364207663.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  cryo: 'b',
};""", """  cryo: 'b',
  rocket: 'b',
};""")
rep(T, """'mortar', 'cryo', 'archer'];""", """'mortar', 'cryo', 'rocket', 'archer'];""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """the Cryo Cannon the eighth (S-235; the Net Boat was the seventh).""", """the Cryo Cannon the eighth (S-235; the Net Boat was the seventh), the Rocket Launcher the ninth (S-248).""")
rep(PL, """  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog' && t !== 'net' && t !== 'cryo'
);""", """  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog' && t !== 'net' && t !== 'cryo' && t !== 'rocket'
);""")

ES = 'src/data/ellSpanish.ts'
rep(ES, """        nameEs: 'Lanza de Hielo',
        descEs: 'Un gran disparo de escarcha que golpea fuerte en un solo punto.',
      },
    },
  },
};""", """        nameEs: 'Lanza de Hielo',
        descEs: 'Un gran disparo de escarcha que golpea fuerte en un solo punto.',
      },
    },
  },
  // S-248 (Claude, Dec 15). New lines for the Spanish teacher review.
  rocket: {
    nameEs: 'Lanzacohetes',
    descEs: 'Dispara un cohete que persigue a su objetivo, en la tierra o en el aire, y explota.',
    spec: {
      a: {
        nameEs: 'Enjambre de Cohetes',
        descEs: 'Dispara tres cohetes a la vez.',
      },
      b: {
        nameEs: 'Rompebúnkeres',
        descEs: 'Un cohete pesado que rompe la armadura por un momento.',
      },
    },
  },
};""")
print('S-248 applied')
