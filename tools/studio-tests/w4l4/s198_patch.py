# S-198 (Claude, Dec 13): the Poison Fog (a trail tower: acid damage, stops regrowth, armor off; at most 2), the
# Barnacle Brute (shell plus fast regrowth), the Jelly Drifter (flies; zap does nothing, so Tesla never aims or chains
# to it), Intel, Spanish, Lab lists. Barnacle Wreck offers the Fog. The three sprite lines are AI Studio's (banked
# art); this script points them at stand-in pictures.
# Usage: python3 -I s198_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'laser'
  | 'mortar';

export interface DefenderDef {""", """  | 'laser'
  | 'mortar'
  | 'fog';

export interface DefenderDef {""")
rep(L, """  | 'siren'
  | 'tiderunner';

export interface CreatureDef {""", """  | 'siren'
  | 'tiderunner'
  | 'barnaclebrute'
  | 'jellydrifter';

export interface CreatureDef {""")
rep(L, """  fireResist?: number;
  electricResist?: number;
  arrowResist?: number;""", """  fireResist?: number;
  // S-198: 1 = zap does nothing (the Jelly Drifter), so a Tesla never aims or chains to it (zapCannotHurt).
  electricResist?: number;
  arrowResist?: number;""")
rep(L, """        name: 'Siege Mortar',
        desc: 'One huge shell. Slower, but it hits very hard.',
        cost: 200,
        stats: { dmg: 161.0, range: 13.5, rate: 0.4, splash: 2.3 },
      },
    },
  },
};
""", """        name: 'Siege Mortar',
        desc: 'One huge shell. Slower, but it hits very hard.',
        cost: 200,
        stats: { dmg: 161.0, range: 13.5, rate: 0.4, splash: 2.3 },
      },
    },
  },
  // S-198: Poison Fog (World 4 Level 4). Sits on the road like the Spike Pit. Creatures in the fog take acid damage
  // (armor and resist do not count), cannot regrow health while in it and for 1 second after, and lose their armor
  // while in it and for armorShred seconds after. Ground only. At most 2 on the field. Damage is the Power Plan's x0.7
  // (W4-L4 brief, rule 3); cost, radius and armor time are the planned numbers. Both specialties open with the tower.
  // The Balance Lab fights it as a Spike Pit (behavior 'spike') with acid damage. Do not change without Claude.
  fog: {
    id: 'fog',
    name: 'Poison Fog',
    shortName: 'Fog',
    desc: 'Sits on the road. Creatures in the fog take damage, lose their armor and cannot heal. At most 2.',
    kind: 'trail',
    cost: 110,
    up: [75, 115],
    groundOnly: true,
    behavior: 'spike',
    damageType: 'acid',
    levels: [
      { dps: 23.9, radius: 3.0, armorShred: 3 },
      { dps: 34.4, radius: 3.0, armorShred: 3 },
      { dps: 47.7, radius: 3.0, armorShred: 3 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Dense Fog',
        desc: 'A wider cloud.',
        cost: 175,
        stats: { dps: 53.7, radius: 3.8, armorShred: 3 },
      },
      b: {
        id: 'b',
        name: 'Corrosive Fog',
        desc: 'Eats armor longer and hits harder.',
        cost: 175,
        stats: { dps: 75.5, radius: 3.0, armorShred: 5 },
      },
    },
  },
};

// S-198 (Claude, W4-L4 brief): zap does nothing to a creature with electricResist 1 (the Jelly Drifter). A Tesla
// never aims at it and its chain never jumps to it; it picks other creatures. The game engine and the Balance Lab both
// follow this. Do not change without Claude.
export function zapCannotHurt(c: { electricResist?: number } | undefined): boolean {
  return (c?.electricResist || 0) >= 1;
}
""")
rep(L, """  'laser',
  'mortar',
];

export const CREATURES""", """  'laser',
  'mortar',
  'fog',
];

export const CREATURES""")
rep(L, """    hit: 10,
    size: 1.0,
    slowResist: 0.5,
  },
};
""", """    hit: 10,
    size: 1.0,
    slowResist: 0.5,
  },
  // S-198: World 4 Level 4 creatures, the planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  // The Barnacle Brute has a thick shell and regrows 5% of its health a second (fire, acid and Poison Fog stop it).
  // The Jelly Drifter flies, and zap does nothing to it (zapCannotHurt).
  barnaclebrute: {
    id: 'barnaclebrute',
    name: 'Barnacle Brute',
    hp: 360,
    speed: 0.85,
    anchor: 4,
    shards: 10,
    hit: 18,
    size: 1.2,
    armor: 0.5,
    regen: 0.05,
  },
  jellydrifter: {
    id: 'jellydrifter',
    name: 'Jelly Drifter',
    hp: 140,
    speed: 1.3,
    anchor: 2,
    shards: 4,
    hit: 10,
    size: 1.0,
    flying: true,
    electricResist: 1,
  },
};
""")
rep(L, """  vowels: ['oo', 'ew', 'ue'],
  runeRate: 0.32,
  realWords: W4_L4_REAL_WORDS,""", """  vowels: ['oo', 'ew', 'ue'],
  runeRate: 0.32,
  // S-198: the Poison Fog joins (both specialties open). Chain Harpoon, Twin Laser and Cluster Mortar open in World 5.
  defenders: [...W4_LEVEL3.defenders, 'fog'],
  realWords: W4_L4_REAL_WORDS,""")

S = 'src/balance/sim.ts'
rep(S, """  laserCannotHurt,
  HERO_POWER_ORDER,""", """  laserCannotHurt,
  zapCannotHurt,
  HERO_POWER_ORDER,""")
rep(S, """  golem: 2,
  spike: 2,
  rail: 3,
};""", """  golem: 2,
  spike: 2,
  rail: 3,
  // S-198: Poison Fog, at most 2 (the game reads this list too).
  fog: 2,
};""")
rep(S, """    let dType: SimDamageType = opts?.damageType || 'physical';
    if (ownerCfg?.damageType && dType !== 'true') dType = ownerCfg.damageType;
""", """    let dType: SimDamageType = opts?.damageType || 'physical';
    if (ownerCfg?.damageType && dType !== 'true') dType = ownerCfg.damageType;
    // S-198: zap does nothing to a Jelly Drifter (zapCannotHurt), as in the game.
    if (dType === 'electric' && zapCannotHurt(cfg)) return;
""")
rep(S, """            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: 'physical',
              isDot: true,
            });
            if (st.slow) {""", """            // S-198: a Poison Fog (acid) also takes armor off for armorShred seconds after the creature leaves it.
            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: 'physical',
              isDot: true,
              armorShred: st.armorShred,
            });
            if (st.slow) {""")
rep(S, """                  cr.id === def.beamTargetId &&
                  !(isLaser && laserCannotHurt(cr.cfg)) &&""", """                  cr.id === def.beamTargetId &&
                  !(isLaser ? laserCannotHurt(cr.cfg) : zapCannotHurt(cr.cfg)) &&""")
rep(S, """                    this.canTarget(cr) &&
                    !(isLaser && laserCannotHurt(cr.cfg)) &&""", """                    this.canTarget(cr) &&
                    !(isLaser ? laserCannotHurt(cr.cfg) : zapCannotHurt(cr.cfg)) &&""")
rep(S, """            const inRange = this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
              ),
              def.targetMode
            );
            const primary = inRange[0] || null;
            if (primary) {
              def.cd = 1 / (st.rate || 0.9);""", """            // S-198: the chain never aims or jumps at a creature zap cannot hurt (the Jelly Drifter), as in the game.
            const inRange = this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  !zapCannotHurt(cr.cfg) &&
                  within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)
              ),
              def.targetMode
            );
            const primary = inRange[0] || null;
            if (primary) {
              def.cd = 1 / (st.rate || 0.9);""")
rep(S, """                  if (!cand.alive || struckIds.has(cand.id) || !this.canTarget(cand)) continue;
                  const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);""", """                  if (!cand.alive || struckIds.has(cand.id) || !this.canTarget(cand) || zapCannotHurt(cand.cfg)) continue;
                  const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """  laserCannotHurt,
  WaveDef,
} from '../data/level1';""", """  laserCannotHurt,
  zapCannotHurt,
  WaveDef,
} from '../data/level1';""")
rep(E, """      if (laserCannotHurt(cfg)) return;
    }
""", """      if (laserCannotHurt(cfg)) return;
    }
    // S-198: zap does nothing to a Jelly Drifter (a Tesla never aims or chains to it anyway).
    if (dType === 'electric' && zapCannotHurt(cfg)) return;
""")
# Tesla beam (Overcharge) and chain: never aim or jump at a creature zap cannot hurt.
rep(E, """                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  cr.id === def.beamTargetId &&
                  Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              );
              if (existing) target = existing;
            }
            if (!target) {
              const inRange = this.sortTargetsByPriority(
                this.creatures.filter(
                  (cr) =>
                    cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
                ),""", """                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  cr.id === def.beamTargetId &&
                  !zapCannotHurt(CREATURES[cr.type]) &&
                  Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              );
              if (existing) target = existing;
            }
            if (!target) {
              // S-198: a Tesla never aims at a creature zap cannot hurt (the Jelly Drifter).
              const inRange = this.sortTargetsByPriority(
                this.creatures.filter(
                  (cr) =>
                    cr.alive &&
                    this.canTarget(cr) &&
                    !zapCannotHurt(CREATURES[cr.type]) &&
                    Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
                ),""")
rep(E, """            // Chain Lightning mode (hits primary target and arcs across nearby enemies, ground & air)
            const inRange = this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) =>
                  cr.alive && this.canTarget(cr) && Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),""", """            // Chain Lightning mode (hits primary target and arcs across nearby enemies, ground & air)
            // S-198: the chain never aims or jumps at a creature zap cannot hurt (the Jelly Drifter).
            const inRange = this.sortTargetsByPriority(
              this.creatures.filter(
                (cr) =>
                  cr.alive &&
                  this.canTarget(cr) &&
                  !zapCannotHurt(CREATURES[cr.type]) &&
                  Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx
              ),""")
rep(E, """                  if (!cand.alive || struckIds.has(cand.id) || !this.canTarget(cand)) continue;
                  const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                  if (d <= bestDist) {
                    bestDist = d;
                    nextTarget = cand;
                  }
                }
                if (!nextTarget) break;
                struck.push(nextTarget);
                struckIds.add(nextTarget.id);
              }

              let prevX = orbX;""", """                  if (!cand.alive || struckIds.has(cand.id) || !this.canTarget(cand) || zapCannotHurt(CREATURES[cand.type])) continue;
                  const d = Math.hypot(cand.x - prev.x, cand.y - prev.y);
                  if (d <= bestDist) {
                    bestDist = d;
                    nextTarget = cand;
                  }
                }
                if (!nextTarget) break;
                struck.push(nextTarget);
                struckIds.add(nextTarget.id);
              }

              let prevX = orbX;""")
# Poison Fog damage branch, right after the Spike Pit's.
rep(E, """            this.spawnBurst(def.pad.x + (Math.random() - 0.5) * 32, def.pad.y, st.slow ? '#a855f7' : '#38e0ff', 4);
            sound.sfx('spike', 155);
          }
        }
      } else if (def.type === 'gravity') {""", """            this.spawnBurst(def.pad.x + (Math.random() - 0.5) * 32, def.pad.y, st.slow ? '#a855f7' : '#38e0ff', 4);
            sound.sfx('spike', 155);
          }
        }
      } else if (def.type === 'fog') {
        // S-198 Poison Fog: every ground creature in the cloud takes acid damage (armor and resist do not count),
        // cannot regrow health while in it and for 1 second after, and loses its armor while in it and for
        // armorShred seconds after. Fliers pass over it. No sound (Mr. Scott, Dec 12). The Balance Lab fights the
        // same way (behavior 'spike', acid damage).
        const rangePx = (st.radius || 3) * this.RANGE_UNIT_PX;
        for (const cr of this.creatures) {
          if (!cr.alive || this.isFlying(cr)) continue;
          if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx) {
            this.damageCreature(cr, (st.dps || 0) * rateBoost * dt, {
              damageType: 'acid',
              isDot: true,
              corrode: 1.0,
              armorShred: st.armorShred,
              source: def.type,
              sourceDef: def,
            });
          }
        }
      } else if (def.type === 'gravity') {""")
# The Frostfang Wyrm's breath skips flat trail traps.
rep(E, """            if (d.type === 'spike' || (d.frozenTimer || 0) > 0) continue;""", """            if (d.type === 'spike' || d.type === 'fog' || (d.frozenTimer || 0) > 0) continue;""")
# Placement preview and drawing: the Fog lies flat on the road like the Spike Pit.
rep(E, """        const isFlatTrap = this.buildSel === 'spike' || this.buildSel === 'gravity';""", """        const isFlatTrap = this.buildSel === 'spike' || this.buildSel === 'gravity' || this.buildSel === 'fog';""")
rep(E, """    // 1. Flat trail traps (Spike Pit & Gravity Snare) lie recessed in the trail under walking creatures
    for (const def of this.defenders) {
      if (def.type === 'spike' || def.type === 'gravity') {
        this.drawDefenderSprite(ctx, def);
      }
    }""", """    // 1. Flat trail traps (Spike Pit, Gravity Snare, Poison Fog) lie recessed in the trail under walking creatures
    for (const def of this.defenders) {
      if (def.type === 'spike' || def.type === 'gravity' || def.type === 'fog') {
        this.drawDefenderSprite(ctx, def);
      }
    }""")
rep(E, """    for (const def of this.defenders) {
      if (def.type === 'spike' || def.type === 'gravity') continue;
      items.push({ y: def.pad.y, draw: () => this.drawDefenderSprite(ctx, def) });
    }""", """    for (const def of this.defenders) {
      if (def.type === 'spike' || def.type === 'gravity' || def.type === 'fog') continue;
      items.push({ y: def.pad.y, draw: () => this.drawDefenderSprite(ctx, def) });
    }""")
rep(E, """    items.sort((a, b) => a.y - b.y);
    for (const it of items) {
      it.draw();
    }
""", """    items.sort((a, b) => a.y - b.y);
    for (const it of items) {
      it.draw();
    }

    // S-198: the Poison Fog cloud hangs over the road, over the creatures walking through it.
    this.drawFogClouds(ctx);
""")
rep(E, """  private drawDefenderSprite(ctx: CanvasRenderingContext2D, def: DefenderRuntime) {
    const sprite = this.sprites?.sprites[def.type as SpriteKey];
    const { x, y } = def.pad;
    const isSelected = def === this.selectedDef;
    const isFlatTrap = def.type === 'spike' || def.type === 'gravity';""", """  // S-198 look: AI Studio may restyle (Mr. Scott, Dec 12: a bright yellow-green toxic cloud with slow bubbles; the
  // creatures inside are tinted by the corrode tint; no sound). The cloud covers the Fog's damage radius exactly.
  private drawFogClouds(ctx: CanvasRenderingContext2D) {
    const calm = this.isCalmMotion();
    for (const def of this.defenders) {
      if (def.type !== 'fog') continue;
      const r = (this.getDefenderStats(def).radius || 3) * this.RANGE_UNIT_PX;
      const { x, y } = def.pad;
      const t = calm ? 0 : this.clock;
      ctx.save();
      // A low cloud of overlapping puffs that drift slowly, brightest in the middle.
      for (let k = 0; k < 5; k++) {
        const ang = def.pulsePhase + k * 1.257 + t * 0.25;
        const px = x + (k === 0 ? 0 : Math.cos(ang) * r * 0.42);
        const py = y + (k === 0 ? 0 : Math.sin(ang) * r * 0.22);
        const pr = k === 0 ? r : r * 0.62;
        const g = ctx.createRadialGradient(px, py, pr * 0.1, px, py, pr);
        g.addColorStop(0, 'rgba(217, 249, 157, 0.42)');
        g.addColorStop(0.6, 'rgba(163, 230, 53, 0.30)');
        g.addColorStop(1, 'rgba(132, 204, 22, 0)');
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.ellipse(px, py, pr, pr * 0.62, 0, 0, Math.PI * 2);
        ctx.fill();
      }
      // Slow bubbles rising inside the cloud
      ctx.strokeStyle = 'rgba(236, 252, 203, 0.9)';
      ctx.lineWidth = 2;
      for (let i = 0; i < 7; i++) {
        const seed = def.pulsePhase * 7 + i * 1.91;
        const life = (t * 0.35 + i / 7) % 1;
        const bx = x + Math.sin(seed * 3.7) * r * 0.62;
        const by = y + Math.cos(seed * 2.3) * r * 0.32 - life * 26;
        ctx.globalAlpha = calm ? 0.6 : Math.sin(life * Math.PI) * 0.9;
        ctx.beginPath();
        ctx.arc(bx, by, 3 + (i % 3) * 1.5, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.restore();
    }
  }

  private drawDefenderSprite(ctx: CanvasRenderingContext2D, def: DefenderRuntime) {
    const sprite = this.sprites?.sprites[def.type as SpriteKey];
    const { x, y } = def.pad;
    const isSelected = def === this.selectedDef;
    const isFlatTrap = def.type === 'spike' || def.type === 'gravity' || def.type === 'fog';""")
rep(E, """        : cr.type === 'tiderunner'
        ? 74
        : 58;""", """        : cr.type === 'tiderunner'
        ? 74
        : cr.type === 'barnaclebrute'
        ? 110
        : cr.type === 'jellydrifter'
        ? 82
        : 58;""")

P = 'src/game/sprites.ts'
rep(P, """  | 'mortar'
  | 'thornback'""", """  | 'mortar'
  | 'fog'
  | 'thornback'""")
rep(P, """  | 'tiderunner'
  | 'warden';""", """  | 'tiderunner'
  | 'barnaclebrute'
  | 'jellydrifter'
  | 'warden';""")
# Stand-in pictures (the Spike Pit, the Reef Crab, the Gale Wraith). AI Studio points these at the banked art.
rep(P, """  mortar: '/src/assets/images/sprite_tide_mortar_1797046500113.jpg',
""", """  mortar: '/src/assets/images/sprite_tide_mortar_1797046500113.jpg',
  fog: '/src/assets/images/sprite_spike_pit_1795459979609.jpg',
""")
rep(P, """  tiderunner: '/src/assets/images/sprite_tide_runner_1797046663491.jpg',
""", """  tiderunner: '/src/assets/images/sprite_tide_runner_1797046663491.jpg',
  barnaclebrute: '/src/assets/images/sprite_reef_crab_1796921121809.jpg',
  jellydrifter: '/src/assets/images/sprite_gale_wraith_1795720707207.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  laser: 'b',
  mortar: 'b',
};""", """  laser: 'b',
  mortar: 'b',
  fog: 'b',
};""")
rep(T, """  siren: ['mortar', 'rail'],
  tiderunner: ['tesla', 'flame', 'mortar'],
};""", """  siren: ['mortar', 'rail'],
  tiderunner: ['tesla', 'flame', 'mortar'],
  barnaclebrute: ['fog', 'flame', 'acid'],
  jellydrifter: ['flak', 'harpoon', 'archer'],
};""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """// Tide Mortar the fifth (S-183).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar'
);""", """// Tide Mortar the fifth (S-183), the Poison Fog the sixth (S-198).
export const BUILT_AT_PLAN_LOCK: DefenderType[] = ALL_DEFENDER_ORDER.filter(
  (t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog'
);""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'Atrápalo con Tesla, fuego o una explosión amplia.',
  },
};""", """    esBeats: 'Atrápalo con Tesla, fuego o una explosión amplia.',
  },
  // S-198 (Claude, W4-L4 brief). New Spanish lines for the Spanish teacher review.
  barnaclebrute: {
    id: 'barnaclebrute',
    does: 'A thick shell, and it heals itself fast.',
    beats: 'Fire, acid or Poison Fog stop the healing. Fog also takes off its shell.',
    esDoes: 'Un caparazón grueso, y se cura solo muy rápido.',
    esBeats: 'El fuego, el ácido o la Poison Fog detienen la curación. La niebla también le quita el caparazón.',
  },
  jellydrifter: {
    id: 'jellydrifter',
    does: 'It floats over the road. Zap does nothing to it.',
    beats: 'Use Flak, a Harpoon or arrows.',
    esDoes: 'Flota sobre el camino. Los rayos no le hacen nada.',
    esBeats: 'Usa Flak, un Harpoon o flechas.',
  },
};""")

ES = 'src/data/ellSpanish.ts'
rep(ES, """        nameEs: 'Mortero de Asedio',
        descEs: 'Un proyectil enorme. Más lento, pero golpea muy fuerte.',
      },
    },
  },
};""", """        nameEs: 'Mortero de Asedio',
        descEs: 'Un proyectil enorme. Más lento, pero golpea muy fuerte.',
      },
    },
  },
  // S-198 (Claude, Dec 13). New lines for the Spanish teacher review.
  fog: {
    nameEs: 'Niebla Venenosa',
    descEs: 'Se queda en el camino. Las criaturas en la niebla reciben daño, pierden su armadura y no se pueden curar. Máximo 2.',
    spec: {
      a: {
        nameEs: 'Niebla Densa',
        descEs: 'Una nube más amplia.',
      },
      b: {
        nameEs: 'Niebla Corrosiva',
        descEs: 'Quita la armadura por más tiempo y golpea más fuerte.',
      },
    },
  },
};""")
print('S-198 applied')
