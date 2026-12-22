"""S-373 (Claude, Dec 22): Chrono Tower, Vault Guardian and Tomb Swarm, in the game and the Lab, and one rift with two
roads. Apply once to a scratch Studio copy after S-368 and S-369. Usage: python3 -I s373_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
L = 'src/data/level1.ts'
rep(R, L, "  | 'missile'\n  | 'orbital';", "  | 'missile'\n  | 'orbital'\n  | 'chrono';")
rep(R, L, "  | 'gunship'\n  | 'overlord';", "  | 'gunship'\n  | 'overlord'\n  | 'vaultguardian'\n  | 'tombswarm';")
rep(R, L, """        stats: { dmg: 31.6, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.8 },
      },
    },
  },
};
""", """        stats: { dmg: 31.6, range: 30.0, rate: 1.0, chain: 1, beamRamp: 0.8 },
      },
    },
  },
  // S-373: Chrono Tower (World 7 Level 1). Slows everything in its ring to half speed, ground and air, and wears it down a
  // little (plain damage, dps). Time Lock stops every creature in the ring for freezeTime, once every freezeEvery seconds.
  // Decay Field slows less and hurts more. At most 2 on the field (DEFENDER_FIELD_LIMITS). Both specialties open with the
  // tower. The planned cost, reach and damage (Power Plan, locked Dec 9); the slow is 50, 55 and 45% (planned 55, 60 and
  // 50; W7-L1 brief, stage 1b). The Balance Lab fights it as a Frost Totem (behavior 'frost'). Do not change without Claude.
  chrono: {
    id: 'chrono',
    name: 'Chrono Tower',
    shortName: 'Chrono',
    desc: 'It slows time inside the ring. Beasts on the road and in the air all slow down. It does little harm, so set cannons next to it.',
    kind: 'tower',
    cost: 150,
    up: [100, 150],
    behavior: 'frost',
    damageType: 'physical',
    levels: [
      { range: 9.0, slow: 0.5, dps: 6.0 },
      { range: 9.0, slow: 0.5, dps: 8.64 },
      { range: 9.0, slow: 0.5, dps: 12 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Time Lock',
        desc: 'It stops time. Each beast in the ring is frozen for a moment.',
        cost: 215,
        stats: { range: 9.5, slow: 0.55, dps: 12, freezeEvery: 5, freezeTime: 1.6 },
      },
      b: {
        id: 'b',
        name: 'Decay Field',
        desc: 'Time speeds up for the beasts in the ring. They rust and crack.',
        cost: 215,
        stats: { range: 9.5, slow: 0.45, dps: 30 },
      },
    },
  },
};
""")
rep(R, L, "  'missile',\n  'orbital',\n];", "  'missile',\n  'orbital',\n  'chrono',\n];")
rep(R, L, "  /** S-279: frost damage is multiplied by this (the Fire Elemental takes double). */", """  /** S-373: stone. A Rail slug does nothing to it (railCannotHurt), the way arrows do nothing at arrowResist 1. */
  railProof?: boolean;
  /** S-373: share of plain damage it shrugs off: blasts, fists, spikes, the Chrono ring (the Vault Guardian). */
  physResist?: number;
  /** S-279: frost damage is multiplied by this (the Fire Elemental takes double). */""")
rep(R, L, """export function arrowCannotHurt(c: { arrowResist?: number } | undefined): boolean {
  return (c?.arrowResist || 0) >= 1;
}
""", """export function arrowCannotHurt(c: { arrowResist?: number } | undefined): boolean {
  return (c?.arrowResist || 0) >= 1;
}

// S-373 (Claude, W7-L1 brief; Mr. Scott, Dec 22): the stone rule. A Rail slug does nothing to a creature with railProof
// (the Vault Guardian). Rail Turrets still shoot it, so the student sees NO HARM and picks another tower. The game engine
// and the Balance Lab both follow this. Do not change without Claude.
export function railCannotHurt(c: { railProof?: boolean } | undefined): boolean {
  return Boolean(c?.railProof);
}
""")
rep(R, L, """    armor: 0.4,
    shielded: true,
    noHold: true,
  },
};""", """    armor: 0.4,
    shielded: true,
    noHold: true,
  },
  // S-373: World 7 Level 1 creatures, the planned numbers (Power Plan, locked Dec 9). The Vault Guardian is stone: arrows
  // and Rail slugs do nothing to it, and it shrugs off 60% of plain damage. Do not change without Claude.
  vaultguardian: {
    id: 'vaultguardian',
    name: 'Vault Guardian',
    hp: 620,
    speed: 0.9,
    anchor: 4,
    shards: 13,
    hit: 18,
    size: 1.2,
    armor: 0.3,
    arrowResist: 1,
    railProof: true,
    physResist: 0.6,
  },
  tombswarm: {
    id: 'tombswarm',
    name: 'Tomb Swarm',
SWARM
  },
};""".replace('SWARM', '__SWARM__'))

# The swarm's numbers come from the plan as they are.
import re
p = open(f'{R}/src/balance/planned/plannedCreatures.ts', encoding='utf8').read()
blk = re.search(r'"tombswarm": \{(.*?)\n  \}', p, re.S).group(1)
rows = [f"    {k}: {v}," for k, v in re.findall(r'"(\w+)": ([^,\n]+)', blk) if k not in ('id', 'name', 'first')]
rep(R, L, '__SWARM__', '\n'.join(rows))

SIM = 'src/balance/sim.ts'
rep(R, SIM, "  // S-306: Sonic Cannon, at most 2 (the game reads this list too).\n  sonic: 2,\n",
    "  // S-306: Sonic Cannon, at most 2 (the game reads this list too).\n  sonic: 2,\n"
    "  // S-373: Chrono Tower, at most 2 (the game reads this list too). Three or four held Expert with only road traps.\n  chrono: 2,\n")
rep(R, SIM, "    let typeResist = 0;\n    if (dType === 'fire') {",
    "    // S-373: a Rail slug does nothing to stone (railCannotHurt), as in the game.\n    if (dType === 'rail' && railCannotHurt(cfg)) return;\n\n    let typeResist = 0;\n    if (dType === 'fire') {")
rep(R, SIM, "  arrowCannotHurt,\n", "  arrowCannotHurt,\n  railCannotHurt,\n")
rep(R, SIM, "  physResist?: number;\n", "  physResist?: number;\n  railProof?: boolean;\n")

E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "  arrowCannotHurt,\n", "  arrowCannotHurt,\n  railCannotHurt,\n")
rep(R, E, "  shockStunned?: boolean;\n", "  shockStunned?: boolean;\n"
    "  /** S-373 Time Lock: this freeze is a stop in time (drawn as a still, pale figure, no ice). */\n  timeLocked?: boolean;\n"
    "  /** S-373: seconds left of the Chrono Tower's pale tint. */\n  chronoTimer?: number;\n")
rep(R, E, "    if ((dType === 'fire' && fireCannotHurt(cfg)) || (dType === 'arrow' && hitBy !== 'harpoon' && arrowCannotHurt(cfg))) {",
    "    // S-373: and a Rail slug does nothing to stone.\n"
    "    if (\n      (dType === 'fire' && fireCannotHurt(cfg)) ||\n      (dType === 'arrow' && hitBy !== 'harpoon' && arrowCannotHurt(cfg)) ||\n"
    "      (dType === 'rail' && railCannotHurt(cfg))\n    ) {")
rep(R, E, """      if (laserCannotHurt(cfg)) return;
    }
""", """      if (laserCannotHurt(cfg)) return;
    } else if (dType === 'physical' || dType === 'rail') {
      // S-373: stone shrugs off part of a plain hit (physResist), as in the Balance Lab.
      typeResist = cfg.physResist || 0;
      resistLabel = 'TOUGH STONE';
    }
""")
rep(R, E, "        if (cr.freezeTimer <= 0) cr.shockStunned = false;\n        continue;",
    "        if (cr.freezeTimer <= 0) {\n          cr.shockStunned = false;\n          cr.timeLocked = false;\n        }\n        continue;")
rep(R, E, "      } else if (def.type === 'frost') {\n        const rangePx", """      } else if (def.type === 'chrono') {
        // S-373 Chrono Tower: slows every creature in the ring, ground and air, and wears it down a little. Time Lock stops
        // them for freezeTime once every freezeEvery seconds (a boss for less time). The Balance Lab fights the same way
        // (sim.ts, behavior 'frost').
        const rangePx = (st.range || 9) * this.RANGE_UNIT_PX;
        const inRing = this.creatures.filter(
          (cr) => cr.alive && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
        );
        for (const cr of inRing) {
          const crCfg = CREATURES[cr.type];
          if (!crCfg.frostproof) {
            const resist = crCfg.slowResist || 0;
            const mult = 1 - (st.slow || 0.5) * (1 - resist);
            if (mult < cr.slowMult) cr.slowMult = mult;
            cr.slowTimer = Math.max(cr.slowTimer, 0.45 * (1 - resist * 0.5));
            cr.chronoTimer = 0.45;
            if (mult < 1) this.recordSupportEffect(cr, def.type, def);
          }
          if (st.dps) {
            this.damageCreature(cr, st.dps * rateBoost * dt, {
              damageType: 'physical',
              isDot: true,
              source: def.type,
              sourceDef: def,
            });
          }
        }
        if (st.freezeEvery) {
          def.freezeCd -= dt * rateBoost;
          if (def.freezeCd <= 0) {
            const victims = inRing.filter((c) => c.alive && !CREATURES[c.type].frostproof);
            if (victims.length > 0) {
              def.freezeCd = st.freezeEvery;
              for (const v of victims) {
                const vCfg = CREATURES[v.type];
                const slowRes = vCfg.slowResist || 0;
                if (slowRes >= 0.75 || v.freezeImmuneTimer > 0) continue;
                const dur = (st.freezeTime || 1.6) * (1 - slowRes * 0.65) * (vCfg.isBoss ? 0.45 : 1);
                if (dur >= 0.25) {
                  v.freezeTimer = Math.max(v.freezeTimer, dur);
                  v.freezeImmuneTimer = dur + 3.5;
                  v.stasisLocked = false;
                  v.shockStunned = false;
                  v.timeLocked = true;
                  this.recordSupportEffect(v, def.type, def);
                }
              }
            }
          }
        }
      } else if (def.type === 'frost') {
        const rangePx""")
rep(R, E, "        cr.hitFlash = Math.max(cr.hitFlash, 0.08);\n        const dmgColor = heavilyResisted",
    "        // S-373: no blink from the Chrono ring (Decay Field would blink about five times a second).\n"
    "        if (hitBy !== 'chrono') cr.hitFlash = Math.max(cr.hitFlash, 0.08);\n        const dmgColor = heavilyResisted")
# Another tower's freeze is that tower's freeze.
rep(R, E, "                  v.stasisLocked = false;\n                  v.shockStunned = false;\n                  this.recordSupportEffect(v, def.type, def);",
    "                  v.stasisLocked = false;\n                  v.shockStunned = false;\n                  v.timeLocked = false;\n                  this.recordSupportEffect(v, def.type, def);")
# One rift, two roads (Vault Gate): the second road starts at the first rift, so there is no second swirl and no opening.
rep(R, E, "    this.riftOpened = this.paths.map((_p, k) => k === 0);",
    "    // S-373: a road that starts at the first rift (Vault Gate) is open from the start: no second swirl, burst or warning.\n"
    "    this.riftOpened = this.paths.map((_p, k) => k === 0 || this.sharesFirstRift(k));")
rep(R, E, "      if (this.riftOpened[k]) this.drawRiftPortal(ctx, this.riftsPos[k]);",
    "      if (this.riftOpened[k] && !this.sharesFirstRift(k)) this.drawRiftPortal(ctx, this.riftsPos[k]);")
rep(R, E, "  // S-161: a rift opening for the first time. S-161 look: AI Studio may restyle.\n",
    """  // S-373: road k comes out of the first rift (one gate, two roads).
  private sharesFirstRift(k: number): boolean {
    const rp = this.riftsPos[k];
    return Boolean(rp) && Math.hypot(rp.x - this.riftPos.x, rp.y - this.riftPos.y) < 40;
  }

  // S-161: a rift opening for the first time. S-161 look: AI Studio may restyle.
""")
# Drawing
rep(R, E, "    if (this.freezeTimer > 0) this.freezeTimer = Math.max(0, this.freezeTimer - dt);",
    "    if (this.freezeTimer > 0) this.freezeTimer = Math.max(0, this.freezeTimer - dt);\n"
    "    for (const cr of this.creatures) if (cr.chronoTimer) cr.chronoTimer = Math.max(0, cr.chronoTimer - dt);")
rep(R, E, "      } else if (isFrozen && !cr.shockStunned) {\n        tintFilter",
    "      } else if (isFrozen && cr.timeLocked) {\n        // S-373 look: a still, pale figure while time is stopped (no ice, no flash). AI Studio may restyle.\n"
    "        tintFilter = 'grayscale(0.75) sepia(0.3) brightness(1.3)';\n"
    "      } else if (isFrozen && !cr.shockStunned) {\n        tintFilter")
rep(R, E, "      } else if (isSlowed && !cfg.frostproof) {",
    "      } else if ((cr.chronoTimer || 0) > 0) {\n        // S-373 look: a pale old-gold tint in the Chrono ring. AI Studio may restyle.\n"
    "        tintFilter = 'sepia(0.45) brightness(1.12)';\n      } else if (isSlowed && !cfg.frostproof) {")
rep(R, E, "    if (isFrozen && !cr.shockStunned) {\n      const sheathW", "    if (isFrozen && !cr.shockStunned && !cr.timeLocked) {\n      const sheathW")
rep(R, E, "      } else if (cr.freezeTimer > 0) {\n        // Glacier Totem (S-244)", """      } else if (cr.freezeTimer > 0 && cr.timeLocked) {
        // S-373 look: a still, thin ring at the feet of a creature stopped in time. AI Studio may restyle (no flashing).
        ctx.save();
        ctx.strokeStyle = 'rgba(253, 230, 138, 0.8)';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.ellipse(cr.x, cr.y + 3, 22 * scale, 8 * scale, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.restore();
      } else if (cr.freezeTimer > 0) {
        // Glacier Totem (S-244)""")
rep(R, E, "    // S-244 look: Frost Totem ground rings (L2", """    // S-373 look: the Chrono Tower's ring: a faint clock face on the ground with one slow hand (12 seconds a turn). Calm
    // motion: a plain ring. No flashing. AI Studio may restyle.
    if (def.type === 'chrono') {
      const chronoR = (this.getDefenderStats(def).range || 9) * this.RANGE_UNIT_PX;
      const decay = def.spec === 'b';
      const ink = (a: number) => (decay ? `rgba(251, 146, 60, ${a})` : `rgba(253, 230, 138, ${a})`);
      ctx.save();
      const face = ctx.createRadialGradient(0, 0, chronoR * 0.3, 0, 0, chronoR);
      face.addColorStop(0, ink(0));
      face.addColorStop(1, ink(0.09));
      ctx.fillStyle = face;
      ctx.beginPath();
      ctx.arc(0, 0, chronoR, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = ink(0.38);
      ctx.lineWidth = 2.4;
      ctx.stroke();
      if (!this.isCalmMotion()) {
        ctx.lineCap = 'round';
        ctx.strokeStyle = ink(0.32);
        for (let h = 0; h < 12; h++) {
          const a = (h * Math.PI) / 6;
          ctx.lineWidth = h % 3 === 0 ? 4 : 2;
          ctx.beginPath();
          ctx.moveTo(Math.cos(a) * chronoR * (h % 3 === 0 ? 0.9 : 0.94), Math.sin(a) * chronoR * (h % 3 === 0 ? 0.9 : 0.94));
          ctx.lineTo(Math.cos(a) * chronoR * 0.98, Math.sin(a) * chronoR * 0.98);
          ctx.stroke();
        }
        const hand = (this.clock * Math.PI * 2) / 12 - Math.PI / 2;
        ctx.strokeStyle = ink(0.4);
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(Math.cos(hand) * 34, Math.sin(hand) * 34);
        ctx.lineTo(Math.cos(hand) * chronoR * 0.88, Math.sin(hand) * chronoR * 0.88);
        ctx.stroke();
      }
      ctx.restore();
    }

    // S-244 look: Frost Totem ground rings (L2""")
rep(R, E, "this.buildSel === 'radar' || this.buildSel === 'orbital'\n", "this.buildSel === 'radar' || this.buildSel === 'orbital' || this.buildSel === 'chrono'\n")
rep(R, E, "def.type === 'radar' || def.type === 'orbital'\n        ? 106", "def.type === 'radar' || def.type === 'orbital' || def.type === 'chrono'\n        ? 106")
# Creature sizes, shadows and walk: the Guardian like the Obsidian Knight, heavier; the swarm like the Cinder Swarm.
rep(R, E, "        : cr.type === 'gunship'\n        ? 34\n", "        : cr.type === 'gunship' || cr.type === 'vaultguardian'\n        ? 34\n        : cr.type === 'tombswarm'\n        ? 15\n")
rep(R, E, "cr.type === 'stormmech' || cr.type === 'overlord'\n        ? 'rgba(15, 10, 24, 0.56)'", "cr.type === 'stormmech' || cr.type === 'overlord' || cr.type === 'vaultguardian'\n        ? 'rgba(15, 10, 24, 0.56)'")
rep(R, E, """      : cr.type === 'cinderswarm'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 1.65)) * 3.5""", """      : cr.type === 'cinderswarm' || cr.type === 'tombswarm'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 1.65)) * 3.5""")
rep(R, E, """      : cr.type === 'obsidianknight'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 0.6)) * 3.2""", """      : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'
      ? calmLocomotion
        ? 0
        : -Math.abs(Math.sin(cr.animPhase * 0.6)) * 3.2""")
rep(R, E, """      : cr.type === 'cinderswarm'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 1.65) * 0.06""", """      : cr.type === 'cinderswarm' || cr.type === 'tombswarm'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 1.65) * 0.06""")
rep(R, E, """      : cr.type === 'obsidianknight'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.6) * 0.03""", """      : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'
      ? calmLocomotion
        ? 0
        : Math.sin(cr.animPhase * 0.6) * 0.03""")
rep(R, E, "        : cr.type === 'cinderswarm'\n        ? 48\n", "        : cr.type === 'cinderswarm'\n        ? 48\n        : cr.type === 'tombswarm'\n        ? 42\n")
rep(R, E, "        : cr.type === 'obsidianknight'\n        ? 102\n", "        : cr.type === 'obsidianknight' || cr.type === 'vaultguardian'\n        ? 102\n")

S = 'src/game/sprites.ts'
rep(R, S, "  | 'orbital'\n  | 'gunship'\n  | 'overlord'\n", "  | 'orbital'\n  | 'gunship'\n  | 'overlord'\n  | 'chrono'\n  | 'vaultguardian'\n  | 'tombswarm'\n")
rep(R, S, "  overlord: '/src/assets/images/sprite_skyport_overlord_1797947532384.jpg',\n", "  overlord: '/src/assets/images/sprite_skyport_overlord_1797947532384.jpg',\n"
    "  chrono: '/src/assets/images/sprite_chrono_tower_1797956967631.jpg', // S-373\n"
    "  vaultguardian: '/src/assets/images/sprite_vault_guardian_1797956975732.jpg',\n"
    "  tombswarm: '/src/assets/images/sprite_tomb_swarm_1797956969337.jpg',\n")
rep(R, S, "[0.4149, 0.5303], [0.5832, 0.5342]],\n", "[0.4149, 0.5303], [0.5832, 0.5342]],\n"
    "  // S-373: the ten gaps in the Chrono Tower's gears and beside its hourglass.\n"
    "  chrono: [[0.4577, 0.2006], [0.5423, 0.2006], [0.3417, 0.3542], [0.6834, 0.3762], [0.3041, 0.3856], [0.6928, 0.4201], [0.2978, 0.4263], [0.7085, 0.5078], [0.3103, 0.558], [0.6771, 0.5674]],\n")

T = 'src/balance/testPlans.ts'
rep(R, T, "  orbital: 'b',\n", "  orbital: 'b',\n  chrono: 'b',\n")
rep(R, T, "  overlord: [],\n};", "  overlord: [],\n"
    "  // S-373: the Guardian's card says light, flames or a zap; the Swarm's says slow them down, then blast them.\n"
    "  vaultguardian: ['prism', 'laser', 'tesla', 'flame'],\n  tombswarm: ['chrono', 'rocket', 'mortar'],\n};")
rep(R, T, """  return [
    {
      num: 1,
      name: 'Kill box',""", """  // S-373: on a level with the Chrono Tower, the plans that only list damage towers also buy what the cards ask for: a
  // Chrono second, and a Sentinel Lens fourth when a hidden creature comes. Same number of towers. Older levels: no change.
  const hidden = getLevelWaves(L, difficulty).some((w) => w.groups.some((g) => Boolean(getCr(g.type)?.camo)));
  const helped = (wants: PlanWant[]): PlanWant[] => {
    if (!has('chrono') || wants.length < 5) return wants;
    const out = [...wants];
    out.splice(1, 0, { type: 'chrono', at: wants[0].at });
    if (hidden && has('lens')) out.splice(3, 0, { type: 'lens', at: wants[0].at });
    return out.slice(0, wants.length);
  };

  return [
    {
      num: 1,
      name: 'Kill box',""")
for a, b in [
    ("has('golem') && aoe.length ? [{ type: 'golem', at: 'choke' }, ...cyc(aoe, 13, 'choke')] : null",
     "has('golem') && aoe.length ? helped([{ type: 'golem', at: 'choke' }, ...cyc(aoe, 13, 'choke')]) : null"),
    ("? [...cyc(['golem', 'golem', 'gravity', 'spike', 'spike'], 5, 'choke'), ...cyc(dmg, 9, 'choke')]",
     "? helped([...cyc(['golem', 'golem', 'gravity', 'spike', 'spike'], 5, 'choke'), ...cyc(dmg, 9, 'choke')])"),
    ("has('frost') ? [{ type: 'frost', at: 'rift' }, ...cyc(dmg, 13, 'rift')] : null",
     "has('frost') ? helped([{ type: 'frost', at: 'rift' }, ...cyc(dmg, 13, 'rift')]) : null"),
    ("has('gravity') ? [{ type: 'gravity', at: 'mid' }, ...cyc(dmg, 13, 'mid')] : null",
     "has('gravity') ? helped([{ type: 'gravity', at: 'mid' }, ...cyc(dmg, 13, 'mid')]) : null"),
    ("wants: [...cyc(dmg, 7, 'rift'), ...cyc(dmg, 7, 'anchor')],", "wants: helped([...cyc(dmg, 7, 'rift'), ...cyc(dmg, 7, 'anchor')]),"),
    ("wants: cyc(dmg, 14, 'anchor'),", "wants: helped(cyc(dmg, 14, 'anchor')),"),
]:
    rep(R, T, a, b)
rep(R, 'src/balance/planned/plannedLevels.ts', "&& t !== 'orbital'\n", "&& t !== 'orbital' && t !== 'chrono'\n")

rep(R, 'src/data/intel.ts', "  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio", """  // S-373 (Claude, W7-L1 brief). New Spanish lines for the Spanish teacher review.
  vaultguardian: {
    id: 'vaultguardian',
    does: 'A giant made of stone. It is slow and strong. A shot from a bow or a rail just bounces off it.',
    beats: 'Use light, flames or a zap.',
    esDoes: 'Un gigante de piedra. Es lento y fuerte. Los disparos de arco o de riel rebotan en él.',
    esBeats: 'Usa luz, llamas o una descarga eléctrica.',
  },
  tombswarm: {
    id: 'tombswarm',
    does: 'A swarm of little, fast bugs from the vault. Each bug is weak, but lots of them come at once.',
    beats: 'Slow them down, then blast them.',
    esDoes: 'Un enjambre de bichos pequeños y rápidos de la bóveda. Cada uno es débil, pero llegan muchos a la vez.',
    esBeats: 'Hazlos ir más lento y luego usa una explosión.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio""")
rep(R, 'src/data/ellSpanish.ts', """        descEs: 'Un solo rayo fuerte. Puede derretir al jefe supremo.',
      },
    },
  },
};""", """        descEs: 'Un solo rayo fuerte. Puede derretir al jefe supremo.',
      },
    },
  },
  // S-373 (Claude). New lines for the Spanish teacher review.
  chrono: {
    nameEs: 'Torre del Tiempo',
    descEs: 'Hace que el tiempo vaya más lento dentro del anillo. Las bestias del camino y del aire van más despacio. Hace poco daño, así que pon cañones a su lado.',
    spec: {
      a: {
        nameEs: 'Bloqueo de Tiempo',
        descEs: 'Detiene el tiempo. Cada bestia del anillo se queda quieta un momento.',
      },
      b: {
        nameEs: 'Campo de Deterioro',
        descEs: 'El tiempo corre más rápido para las bestias del anillo. Se oxidan y se agrietan.',
      },
    },
  },
};""")
print('S-373 applied')
