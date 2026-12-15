# S-236 (Claude, Dec 15, W5-L1 stage 2): the Magma Slug and the Ash Imp, and two rules. Fireproof: fire does nothing
# to a creature with fireResist 1 (no damage, no burn), in the game and the Balance Lab. Frost stops the slug's
# healing for 2 seconds (MAGMA_RULES), in both. Intel in English and Spanish, Lab Intel lists, banked sprites.
# No level lists the creatures yet (S-238 adds the waves). Needs S-235 (the Cryo Cannon) first.
# Usage: python3 -I s236_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'piratewraith'
  | 'leviathan';

export interface CreatureDef {""", """  | 'piratewraith'
  | 'leviathan'
  | 'magmaslug'
  | 'ashimp';

export interface CreatureDef {""")
rep(L, """  armor?: number;
  fireResist?: number;
  // S-198: 1 = zap does nothing""", """  armor?: number;
  // S-236: 1 = fireproof. Fire does nothing at all (no damage, no burn); see fireCannotHurt.
  fireResist?: number;
  // S-236: a frost hit stops this creature's healing for MAGMA_RULES.coolSeconds (the Magma Slug).
  frostStopsRegen?: boolean;
  // S-198: 1 = zap does nothing""")
rep(L, """    gravityResist: 0.95,
    noHold: true,
  },
};
""", """    gravityResist: 0.95,
    noHold: true,
  },
  // S-236: World 5 Level 1 creatures, the planned numbers (Power Plan, locked Dec 9). Do not change without Claude.
  // Both are fireproof (fireResist 1: fire does nothing, fireCannotHurt). The Magma Slug heals 5% of its health a
  // second; acid, the Poison Fog or a frost hit stop the healing (frost for MAGMA_RULES.coolSeconds).
  // The Ash Imp flies and comes in flocks.
  magmaslug: {
    id: 'magmaslug',
    name: 'Magma Slug',
    hp: 380,
    speed: 0.8,
    anchor: 3,
    shards: 9,
    hit: 18,
    size: 1.2,
    fireResist: 1,
    regen: 0.05,
    frostStopsRegen: true,
  },
  ashimp: {
    id: 'ashimp',
    name: 'Ash Imp',
    hp: 70,
    speed: 2.7,
    anchor: 1,
    shards: 2,
    hit: 10,
    size: 1.0,
    flying: true,
    fireResist: 1,
  },
};
""")
rep(L, """export function zapCannotHurt(c: { electricResist?: number } | undefined): boolean {
  return (c?.electricResist || 0) >= 1;
}
""", """export function zapCannotHurt(c: { electricResist?: number } | undefined): boolean {
  return (c?.electricResist || 0) >= 1;
}

// S-236 (Claude, W5-L1 brief; Mr. Scott, Dec 15): fireproof. Fire does nothing to a creature with fireResist 1 (the
// Magma Slug and the Ash Imp): no damage and no burn, so fire never stops its healing. Fire towers still shoot at it
// (a student sees the shot do nothing and learns to pick another tower). The game engine and the Balance Lab both
// follow this. Do not change without Claude.
export function fireCannotHurt(c: { fireResist?: number } | undefined): boolean {
  return (c?.fireResist || 0) >= 1;
}

// S-236 (Claude, W5-L1 brief): a frost hit (the Cryo Cannon, a Blizzard Totem) stops a Magma Slug's healing for
// coolSeconds, the way acid stops every healer. The game engine and the Balance Lab both read this.
export const MAGMA_RULES = {
  coolSeconds: 2,
} as const;
""")

S = 'src/balance/sim.ts'
rep(S, """  laserCannotHurt,
  zapCannotHurt,
  HERO_POWER_ORDER,""", """  laserCannotHurt,
  zapCannotHurt,
  fireCannotHurt,
  MAGMA_RULES,
  HERO_POWER_ORDER,""")
rep(S, """    if (dType === 'fire') {
      typeResist = cfg.fireResist || 0;
    } else if (dType === 'electric') {
      typeResist = cfg.electricResist || 0;
    } else if (dType === 'arrow') {
      typeResist = cfg.arrowResist || 0;
    } else if (dType === 'frost') {
      typeResist = cfg.slowResist || 0;
    } else if (dType === 'gravity') {
      typeResist = cfg.gravityResist || 0;
    } else if (dType === 'laser') {
      typeResist = cfg.laserResist || 0;
      if (typeResist >= 1) return;""", """    if (dType === 'fire') {
      // S-236: fire does nothing to a fireproof creature (no damage, no burn), as in the game.
      if (fireCannotHurt(cfg)) return;
      typeResist = cfg.fireResist || 0;
    } else if (dType === 'electric') {
      typeResist = cfg.electricResist || 0;
    } else if (dType === 'arrow') {
      typeResist = cfg.arrowResist || 0;
    } else if (dType === 'frost') {
      typeResist = cfg.slowResist || 0;
    } else if (dType === 'gravity') {
      typeResist = cfg.gravityResist || 0;
    } else if (dType === 'laser') {
      typeResist = cfg.laserResist || 0;
      if (typeResist >= 1) return;""")
rep(S, """    if (opts?.corrode && opts.corrode > 0) {
      cr.corrodeTimer = Math.max(cr.corrodeTimer, opts.corrode);
    }

    if (dType === 'fire') {""", """    if (opts?.corrode && opts.corrode > 0) {
      cr.corrodeTimer = Math.max(cr.corrodeTimer, opts.corrode);
    }

    // S-236: a frost hit stops a Magma Slug's healing (the Lab's corrode timer only ever stops healing).
    if (dType === 'frost' && cfg.frostStopsRegen) {
      cr.corrodeTimer = Math.max(cr.corrodeTimer, MAGMA_RULES.coolSeconds);
    }

    if (dType === 'fire') {""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """  laserCannotHurt,
  zapCannotHurt,
  WaveDef,
} from '../data/level1';""", """  laserCannotHurt,
  zapCannotHurt,
  fireCannotHurt,
  MAGMA_RULES,
  WaveDef,
} from '../data/level1';""")
rep(E, """  /** S-152B Frostfang Wyrm: torn wing, on the ground for good. */
  landed?: boolean;
}

interface ProjectileRuntime {""", """  /** S-152B Frostfang Wyrm: torn wing, on the ground for good. */
  landed?: boolean;
  /** S-236 Magma Slug: seconds left that it cannot heal after a frost hit (it is drawn dark blue-gray). */
  cooledTimer?: number;
}

interface ProjectileRuntime {""")
rep(E, """    const dType = opts?.damageType || 'physical';

    let typeResist = 0;
    let resistLabel = '';""", """    const dType = opts?.damageType || 'physical';

    // S-236: fire does nothing to a fireproof creature: no damage, no burn (fireCannotHurt).
    if (dType === 'fire' && fireCannotHurt(cfg)) {
      // S-236 look: AI Studio may restyle (a small gray "no harm" puff and the words NO HARM, at most every 1.6 s)
      if (cr.resistTextCd <= 0) {
        cr.resistTextCd = 1.6;
        this.spawnFloatingText(cr.x, cr.y - 56, 'NO HARM', '#cbd5e1', 0.78);
        if (!this.isCalmMotion()) this.spawnBurst(cr.x, cr.y - 26, '#94a3b8', 4);
      }
      return;
    }

    let typeResist = 0;
    let resistLabel = '';""")
rep(E, """    if (opts?.corrode && opts.corrode > 0) {
      cr.corrodeTimer = Math.max(cr.corrodeTimer, opts.corrode);
    }

    if (dType === 'fire') {""", """    if (opts?.corrode && opts.corrode > 0) {
      cr.corrodeTimer = Math.max(cr.corrodeTimer, opts.corrode);
    }

    // S-236: a frost hit stops a Magma Slug's healing for MAGMA_RULES.coolSeconds.
    if (dType === 'frost' && cfg.frostStopsRegen) {
      cr.cooledTimer = Math.max(cr.cooledTimer || 0, MAGMA_RULES.coolSeconds);
    }

    if (dType === 'fire') {""")
rep(E, """      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
      const crCfg = CREATURES[cr.type];
      if (crCfg.regen && crCfg.regen > 0 && cr.corrodeTimer <= 0 && cr.burnTimer <= 0) {""", """      if (cr.burnTimer > 0) {
        cr.burnTimer = Math.max(0, cr.burnTimer - dt);
      }
      // S-236: a cooled Magma Slug cannot heal.
      if ((cr.cooledTimer || 0) > 0) {
        cr.cooledTimer = Math.max(0, (cr.cooledTimer || 0) - dt);
      }
      const crCfg = CREATURES[cr.type];
      if (crCfg.regen && crCfg.regen > 0 && cr.corrodeTimer <= 0 && cr.burnTimer <= 0 && !((cr.cooledTimer || 0) > 0)) {""")
rep(E, """        tintFilter = 'hue-rotate(155deg) brightness(1.35) saturate(1.5)';
      } else if (cr.corrodeTimer > 0) {""", """        tintFilter = 'hue-rotate(155deg) brightness(1.35) saturate(1.5)';
      } else if ((cr.cooledTimer || 0) > 0) {
        // S-236 look: AI Studio may restyle (Mr. Scott, Dec 15: a frost-hit Magma Slug turns dark blue-gray for the
        // 2 seconds it cannot heal)
        tintFilter = 'grayscale(1) sepia(0.4) hue-rotate(175deg) saturate(1.5) brightness(0.62)';
      } else if (cr.corrodeTimer > 0) {""")
rep(E, """        : cr.type === 'cinderimp'
        ? 64
        : cr.type === 'frostwitch'""", """        : cr.type === 'cinderimp' || cr.type === 'ashimp'
        ? 64
        : cr.type === 'magmaslug'
        ? 100
        : cr.type === 'frostwitch'""")

P = 'src/game/sprites.ts'
rep(P, """  | 'piratewraith'
  | 'leviathan'
  | 'warden';""", """  | 'piratewraith'
  | 'leviathan'
  | 'magmaslug'
  | 'ashimp'
  | 'warden';""")
rep(P, """  leviathan: '/src/assets/images/sprite_leviathan_boss_1797142791869.jpg',
""", """  leviathan: '/src/assets/images/sprite_leviathan_boss_1797142791869.jpg',
  magmaslug: '/src/assets/images/sprite_magma_slug_1797305456277.jpg',
  ashimp: '/src/assets/images/sprite_ash_imp_1797305663455.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  piratewraith: ['lens', 'flak', 'harpoon'],
  leviathan: [],
};""", """  piratewraith: ['lens', 'flak', 'harpoon'],
  leviathan: [],
  magmaslug: ['cryo', 'fog', 'acid'],
  ashimp: ['flak', 'harpoon', 'tesla'],
};""")

I = 'src/data/intel.ts'
rep(I, """    esBeats: 'Sube por el camino del este. Un Golem no puede sujetarla. Golpéala fuerte con fuego y con la Poison Fog.',
  },
};""", """    esBeats: 'Sube por el camino del este. Un Golem no puede sujetarla. Golpéala fuerte con fuego y con la Poison Fog.',
  },
  // S-236 (Claude, W5-L1 brief). From World 5 the cards have no audio, so the words stay easy to read.
  // New Spanish lines for the Spanish teacher review.
  magmaslug: {
    id: 'magmaslug',
    does: 'A slug of hot rock. Flame can not harm it. It heals fast.',
    beats: 'Frost or fog will stop the heal.',
    esDoes: 'Una babosa de roca caliente. Las llamas no le hacen daño. Se cura rápido.',
    esBeats: 'La escarcha o la niebla detienen la curación.',
  },
  ashimp: {
    id: 'ashimp',
    does: 'A small imp with wings of ash. It is quick and comes in a flock.',
    beats: 'Flame can not harm it. Use Flak, a Harpoon or a Tesla.',
    esDoes: 'Un diablillo pequeño con alas de ceniza. Es rápido y viene en bandada.',
    esBeats: 'Las llamas no le hacen daño. Usa Flak, un Harpoon o una Tesla.',
  },
};""")
print('S-236 applied')
