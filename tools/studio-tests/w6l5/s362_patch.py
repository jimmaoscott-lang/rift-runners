"""S-362 (Claude, Dec 22): Orbital Laser, Escort Gunship and the Skyport Overlord (Escort Call), in the game and the Lab.
Apply once to a scratch Studio copy after S-359 and S-360. Usage: python3 -I s362_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'radar'\n  | 'missile';", "  | 'radar'\n  | 'missile'\n  | 'orbital';")
rep(R, L, "  | 'airship'\n  | 'gundrone';", "  | 'airship'\n  | 'gundrone'\n  | 'gunship'\n  | 'overlord';")
rep(R, L, """        cost: 270,
        stats: { dmg: 271.1, range: 30.0, rate: 0.27, splash: 1.8 },
      },
    },
  },
};
""", """        cost: 270,
        stats: { dmg: 271.1, range: 30.0, rate: 0.27, splash: 1.8 },
      },
    },
  },
  // S-362: Orbital Laser (World 6 Level 5). A beam from the sky with whole-map reach (30), ground and air, laser damage
  // (it passes a shell, S-255; a metal coat cuts it). It holds one creature and burns harder with each hit (beamRamp, up
  // to 7 steps); a new target starts cold. It starts on "strong" so it aims at the boss. Sweeping Orbit's beam jumps to
  // up to three creatures close together (chain, chainRange). Both specialties open with the tower. The planned numbers
  // (Power Plan, locked Dec 9). The Balance Lab fights it as a Laser Turret (behavior 'tesla'). Do not change without Claude.
  orbital: {
    id: 'orbital',
    name: 'Orbital Laser',
    shortName: 'Orbital',
    desc: 'A beam from up high. It can hit a target at the far end of the map. Keep the beam on one target, and it will burn more and more. Aim it at the strong one to hit the overlord.',
    kind: 'tower',
    cost: 230,
    up: [155, 230],
    behavior: 'tesla',
    damageType: 'laser',
    levels: [
      { dmg: 11.9, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.5 },
      { dmg: 17.1, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.5 },
      { dmg: 23.7, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.5 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Sweeping Orbit',
        desc: 'The beam can jump from one target to the next, three in a row.',
        cost: 300,
        stats: { dmg: 23.7, range: 30.0, rate: 1.0, chain: 3, chainRange: 4.5, beamRamp: 0.5 },
      },
      b: {
        id: 'b',
        name: 'Focused Orbit',
        desc: 'One strong beam. It can melt the overlord.',
        cost: 300,
        stats: { dmg: 31.6, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.8 },
      },
    },
  },
};
""")
rep(R, L, "  'radar',\n  'missile',\n];", "  'radar',\n  'missile',\n  'orbital',\n];")
rep(R, L, """  freezeRange: 3,
  freezeSeconds: 2,
} as const;
""", """  freezeRange: 3,
  freezeSeconds: 2,
} as const;

// S-362 (Claude, W6-L5 brief; Mr. Scott, Dec 21): the Skyport Overlord's Escort Call. Under each of these shares of its
// health it sends out callCount Escort Gunships beside it. The game engine and the Balance Lab both read this. Do not
// change without Claude.
export const OVERLORD_RULES = {
  callAt: [0.66, 0.33],
  callCount: 2,
  callHp: 1,
} as const;

/** S-362: towers that start on "strong" (the biggest creature). Every other tower starts on "first". Game and Lab. */
export function startTargetMode(type: string): 'strong' | 'first' {
  return type === 'rail' || type === 'orbital' ? 'strong' : 'first';
}
""")
rep(R, L, """    flying: true,
    jam: { range: 3.5, every: 6, seconds: 2 },
  },
};""", """    flying: true,
    jam: { range: 3.5, every: 6, seconds: 2 },
  },
  // S-362: World 6 Level 5 creatures. The Escort Gunship flies and has a metal coat (40% off every hit), the planned
  // numbers (Power Plan, locked Dec 9). The Skyport Overlord is the World 6 boss: a metal coat, a shell (shielded, the
  // S-255 rule) and Escort Call (OVERLORD_RULES); no Golem or net can hold it. Health 3,600 from the smart plans (planned
  // 6,200; Mr. Scott said yes Dec 21). Do not change without Claude.
  gunship: {
    id: 'gunship',
    name: 'Escort Gunship',
    hp: 600,
    speed: 1.0,
    anchor: 4,
    shards: 14,
    hit: 18,
    size: 1.2,
    flying: true,
    armor: 0.4,
  },
  overlord: {
    id: 'overlord',
    name: 'The Skyport Overlord',
    hp: 3600,
    speed: 0.45,
    anchor: 18,
    shards: 130,
    hit: 18,
    size: 1.6,
    isBoss: true,
    slowResist: 0.6,
    gravityResist: 0.95,
    armor: 0.4,
    shielded: true,
    noHold: true,
  },
};""")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  ERUPTION_RULES,\n", "  ERUPTION_RULES,\n  OVERLORD_RULES,\n  startTargetMode,\n")
rep(R, E, "      targetMode: type === 'rail' ? 'strong' : 'first',", "      targetMode: startTargetMode(type),")
rep(R, E, """  beamStacks?: number;
  pullCd?: number;""", """  beamStacks?: number;
  /** S-362 Orbital Laser: the creatures under the sky beam right now (one, or up to three with Sweeping Orbit), for drawing. */
  skyBeamIds?: string[];
  pullCd?: number;""")
rep(R, E, """      } else if (cr.type === 'ashtitan') {
        // S-279 The Ashfall Titan. Eruption""", """      } else if (cr.type === 'overlord') {
        // S-362 The Skyport Overlord. Escort Call: under each share of its health in OVERLORD_RULES.callAt it sends out
        // callCount Escort Gunships beside it. Same rule as the Balance Lab.
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, OVERLORD_RULES.callCount);
        if (k < OVERLORD_RULES.callAt.length && frac < OVERLORD_RULES.callAt[k]) {
          cr.summonsUsed += OVERLORD_RULES.callCount;
          for (let j = 0; j < OVERLORD_RULES.callCount; j++) {
            this.spawnCreature('gunship', OVERLORD_RULES.callHp, Math.max(0.01, cr.s - 0.02), (j - 0.5) * 22, false, cr.pathIdx);
          }
          // S-362 look: AI Studio may restyle (no flashing)
          this.spawnBurst(cr.x, cr.y - 60, '#93c5fd', 14);
          this.spawnFloatingText(cr.x, cr.y - 124, 'ESCORT CALL!', '#bfdbfe', 1.1);
        }
      } else if (cr.type === 'ashtitan') {
        // S-279 The Ashfall Titan. Eruption""")
rep(R, E, """            : cr.type === 'ashtitan'
            ? 'THE TITAN FALLS!'""", """            : cr.type === 'ashtitan'
            ? 'THE TITAN FALLS!'
            : cr.type === 'overlord'
            ? 'THE OVERLORD FALLS!'""")
rep(R, E, """      } else if (def.type === 'laser') {
        // S-169 Laser Turret""", """      } else if (def.type === 'orbital') {
        // S-362 Orbital Laser: a beam from the sky. It holds one creature anywhere on the map; each hit on the same
        // creature adds beamRamp (up to 7 steps); a new target starts cold. Sweeping Orbit: the beam jumps to the closest
        // creature within chainRange, up to chain creatures, each hop 86% of the one before (the Tesla chain's steps).
        // Laser damage. The beam is drawn every frame in drawSkyBeams. The Balance Lab fights the same way (sim.ts).
        def.cd -= dt * rateBoost;
        const skyRangePx = (st.range || 30) * this.RANGE_UNIT_PX;
        const skyCanHit = (cr: CreatureRuntime) => cr.alive && this.canTarget(cr) && !laserCannotHurt(CREATURES[cr.type]);
        if (def.cd <= 0) {
          const inRange = (cr: CreatureRuntime) =>
            skyCanHit(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= skyRangePx;
          let target: CreatureRuntime | null = def.beamTargetId
            ? this.creatures.find((cr) => cr.id === def.beamTargetId && inRange(cr)) || null
            : null;
          if (!target) {
            target = this.sortTargetsByPriority(this.creatures.filter(inRange), def.targetMode)[0] || null;
          }
          if (!target) {
            def.beamTargetId = null;
            def.beamStacks = 0;
            def.skyBeamIds = [];
          } else {
            def.beamStacks = def.beamTargetId === target.id ? Math.min(7, (def.beamStacks || 0) + 1) : 0;
            def.beamTargetId = target.id;
            const hitDmg = Math.round((st.dmg || 11.9) * (1 + (def.beamStacks || 0) * (st.beamRamp || 0.5)));
            def.cd = 1 / (st.rate || 1);
            def.recoil = 0.12;
            const struck: CreatureRuntime[] = [target];
            const hopPx = (st.chainRange || 4.5) * this.RANGE_UNIT_PX;
            while (struck.length < Math.max(1, st.chain || 1)) {
              const prev = struck[struck.length - 1];
              let next: CreatureRuntime | null = null;
              let best = hopPx;
              for (const cand of this.creatures) {
                if (struck.includes(cand) || !skyCanHit(cand)) continue;
                const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                if (d <= best) {
                  best = d;
                  next = cand;
                }
              }
              if (!next) break;
              struck.push(next);
            }
            def.skyBeamIds = struck.map((cr) => cr.id);
            struck.forEach((cr, hop) => {
              this.damageCreature(cr, Math.round(hitDmg * Math.max(0.55, Math.pow(0.86, hop))), {
                damageType: 'laser',
                source: def.type,
                sourceDef: def,
              });
            });
            sound.sfx('zap', 35);
          }
        }
      } else if (def.type === 'laser') {
        // S-169 Laser Turret""")
rep(R, E, """    this.drawLightningArcs(ctx);
""", """    this.drawSkyBeams(ctx);
    this.drawLightningArcs(ctx);
""")
rep(R, E, """  private drawLightningArcs(ctx: CanvasRenderingContext2D) {
""", """  /**
   * S-362 look: AI Studio may restyle. The Orbital Laser's beam comes straight down from the top of the screen onto each
   * creature it holds, and it follows the creature. It gets wider as the beam holds one target (one width in calm
   * motion). It is drawn steady: no flashing and no fading in and out.
   */
  private drawSkyBeams(ctx: CanvasRenderingContext2D) {
    const calm = this.isCalmMotion();
    for (const def of this.defenders) {
      if (def.type !== 'orbital' || !def.skyBeamIds?.length) continue;
      if ((def.frozenTimer || 0) > 0 || (def.jamTimer || 0) > 0) continue;
      const stacks = def.beamStacks || 0;
      def.skyBeamIds.forEach((id, hop) => {
        const cr = this.creatures.find((c) => c.id === id && c.alive);
        if (!cr) return;
        const w = Math.max(3, (calm ? 7 : 4 + stacks * 0.9) - hop * 1.6);
        const ty = cr.y - (this.isFlying(cr) ? 34 : 18);
        ctx.save();
        ctx.lineCap = 'round';
        ctx.shadowBlur = 0;
        const line = (color: string, width: number, alpha: number) => {
          ctx.globalAlpha = alpha;
          ctx.strokeStyle = color;
          ctx.lineWidth = width;
          ctx.beginPath();
          ctx.moveTo(cr.x, -20);
          ctx.lineTo(cr.x, ty);
          ctx.stroke();
        };
        line('#3b82f6', w * 2.6, 0.26);
        line('#93c5fd', w, 0.8);
        line('#ffffff', Math.max(1.5, w * 0.42), 0.95);
        ctx.globalAlpha = 0.5;
        ctx.fillStyle = '#bfdbfe';
        ctx.beginPath();
        ctx.ellipse(cr.x, ty, w * 2.1, w * 0.95, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      });
    }
  }

  private drawLightningArcs(ctx: CanvasRenderingContext2D) {
""")
rep(R, E, "this.buildSel === 'archer' || this.buildSel === 'lens' || this.buildSel === 'radar'\n", "this.buildSel === 'archer' || this.buildSel === 'lens' || this.buildSel === 'radar' || this.buildSel === 'orbital'\n")
rep(R, E, "def.type === 'archer' || def.type === 'lens' || def.type === 'radar'\n        ? 106", "def.type === 'archer' || def.type === 'lens' || def.type === 'radar' || def.type === 'orbital'\n        ? 106")
# Creature sizes, shadows and movement: the Gunship floats like the Airship; the Overlord walks like the Ashfall Titan.
rep(R, E, "      cr.type === 'ashtitan'\n        ? 52\n", "      cr.type === 'ashtitan' || cr.type === 'overlord'\n        ? 52\n")
rep(R, E, "        : cr.type === 'airship'\n        ? 42\n", "        : cr.type === 'airship'\n        ? 42\n        : cr.type === 'gunship'\n        ? 34\n")
rep(R, E, """          ? `rgba(251, 146, 60, ${pulse.toFixed(2)})`
          : `rgba(192, 132, 252, ${pulse.toFixed(2)})`;""", """          ? `rgba(251, 146, 60, ${pulse.toFixed(2)})`
          : cr.type === 'overlord'
          ? 'rgba(147, 197, 253, 0.8)' // S-362: a steady pale blue ring
          : `rgba(192, 132, 252, ${pulse.toFixed(2)})`;""")
FLY = "cr.type === 'cloudray' || cr.type === 'airship' || cr.type === 'gundrone'\n"
p = f'{R}/{E}'
s = open(p, encoding='utf8').read()
assert s.count(FLY) == 3, s.count(FLY)
open(p, 'w', encoding='utf8').write(s.replace(FLY, FLY[:-1] + " || cr.type === 'gunship'\n"))
rep(R, E, "        : cr.type === 'obsidianknight' || cr.type === 'rockcharger' || cr.type === 'riotmech' || cr.type === 'stormmech'\n        ? 'rgba(15, 10, 24, 0.56)'",
    "        : cr.type === 'obsidianknight' || cr.type === 'rockcharger' || cr.type === 'riotmech' || cr.type === 'stormmech' || cr.type === 'overlord'\n        ? 'rgba(15, 10, 24, 0.56)'")
rep(R, E, """      : cr.type === 'gundrone'
      ? calmLocomotion
        ? -25""", """      : cr.type === 'gunship'
      ? calmLocomotion
        ? -26
        : -26 + Math.sin(cr.animPhase * 0.6) * 2.6
      : cr.type === 'overlord'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 0.55)) * 4.2
      : cr.type === 'gundrone'
      ? calmLocomotion
        ? -25""")
rep(R, E, """      : cr.type === 'gundrone'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 1.1) * 0.035""", """      : cr.type === 'gunship' || cr.type === 'overlord'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.5) * 0.025
      : cr.type === 'gundrone'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 1.1) * 0.035""")
rep(R, E, "        : cr.type === 'ashtitan'\n        ? 150\n", "        : cr.type === 'ashtitan' || cr.type === 'overlord'\n        ? 150\n        : cr.type === 'gunship'\n        ? 82\n")
rep(R, E, "        if (cr.type === 'hoverbot' || cr.type === 'riotmech') {", "        if (cr.type === 'hoverbot' || cr.type === 'riotmech' || cr.type === 'overlord') {")
rep(R, E, "      : cr.type === 'airship'\n      ? 66\n", "      : cr.type === 'airship' || cr.type === 'gunship'\n      ? 66\n")

SIM = 'src/balance/sim.ts'
rep(R, SIM, "  ERUPTION_RULES,\n", "  ERUPTION_RULES,\n  OVERLORD_RULES,\n  startTargetMode,\n")
rep(R, SIM, """      // S-209: aim like the game (CanvasBattleEngine): only the Rail Turret starts on Strongest. The Harpoon Gun shares the rail behavior but starts on First.
      targetMode: targetMode ?? (type === 'rail' ? 'strong' : 'first'),""", """      // S-209: aim like the game (CanvasBattleEngine): the Rail Turret and the Orbital Laser (S-362) start on Strongest. The Harpoon Gun shares the rail behavior but starts on First.
      targetMode: targetMode ?? startTargetMode(type),""")
rep(R, SIM, "      } else if (cr.type === 'ironwarden') {\n", """      } else if (cr.type === 'overlord') {
        // S-362 Escort Call (as in the game): under each share in OVERLORD_RULES.callAt it sends out Escort Gunships.
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, OVERLORD_RULES.callCount);
        if (k < OVERLORD_RULES.callAt.length && frac < OVERLORD_RULES.callAt[k]) {
          cr.summonsUsed += OVERLORD_RULES.callCount;
          for (let j = 0; j < OVERLORD_RULES.callCount; j++) {
            this.spawnCreature('gunship', OVERLORD_RULES.callHp, Math.max(0.01, cr.s - 0.02), (j - 0.5) * 22);
          }
        }
      } else if (cr.type === 'ironwarden') {
""")
rep(R, SIM, """              const twinSecond =
                isLaser && def.spec === 'a'
""", """              // S-362: Sweeping Orbit has its own hops (below), so it takes no Twin Laser beam.
              const twinSecond =
                isLaser && def.type !== 'orbital' && def.spec === 'a'
""")
rep(R, SIM, """              if (twinSecond) this.damageCreature(twinSecond, Math.round(hitDmg * 0.86), { damageType: 'electric' });
""", """              if (twinSecond) this.damageCreature(twinSecond, Math.round(hitDmg * 0.86), { damageType: 'electric' });
              // S-362 Sweeping Orbit (as in the game): the beam jumps to the closest creature within chainRange, up to
              // chain creatures, each hop 86% of the one before.
              if (def.type === 'orbital' && (st.chain || 1) > 1) {
                const struck: CreatureRuntime[] = [target];
                while (struck.length < (st.chain || 1)) {
                  const prev = struck[struck.length - 1];
                  let next: CreatureRuntime | null = null;
                  let best = (st.chainRange || 4.5) * RANGE_UNIT_PX;
                  for (const cand of this.creatures) {
                    if (!cand.alive || struck.includes(cand) || !this.canTarget(cand) || laserCannotHurt(cand.cfg)) continue;
                    const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                    if (d <= best) {
                      best = d;
                      next = cand;
                    }
                  }
                  if (!next) break;
                  struck.push(next);
                }
                struck.slice(1).forEach((cr, i) => {
                  this.damageCreature(cr, Math.round(hitDmg * Math.max(0.55, Math.pow(0.86, i + 1))), { damageType: 'electric' });
                });
              }
""")

rep(R, 'src/components/BattleHUD.tsx', "'radar', 'missile'].includes(snap.selectedDef.type)", "'radar', 'missile', 'orbital'].includes(snap.selectedDef.type)")
S = 'src/game/sprites.ts'
rep(R, S, "  | 'missile'\n  | 'airship'\n  | 'gundrone'\n", "  | 'missile'\n  | 'airship'\n  | 'gundrone'\n  | 'orbital'\n  | 'gunship'\n  | 'overlord'\n")
rep(R, S, "sprite_gun_drone_1797795899870.jpg', // the Hornet Drone\n", "sprite_gun_drone_1797795899870.jpg', // the Hornet Drone\n"
    "  orbital: '/src/assets/images/sprite_orbital_laser_1797947532316.jpg', // S-362\n"
    "  gunship: '/src/assets/images/sprite_escort_gunship_1797947531530.jpg',\n"
    "  overlord: '/src/assets/images/sprite_skyport_overlord_1797947532384.jpg',\n")
rep(R, S, "  ashtitan: [[0.4004, 0.543]],\n", "  ashtitan: [[0.4004, 0.543]],\n"
    "  // S-362: the six gaps between the Orbital Laser's struts.\n"
    "  orbital: [[0.4372, 0.2274], [0.5612, 0.2275], [0.3359, 0.2783], [0.6622, 0.2781], [0.4149, 0.5303], [0.5832, 0.5342]],\n")
T = 'src/balance/testPlans.ts'
rep(R, T, "  missile: 'a',\n", "  missile: 'a',\n  orbital: 'b',\n")
rep(R, T, "  gundrone: ['spike', 'fog', 'shocktrap'],\n};", "  gundrone: ['spike', 'fog', 'shocktrap'],\n"
    "  // S-362: the Gunship is a flier with a metal coat (the orders say a blast or a beam); the boss card names the beam only.\n"
    "  gunship: ['missile', 'rocket', 'orbital'],\n  overlord: [],\n};")
rep(R, 'src/balance/planned/plannedLevels.ts', "t !== 'radar' && t !== 'missile'\n", "t !== 'radar' && t !== 'missile' && t !== 'orbital'\n")
rep(R, 'src/data/intel.ts', "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-362 (Claude, W6-L5 brief). New Spanish lines for the Spanish teacher review.
  gunship: {
    id: 'gunship',
    does: 'A big ship that can fly. It has a metal coat. It will protect the overlord.',
    beats: 'A blast or a beam will help.',
    esDoes: 'Una nave grande que puede volar. Tiene una capa de metal. Protege al jefe supremo.',
    esBeats: 'Una explosión o un rayo ayudan.',
  },
  overlord: {
    id: 'overlord',
    does: 'The robot in charge of the fortress. It is huge and slow, with a metal coat and a shell. Hurt it, and it will send an escort to fly next to it.',
    beats: 'A beam can pass the shell. No one can hold it in place.',
    esDoes: 'El robot que manda en la fortaleza. Es enorme y lento, con una capa de metal y un escudo. Si lo hieres, envía una escolta que vuela a su lado.',
    esBeats: 'Un rayo puede atravesar el escudo. Nadie puede sujetarlo.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")
rep(R, 'src/data/ellSpanish.ts', """        descEs: 'Una explosión enorme para un blanco gigante.',
      },
    },
  },
};""", """        descEs: 'Una explosión enorme para un blanco gigante.',
      },
    },
  },
  // S-362 (Claude). New lines for the Spanish teacher review.
  orbital: {
    nameEs: 'Láser Orbital',
    descEs: 'Un rayo desde lo alto. Puede golpear un blanco al otro extremo del mapa. Mantén el rayo en un blanco y quemará cada vez más. Apunta al más fuerte para golpear al jefe supremo.',
    spec: {
      a: {
        nameEs: 'Órbita de Barrido',
        descEs: 'El rayo puede saltar de un blanco al siguiente, tres seguidos.',
      },
      b: {
        nameEs: 'Órbita Enfocada',
        descEs: 'Un solo rayo fuerte. Puede derretir al jefe supremo.',
      },
    },
  },
};""")
print('S-362 applied')
