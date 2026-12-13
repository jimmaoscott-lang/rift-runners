# S-204 (Claude, Dec 13): the Eel Strike (leaps Golems and Spike Pits), the Pirate Wraith (camo; visible on Easy), the
# Leviathan (boss, Deep Call, a Golem cannot hold it), Intel and Spanish, Lab lists. Sprite lines point at stand-in pictures;
# AI Studio swaps them for the banked art. Usage: python3 -I s204_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'barnaclebrute'
  | 'jellydrifter';""", """  | 'barnaclebrute'
  | 'jellydrifter'
  | 'eelstrike'
  | 'piratewraith'
  | 'leviathan';""")
rep(L, """  // S-198: 1 = zap does nothing (the Jelly Drifter), so a Tesla never aims or chains to it (zapCannotHurt).
  electricResist?: number;""", """  // S-198: 1 = zap does nothing (the Jelly Drifter), so a Tesla never aims or chains to it (zapCannotHurt).
  electricResist?: number;
  // S-204: the Eel Strike leaps a Stone Golem (never held) and a Spike Pit (no damage). It does not leap a Poison Fog or a Gravity Snare.
  leapsTraps?: boolean;
  // S-204: a Stone Golem can never hold it (the Leviathan).
  noHold?: boolean;
  // S-204: a camo creature that is plainly visible and shootable on Easy (a faint shimmer). Normal and up: camo as usual.
  camoEasyVisible?: boolean;""")
rep(L, """  callHp: 1.6,
} as const;
""", """  callHp: 1.6,
} as const;

// S-204 (Claude, W4-L5 brief): the Leviathan's Deep Call. Under each of these shares of its health it calls callCount
// Eel Strikes beside it (health multiplier callHp). The game engine and the Balance Lab both read this.
// Do not change without Claude.
export const LEVIATHAN_RULES = {
  callAt: [0.66, 0.33],
  callCount: 3,
  callHp: 1,
} as const;
""")
rep(L, """    flying: true,
    electricResist: 1,
  },
};

export const HERO_POWERS""", """    flying: true,
    electricResist: 1,
  },
  // S-204: World 4 Level 5 creatures. Planned numbers (Power Plan), with the W4-L5 brief's changes: the Leviathan's health is
  // 1,600 (plan 3,200). The Eel Strike is new (Mr. Scott, Dec 12). Do not change without Claude.
  eelstrike: {
    id: 'eelstrike',
    name: 'Eel Strike',
    hp: 150,
    speed: 2.2,
    anchor: 2,
    shards: 5,
    hit: 10,
    size: 1.0,
    slowResist: 0.3,
    leapsTraps: true,
  },
  piratewraith: {
    id: 'piratewraith',
    name: 'Pirate Wraith',
    hp: 190,
    speed: 1.6,
    anchor: 2,
    shards: 6,
    hit: 18,
    size: 1.0,
    flying: true,
    arrowResist: 0.4,
    camo: true,
    camoEasyVisible: true,
  },
  leviathan: {
    id: 'leviathan',
    name: 'The Leviathan',
    hp: 1600,
    speed: 0.5,
    anchor: 14,
    shards: 90,
    hit: 18,
    size: 1.6,
    isBoss: true,
    armor: 0.5,
    fireResist: 0.3,
    slowResist: 0.6,
    gravityResist: 0.95,
    noHold: true,
  },
};

export const HERO_POWERS""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, "  FROSTFANG_RULES,\n", "  FROSTFANG_RULES,\n  LEVIATHAN_RULES,\n")
rep(E, """    return isTargetable(CREATURES[cr.type].camo, cr.x, cr.y, this.lensRings);""",
"""    // S-204: on Easy a Pirate Wraith is plainly visible and shootable (camoEasyVisible).
    const cd = CREATURES[cr.type];
    return isTargetable(cd.camo && !(cd.camoEasyVisible && this.difficulty === 'easy'), cr.x, cr.y, this.lensRings);""")
rep(E, """    if (!this.canTarget(cr)) ctx.globalAlpha = 0.35;
""", """    if (!this.canTarget(cr)) ctx.globalAlpha = 0.35;
    // S-204 look: AI Studio may restyle. On Easy a Pirate Wraith shimmers (faint, still shootable).
    else if (CREATURES[cr.type].camoEasyVisible && this.difficulty === 'easy') ctx.globalAlpha = 0.62 + 0.18 * Math.sin(cr.animPhase * 1.7);
""")
rep(E, """          if (!cr.alive || this.isFlying(cr)) continue;
          if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx) {
            hitAny = true;
            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: 'physical',""", """          if (!cr.alive || this.isFlying(cr)) continue;
          if (CREATURES[cr.type].leapsTraps) continue; // S-204: the Eel Strike leaps a Spike Pit
          if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= rangePx) {
            hitAny = true;
            this.damageCreature(cr, (st.dps || 12) * rateBoost * dt, {
              damageType: 'physical',""")
rep(E, """            if (!cr.alive || cr.heldBy || this.isFlying(cr) || def.holding.length >= holdCap) continue;
            if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= 68) {""", """            if (!cr.alive || cr.heldBy || this.isFlying(cr) || def.holding.length >= holdCap) continue;
            // S-204: the Eel Strike leaps over a Golem and the Leviathan is too big to hold.
            if (CREATURES[cr.type].leapsTraps || CREATURES[cr.type].noHold) continue;
            if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) <= 68) {""")
rep(E, """      } else if (cr.type === 'ironwarden') {
        // The Iron Warden boss""", """      } else if (cr.type === 'leviathan') {
        // S-204 The Leviathan. Deep Call: under each share of its health in LEVIATHAN_RULES.callAt it calls callCount Eel Strikes beside it.
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, LEVIATHAN_RULES.callCount);
        if (k < LEVIATHAN_RULES.callAt.length && frac < LEVIATHAN_RULES.callAt[k]) {
          cr.summonsUsed += LEVIATHAN_RULES.callCount;
          for (let j = 0; j < LEVIATHAN_RULES.callCount; j++) {
            this.spawnCreature('eelstrike', LEVIATHAN_RULES.callHp, Math.max(0.01, cr.s - 0.02), (j - 1) * 18, false, cr.pathIdx);
          }
          // S-204 look: AI Studio may restyle
          this.spawnBurst(cr.x, cr.y - 10, '#38bdf8', 14);
          this.spawnFloatingText(cr.x, cr.y - 124, 'DEEP CALL!', '#7dd3fc', 1.1);
        }
      } else if (cr.type === 'ironwarden') {
        // The Iron Warden boss""")
rep(E, """            : cr.type === 'frostwyrm'
            ? 'THE WYRM FALLS!'
            : 'THORNKING FALLS!';""", """            : cr.type === 'frostwyrm'
            ? 'THE WYRM FALLS!'
            : cr.type === 'leviathan'
            ? 'THE LEVIATHAN FALLS!'
            : 'THORNKING FALLS!';""")
rep(E, """      cr.type === 'frostwyrm'
        ? 144
        : cr.type === 'ironwarden'""", """      cr.type === 'frostwyrm' || cr.type === 'leviathan'
        ? 144
        : cr.type === 'ironwarden'""")
rep(E, """        : cr.type === 'jellydrifter'
        ? 82
        : 58;""", """        : cr.type === 'jellydrifter'
        ? 82
        : cr.type === 'eelstrike'
        ? 70
        : cr.type === 'piratewraith'
        ? 84
        : 58;""")

S = 'src/balance/sim.ts'
rep(S, "  HERO_POWER_ORDER,\n", "  HERO_POWER_ORDER,\n  LEVIATHAN_RULES,\n")
rep(S, """  private canTarget(cr: CreatureRuntime): boolean {
    return camoVisible(cr, this.detectRings);""", """  private canTarget(cr: CreatureRuntime): boolean {
    // S-204: on Easy a Pirate Wraith is plainly visible (camoEasyVisible), as in the game.
    if ((cr.cfg as any).camoEasyVisible && this.difficulty === 'easy') return true;
    return camoVisible(cr, this.detectRings);""")
rep(S, """      } else if (cr.type === 'ironwarden') {
        // Iron Warden boss""", """      } else if (cr.type === 'leviathan') {
        // S-204 Deep Call (as in the game): under each share in LEVIATHAN_RULES.callAt it calls callCount Eel Strikes beside it.
        const frac = cr.hp / Math.max(1, cr.maxHp);
        const k = cr.summonsUsed / Math.max(1, LEVIATHAN_RULES.callCount);
        if (k < LEVIATHAN_RULES.callAt.length && frac < LEVIATHAN_RULES.callAt[k]) {
          cr.summonsUsed += LEVIATHAN_RULES.callCount;
          for (let j = 0; j < LEVIATHAN_RULES.callCount; j++) this.spawnCreature('eelstrike', LEVIATHAN_RULES.callHp, Math.max(0.01, cr.s - 0.02), (j - 1) * 18);
        }
      } else if (cr.type === 'ironwarden') {
        // Iron Warden boss""")
rep(S, """        for (const cr of this.creatures) {
          if (!cr.alive || this.isCreatureFlying(cr)) continue;
          if (within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)) {
            // S-198""", """        for (const cr of this.creatures) {
          if (!cr.alive || this.isCreatureFlying(cr)) continue;
          if ((cr.cfg as any).leapsTraps) continue; // S-204: the Eel Strike leaps a Spike Pit
          if (within(cr.x - def.pad.x, cr.y - def.pad.y, rangePx)) {
            // S-198""")
rep(S, """            if (!cr.alive || cr.heldBy || this.isCreatureFlying(cr) || def.holding.length >= holdCap) {
              continue;
            }""", """            if (!cr.alive || cr.heldBy || this.isCreatureFlying(cr) || def.holding.length >= holdCap) {
              continue;
            }
            if ((cr.cfg as any).leapsTraps || (cr.cfg as any).noHold) continue; // S-204: leaps the Golem; too big to hold""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'Usa Flak, un Harpoon o flechas.',
  },
};""", """    esBeats: 'Usa Flak, un Harpoon o flechas.',
  },
  // S-204 (Claude, W4-L5 brief). New Spanish lines for the Spanish teacher review.
  eelstrike: {
    id: 'eelstrike',
    does: 'A fast eel. It leaps over a Golem or a Spike Pit.',
    beats: 'Hit it as it runs. Use beams and shells, not traps.',
    esDoes: 'Una anguila rápida. Salta sobre un Golem o un Spike Pit.',
    esBeats: 'Golpéala mientras corre. Usa rayos y proyectiles, no trampas.',
  },
  piratewraith: {
    id: 'piratewraith',
    does: 'A ghost that flies. You can not see it without a Lens. It comes from the east.',
    beats: 'Put a Sentinel Lens near the east road, then use Flak or a Harpoon. Arrows do little.',
    esDoes: 'Un fantasma que vuela. No puedes verlo sin una Lens. Viene del este.',
    esBeats: 'Pon una Sentinel Lens cerca del camino del este y usa Flak o un Harpoon. Las flechas hacen poco.',
  },
  leviathan: {
    id: 'leviathan',
    does: 'A sea beast as big as a ship. Its shell is thick. Hurt it and it calls eels.',
    beats: 'It comes up the east road. A Golem can not hold it. Hit it hard with fire and the Poison Fog.',
    esDoes: 'Una bestia marina grande como un barco. Su caparazón es grueso. Si la hieres, llama a las anguilas.',
    esBeats: 'Sube por el camino del este. Un Golem no puede sujetarla. Golpéala fuerte con fuego y con la Poison Fog.',
  },
};""")

T = 'src/balance/testPlans.ts'
rep(T, """  jellydrifter: ['flak', 'harpoon', 'archer'],
};""", """  jellydrifter: ['flak', 'harpoon', 'archer'],
  eelstrike: ['laser', 'rail', 'mortar'],
  piratewraith: ['lens', 'flak', 'harpoon'],
  leviathan: [],
};""")

P = 'src/game/sprites.ts'
rep(P, """  | 'jellydrifter'
  | 'warden';""", """  | 'jellydrifter'
  | 'eelstrike'
  | 'piratewraith'
  | 'leviathan'
  | 'warden';""")
rep(P, """  jellydrifter: '/src/assets/images/sprite_jelly_drifter_1797128447318.jpg',
""", """  jellydrifter: '/src/assets/images/sprite_jelly_drifter_1797128447318.jpg',
  // S-204: stand-in pictures (the Tide Runner, the Gale Wraith and the Frostfang Wyrm). AI Studio points these at the banked art.
  eelstrike: '/src/assets/images/sprite_tide_runner_1797046663491.jpg',
  piratewraith: '/src/assets/images/sprite_gale_wraith_1795720707207.jpg',
  leviathan: '/src/assets/images/sprite_frostfang_wyrm_boss_1796913510250.jpg',
""")
print('S-204 patch applied')
