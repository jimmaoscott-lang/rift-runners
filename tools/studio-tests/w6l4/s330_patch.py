"""S-330 (Claude, Dec 20): Missile Silo, Airship and Hornet Drone (with its jam), in the game and the Balance Lab.
Apply once to a scratch Studio copy after S-326 and S-327. Usage: python3 -I s330_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'sonic'\n  | 'radar';", "  | 'sonic'\n  | 'radar'\n  | 'missile';")
rep(R, L, "  | 'cloudray'\n  | 'stormmech';", "  | 'cloudray'\n  | 'stormmech'\n  | 'airship'\n  | 'gundrone';")
rep(R, L, """  splitsInto?: { type: CreatureType; count: number };
  // S-152B: Frost Witch.""", """  splitsInto?: { type: CreatureType; count: number };
  /** S-330: the Hornet Drone. Every `every` seconds it jams the closest tower (kind 'tower', never a road defender)
   *  within `range` (tower reach units) for `seconds`; a jammed tower does nothing. JAM in the game and the Lab. */
  jam?: { range: number; every: number; seconds: number };
  // S-152B: Frost Witch.""")
rep(R, L, """        stats: { dmg: 60, range: 12.0, rate: 0.9 },
      },
    },
  },
};
""", """        stats: { dmg: 60, range: 12.0, rate: 0.9 },
      },
    },
  },
  // S-330: Missile Silo (World 6 Level 4). Whole-map reach (30), a slow shot and a big blast, ground and air, plain
  // damage (a metal coat cuts it, a blast passes a shell). It fires the Rocket Launcher's rocket code with its own
  // numbers and look. It cannot aim at a hidden Cloud Ray until a Radar Tower or a Sentinel Lens sees it. Both
  // specialties open with the tower. The planned numbers (Power Plan, locked Dec 9). The Balance Lab fights it as an
  // Ember Cannon shot (behavior 'ember'), as it does the Rocket Launcher. Do not change without Claude.
  missile: {
    id: 'missile',
    name: 'Missile Silo',
    shortName: 'Missile',
    desc: 'Set it far from the road. It can hit a target at the far end of the map. It is slow, but the blast is big.',
    kind: 'tower',
    cost: 200,
    up: [135, 200],
    behavior: 'ember',
    damageType: 'physical',
    levels: [
      { dmg: 72, range: 30.0, rate: 0.3, splash: 2.4 },
      { dmg: 103.7, range: 30.0, rate: 0.3, splash: 2.4 },
      { dmg: 144, range: 30.0, rate: 0.3, splash: 2.4 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Cluster Missiles',
        desc: 'A wide blast. It can hit a whole pack.',
        cost: 270,
        stats: { dmg: 144, range: 30.0, rate: 0.3, splash: 3.6 },
      },
      b: {
        id: 'b',
        name: 'Bunker Missiles',
        desc: 'A huge blast for a giant target.',
        cost: 270,
        stats: { dmg: 271.1, range: 30.0, rate: 0.27, splash: 1.8 },
      },
    },
  },
};
""")
rep(R, L, "  'sonic',\n  'radar',\n];", "  'sonic',\n  'radar',\n  'missile',\n];")
rep(R, L, """    armor: 0.35,
    electricResist: 1,
  },
};""", """    armor: 0.35,
    electricResist: 1,
  },
  // S-330: World 6 Level 4 creatures, the planned numbers (Power Plan, locked Dec 9). The Airship flies, is slow and
  // has a metal coat (30% off every hit); when it is shot down, 3 Jet Troopers drop out where it was (the split rule).
  // The Hornet Drone (planned id gundrone; Mr. Scott named it Dec 20) flies fast and jams the closest tower beside the
  // road for 2 seconds every 6 (jam; Mr. Scott said yes Dec 20). Do not change without Claude.
  airship: {
    id: 'airship',
    name: 'Airship',
    hp: 1300,
    speed: 0.6,
    anchor: 6,
    shards: 25,
    hit: 18,
    size: 1.2,
    flying: true,
    armor: 0.3,
    splitsInto: { type: 'jettrooper', count: 3 },
  },
  gundrone: {
    id: 'gundrone',
    name: 'Hornet Drone',
    hp: 220,
    speed: 1.6,
    anchor: 2,
    shards: 6,
    hit: 18,
    size: 1.0,
    flying: true,
    jam: { range: 3.5, every: 6, seconds: 2 },
  },
};""")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, """  /** S-152B Frost Breath: seconds this tower stays frozen (it does nothing while frozen). */
  frozenTimer?: number;
""", """  /** S-152B Frost Breath: seconds this tower stays frozen (it does nothing while frozen). */
  frozenTimer?: number;
  /** S-330 Hornet Drone jam: seconds this tower stays jammed (it does nothing while jammed). */
  jamTimer?: number;
""")
# The jam: same rule as the Balance Lab (sim.ts). Placed before the Frostfang Wyrm in the creature ability chain.
rep(R, E, """      } else if (cr.type === 'frostwyrm') {
        // S-152B The Frostfang Wyrm. Frost Breath""", """      } else if (crCfg.jam) {
        // S-330 Hornet Drone: every jam.every seconds it jams the closest tower (kind 'tower', never a road defender)
        // within jam.range for jam.seconds. It skips a tower that is already jammed or frozen. If no tower is in reach
        // it tries again next frame. Same rule as the Balance Lab.
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          const jam = crCfg.jam;
          const reach = jam.range * this.RANGE_UNIT_PX;
          let best: DefenderRuntime | null = null;
          let bestD = Infinity;
          for (const d of this.defenders) {
            if (DEFENDERS[d.type]?.kind !== 'tower' || (d.jamTimer || 0) > 0 || (d.frozenTimer || 0) > 0) continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bestD) {
              bestD = dd;
              best = d;
            }
          }
          if (best) {
            best.jamTimer = jam.seconds;
            cr.abilityCd = jam.every;
            // S-330 look: AI Studio may restyle (a short pale yellow ring on the tower; no flashing)
            this.rings.push({
              x: best.pad.x,
              y: best.pad.y - 30,
              r0: this.isCalmMotion() ? 40 : 8,
              r1: 40,
              color: '#fde047',
              lineWidth: 3,
              age: 0,
              life: 0.4,
              fillAlpha: 0.12,
              still: this.isCalmMotion(),
            });
          }
        }
      } else if (cr.type === 'frostwyrm') {
        // S-152B The Frostfang Wyrm. Frost Breath""")
rep(R, E, """      // S-152B Frost Breath: a frozen tower does nothing until it thaws.
      if ((def.frozenTimer || 0) > 0) {
        def.frozenTimer = Math.max(0, (def.frozenTimer || 0) - dt);
        continue;
      }
""", """      // S-152B Frost Breath: a frozen tower does nothing until it thaws.
      if ((def.frozenTimer || 0) > 0) {
        def.frozenTimer = Math.max(0, (def.frozenTimer || 0) - dt);
        continue;
      }
      // S-330 Hornet Drone: a jammed tower does nothing until the jam ends.
      if ((def.jamTimer || 0) > 0) {
        def.jamTimer = Math.max(0, (def.jamTimer || 0) - dt);
        continue;
      }
""")
rep(R, E, """      } else if (def.type === 'rocket') {
        // S-248 Rocket Launcher""", """      } else if (def.type === 'rocket' || def.type === 'missile') {
        // S-330: the Missile Silo fires this same code with its own numbers (whole-map reach) and a higher arc.
        // S-248 Rocket Launcher""")
rep(R, E, """                arcHeight: (def.spec === 'b' ? 38 : 48) + (rocketTargets.length > 1 ? (ri - (rocketTargets.length - 1) / 2) * 12 : 0),""",
"""                arcHeight: def.type === 'missile'
                  ? def.spec === 'b' ? 78 : 92
                  : (def.spec === 'b' ? 38 : 48) + (rocketTargets.length > 1 ? (ri - (rocketTargets.length - 1) / 2) * 12 : 0),""")
rep(R, E, """                color: def.spec === 'b' ? '#ea580c' : '#94a3b8',
              });
            });""", """                color: def.type === 'missile' ? (def.spec === 'b' ? '#dc2626' : '#e2e8f0') : def.spec === 'b' ? '#ea580c' : '#94a3b8',
              });
            });""")
rep(R, E, """                armorShred: p.armorShred,
                source: 'rocket',
                sourceDef: p.sourceDef,""", """                armorShred: p.armorShred,
                // S-330: book a Missile Silo's kills to the Silo.
                source: p.sourceDef?.type === 'missile' ? 'missile' : 'rocket',
                sourceDef: p.sourceDef,""")
rep(R, E, "this.buildSel === 'cryo' || this.buildSel === 'rocket' || this.buildSel === 'plasma'",
    "this.buildSel === 'cryo' || this.buildSel === 'rocket' || this.buildSel === 'missile' || this.buildSel === 'plasma'")
rep(R, E, "def.type === 'cryo' || def.type === 'rocket' || def.type === 'plasma'",
    "def.type === 'cryo' || def.type === 'rocket' || def.type === 'missile' || def.type === 'plasma'")
# The jammed tower's look: dimmed, with a small badge and the word "Jam", so color is never the only sign.
rep(R, E, """    for (const def of this.defenders) {
      if (!((def.frozenTimer || 0) > 0)) continue;""", """    // S-330 look: AI Studio may restyle (a jammed tower is dimmed and wears a small badge with the word "Jam"; no flashing)
    for (const def of this.defenders) {
      if (!((def.jamTimer || 0) > 0)) continue;
      const x = def.pad.x;
      const y = def.pad.y;
      ctx.save();
      ctx.fillStyle = 'rgba(15, 23, 42, 0.45)';
      ctx.beginPath();
      ctx.ellipse(x, y - 40, 30, 46, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = '#facc15';
      ctx.strokeStyle = '#0f172a';
      ctx.lineWidth = 2;
      this.roundRect(ctx, x - 22, y - 104, 44, 20, 6);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = '#0f172a';
      ctx.font = 'bold 13px Lexend, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('Jam', x, y - 94);
      ctx.restore();
    }
    for (const def of this.defenders) {
      if (!((def.frozenTimer || 0) > 0)) continue;""")

# Balance Lab: the same jam rule (it reuses the Frostfang Wyrm's frozenUntil, so a jammed tower does nothing).
SIM = 'src/balance/sim.ts'
rep(R, SIM, "      } else if (cr.type === 'frostwyrm') {\n", """      } else if (cr.cfg.jam) {
        // S-330 Hornet Drone: the same rule as the game. It jams the closest tower (kind 'tower', never a road
        // defender) within jam.range for jam.seconds, every jam.every seconds, and skips a tower that is already stopped.
        cr.abilityCd -= dt;
        if (cr.abilityCd <= 0) {
          const jam = cr.cfg.jam;
          const reach = jam.range * RANGE_UNIT_PX;
          let best: DefenderRuntime | null = null;
          let bestD = Infinity;
          for (const d of this.defenders) {
            if (this.getDefenderDef(d.type)?.kind !== 'tower' || (d.frozenUntil || 0) > this.simClock) continue;
            const dd = Math.hypot(d.pad.x - cr.x, d.pad.y - cr.y);
            if (dd <= reach && dd < bestD) {
              bestD = dd;
              best = d;
            }
          }
          if (best) {
            best.frozenUntil = this.simClock + jam.seconds;
            cr.abilityCd = jam.every;
          }
        }
      } else if (cr.type === 'frostwyrm') {
""")

H = 'src/components/BattleHUD.tsx'
rep(R, H, "'drone', 'radar'].includes(snap.selectedDef.type)", "'drone', 'radar', 'missile'].includes(snap.selectedDef.type)")

S = 'src/game/sprites.ts'
rep(R, S, "  | 'cloudray'\n  | 'stormmech'\n", "  | 'cloudray'\n  | 'stormmech'\n  | 'missile'\n  | 'airship'\n  | 'gundrone'\n")
rep(R, S, "  stormmech: '/src/assets/images/sprite_storm_mech_1797726560912.jpg',\n",
    "  stormmech: '/src/assets/images/sprite_storm_mech_1797726560912.jpg',\n"
    "  missile: '/src/assets/images/sprite_missile_silo_1797795611966.jpg', // S-330\n"
    "  airship: '/src/assets/images/sprite_airship_1797795752833.jpg',\n"
    "  gundrone: '/src/assets/images/sprite_gun_drone_1797795899870.jpg', // the Hornet Drone\n")

T = 'src/balance/testPlans.ts'
rep(R, T, "  radar: 'a',\n", "  radar: 'a',\n  missile: 'a',\n")
rep(R, T, "  stormmech: ['frost', 'flame', 'rocket'],\n};",
    "  stormmech: ['frost', 'flame', 'rocket'],\n"
    "  // S-330: the Airship's card says hit it far from the base (the Silo reaches far); the Hornet's says it can not jam a trap.\n"
    "  airship: ['missile', 'rocket', 'drone'],\n  gundrone: ['spike', 'fog', 'shocktrap'],\n};")

P = 'src/balance/planned/plannedLevels.ts'
rep(R, P, "t !== 'sonic' && t !== 'radar'\n);", "t !== 'sonic' && t !== 'radar' && t !== 'missile'\n);")

I = 'src/data/intel.ts'
rep(R, I, "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-330 (Claude, W6-L4 brief). New Spanish lines for the Spanish teacher review.
  airship: {
    id: 'airship',
    does: 'A giant ship that can fly. It is slow and has a metal coat. Shoot it down, and each jet in it will drop to the road.',
    beats: 'Hit it far from the base.',
    esDoes: 'Una nave gigante que puede volar. Es lenta y tiene una capa de metal. Si la derribas, cada jet que lleva cae al camino.',
    esBeats: 'Golpéala lejos de la base.',
  },
  gundrone: {
    id: 'gundrone',
    does: 'A little robot that can fly fast. It will sting a cannon near the road and jam it for a moment.',
    beats: 'It can not jam a trap on the road.',
    esDoes: 'Un pequeño robot que vuela rápido. Pica un cañón cerca del camino y lo bloquea un momento.',
    esBeats: 'No puede bloquear una trampa en el camino.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, """        nameEs: 'Fijar Blanco',
        descEs: 'Un golpe fuerte a un solo blanco.',
      },
    },
  },
};""", """        nameEs: 'Fijar Blanco',
        descEs: 'Un golpe fuerte a un solo blanco.',
      },
    },
  },
  // S-330 (Claude). New lines for the Spanish teacher review.
  missile: {
    nameEs: 'Silo de Misiles',
    descEs: 'Ponlo lejos del camino. Puede golpear un blanco al otro extremo del mapa. Es lento, pero la explosión es grande.',
    spec: {
      a: {
        nameEs: 'Misiles de Racimo',
        descEs: 'Una explosión amplia. Puede golpear a todo un grupo.',
      },
      b: {
        nameEs: 'Misiles Antibúnker',
        descEs: 'Una explosión enorme para un blanco gigante.',
      },
    },
  },
};""")
print('S-330 applied')
