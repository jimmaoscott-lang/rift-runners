# S-205 (Claude, Dec 13): the Net Boat (a tower that only goes on deep water, at most 2; slows ground and air; Grounding Nets pull
# fliers to the ground; Barbed Nets hurt) and the deep water rule (level.waterPolys: only a waterOnly tower may stand in
# it, and every other tower is kept out), in the game and the Balance Lab. The Lab robot is told to leave the boat alone (S-206
# teaches it water spots). The sprite line points at a stand-in picture. Usage: python3 -I s205_patch.py ROOT
import os, sys
ROOT = sys.argv[1]

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, """  | 'mortar'
  | 'fog';
""", """  | 'mortar'
  | 'fog'
  | 'net';
""")
rep(L, """  burnDps?: number;
}
""", """  burnDps?: number;
  // S-205: Net Boat. Grounding Nets pull a flier to the ground for groundsAir seconds, at most once every groundEvery seconds per flier.
  groundsAir?: number;
  groundEvery?: number;
}
""")
rep(L, """  groundOnly?: boolean;
  // S-163: Harpoon Gun.""", """  groundOnly?: boolean;
  // S-205: Net Boat. waterOnly: can only be built on deep water (the level's waterPolys), and no other tower can.
  waterOnly?: boolean;
  // S-163: Harpoon Gun.""")
rep(L, """  noBuildPolys?: Array<{ points: [number, number][]; label?: string }>;""", """  noBuildPolys?: Array<{ points: [number, number][]; label?: string }>;
  // S-205: deep water (points as fractions of the map, like noBuildPolys). Only a waterOnly tower (the Net Boat) can be built
  // here, and no other tower can. Do not list the same shape in noBuildPolys.
  waterPolys?: Array<{ points: [number, number][]; label?: string }>;""")
rep(L, """        stats: { dps: 75.5, radius: 3.0, armorShred: 5 },
      },
    },
  },
};
""", """        stats: { dps: 75.5, radius: 3.0, armorShred: 5 },
      },
    },
  },
  // S-205: Net Boat (World 4 Level 5). A small boat anchored on deep water; it never moves. Slows ground and air creatures in
  // its ring. The planned Net Launcher's numbers. Both specialties open with the tower (no reward path). At most 2 on the field.
  // Grounding Nets pull a flier down for 2.5 s (once every 5 s per flier) so ground towers can hit it. The Balance Lab fights it
  // as a Frost Totem with the same grounding (behavior 'frost'). Do not change without Claude.
  net: {
    id: 'net',
    name: 'Net Boat',
    shortName: 'Net',
    desc: 'Goes on deep water. Its nets slow creatures. At most 2.',
    kind: 'tower',
    cost: 88,
    up: [62, 92],
    waterOnly: true,
    behavior: 'frost',
    damageType: 'frost',
    levels: [
      { range: 8.0, slow: 0.5 },
      { range: 8.0, slow: 0.5 },
      { range: 8.0, slow: 0.5 },
    ],
    spec: {
      a: {
        id: 'a',
        name: 'Grounding Nets',
        desc: 'Nets pull fliers down to the ground.',
        cost: 145,
        stats: { range: 8.5, slow: 0.55, groundsAir: 2.5, groundEvery: 5 },
      },
      b: {
        id: 'b',
        name: 'Barbed Nets',
        desc: 'Nets that hurt.',
        cost: 145,
        stats: { range: 8.5, slow: 0.5, dps: 10 },
      },
    },
  },
};
""")
rep(L, """  'mortar',
  'fog',
];
""", """  'mortar',
  'fog',
  'net',
];
""")

S = 'src/balance/sim.ts'
rep(S, """  fog: 2,
};""", """  fog: 2,
  // S-205: Net Boat, at most 2 (the game reads this list too).
  net: 2,
};""")
rep(S, """      !((this.powerPlanRules || cr.type === 'frostwyrm') && cr.groundUntil > this.simClock)""",
"""      // S-205: Grounding Nets pull a flier down in real levels too (groundUntil is set only by the Wyrm and the Net Boat).
      !(cr.groundUntil > this.simClock)""")
rep(S, """            if (this.powerPlanRules && groundsAir && crCfg.flying && !(cr.groundNext > this.simClock)) {""",
"""            if ((this.powerPlanRules || def.type === 'net') && groundsAir && crCfg.flying && !(cr.groundNext > this.simClock)) {""")
rep(S, """    const u = wx / MAP_W;
    const v = wy / MAP_H;
    if (u < 0.045 || u > 0.945 || v < 0.095 || v > 0.905) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Outside map', kind: 'tower' };
    }
    if ((u < 0.36 && v > 0.79) || (u < 0.24 && v < 0.12)) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Keep HUD clear', kind: 'tower' };
    }
    // S-189: same two ground checks as the game""", """    const u = wx / MAP_W;
    const v = wy / MAP_H;
    if (u < 0.045 || u > 0.945 || v < 0.095 || v > 0.905) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Outside map', kind: 'tower' };
    }
    if ((u < 0.36 && v > 0.79) || (u < 0.24 && v < 0.12)) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Keep HUD clear', kind: 'tower' };
    }
    {
      // S-205: deep water (level.waterPolys, same rule as the game). Only a waterOnly tower (the Net Boat) stands in it, with its
      // whole base in the water; no other tower may stand in it or on its shore.
      const wp = this.level.waterPolys || [];
      if ((cfg as { waterOnly?: boolean }).waterOnly) {
        const inside = (x: number, y: number) => wp.some((poly) => this.isInsideNoBuildPoly(x, y, poly.points, 0));
        const all = [[0, 0], [16, 0], [-16, 0], [0, 16], [0, -16]].every(([dx, dy]) => inside(wx + dx, wy + dy));
        if (!all) return { x: wx, y: wy, s: 0, valid: false, reason: 'Boats go on deep water', kind: 'tower' };
        if (Math.hypot(wx - this.campPos.x, wy - this.campPos.y) < 78) {
          return { x: wx, y: wy, s: 0, valid: false, reason: 'Too close to Anchor', kind: 'tower' };
        }
        for (const def of this.defenders) {
          if (Math.hypot(wx - def.pad.x, wy - def.pad.y) < 48) {
            return { x: wx, y: wy, s: 0, valid: false, reason: 'Space occupied', kind: 'tower' };
          }
        }
        return { x: wx, y: wy, s: 0, valid: true, kind: 'tower' };
      }
      if (wp.some((poly) => this.isInsideNoBuildPoly(wx, wy, poly.points, 12))) {
        return { x: wx, y: wy, s: 0, valid: false, reason: 'Deep water', kind: 'tower' };
      }
    }
    // S-189: same two ground checks as the game""")

E = 'src/game/CanvasBattleEngine.ts'
rep(E, """  swoopTimer?: number;
  /** S-152B Frostfang Wyrm: torn wing, on the ground for good. */""", """  swoopTimer?: number;
  /** S-205 Net Boat: seconds until Grounding Nets can pull this flier down again. */
  netCool?: number;
  /** S-152B Frostfang Wyrm: torn wing, on the ground for good. */""")
rep(E, """      if ((cr.swoopTimer || 0) > 0) cr.swoopTimer = Math.max(0, (cr.swoopTimer || 0) - dt);
""", """      if ((cr.swoopTimer || 0) > 0) cr.swoopTimer = Math.max(0, (cr.swoopTimer || 0) - dt);
      if ((cr.netCool || 0) > 0) cr.netCool = Math.max(0, (cr.netCool || 0) - dt);
""")
rep(E, """    // Open-terrain ranged tower validation
    const u = wx / MAP_W;
    const v = wy / MAP_H;
    if (u < 0.045 || u > 0.945 || v < 0.095 || v > 0.905) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Outside map', kind: 'tower' };
    }
    if ((u < 0.36 && v > 0.79) || (u < 0.24 && v < 0.12)) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Keep HUD clear', kind: 'tower' };
    }
""", """    // Open-terrain ranged tower validation
    const u = wx / MAP_W;
    const v = wy / MAP_H;
    if (u < 0.045 || u > 0.945 || v < 0.095 || v > 0.905) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Outside map', kind: 'tower' };
    }
    if ((u < 0.36 && v > 0.79) || (u < 0.24 && v < 0.12)) {
      return { x: wx, y: wy, s: 0, valid: false, reason: 'Keep HUD clear', kind: 'tower' };
    }
    {
      // S-205: deep water (level.waterPolys, same rule as the Balance Lab). Only a waterOnly tower (the Net Boat) stands in it, with
      // its whole base in the water; no other tower may stand in it or on its shore.
      const wp = this.level.waterPolys || [];
      if (cfg.waterOnly) {
        const inside = (x: number, y: number) => wp.some((poly) => this.isInsideNoBuildPoly(x, y, poly.points, 0));
        const all = [[0, 0], [16, 0], [-16, 0], [0, 16], [0, -16]].every(([dx, dy]) => inside(wx + dx, wy + dy));
        if (!all) return { x: wx, y: wy, s: 0, valid: false, reason: 'Boats go on deep water', kind: 'tower' };
        if (Math.hypot(wx - this.campPos.x, wy - this.campPos.y) < 78) {
          return { x: wx, y: wy, s: 0, valid: false, reason: 'Too close to Anchor', kind: 'tower' };
        }
        for (const def of this.defenders) {
          if (Math.hypot(wx - def.pad.x, wy - def.pad.y) < 48) {
            return { x: wx, y: wy, s: 0, valid: false, reason: 'Space occupied', kind: 'tower' };
          }
        }
        return { x: wx, y: wy, s: 0, valid: true, kind: 'tower' };
      }
      if (wp.some((poly) => this.isInsideNoBuildPoly(wx, wy, poly.points, 12))) {
        return { x: wx, y: wy, s: 0, valid: false, reason: 'Deep water', kind: 'tower' };
      }
    }
""")
rep(E, """      } else if (def.type === 'frost') {
        const rangePx = (st.range || 3.8) * this.RANGE_UNIT_PX;
        let slowedAny = false;""", """      } else if (def.type === 'net') {
        // S-205 Net Boat. Slows every creature in its ring (ground and air); Grounding Nets (specialty a) pull a flier down for
        // groundsAir seconds, at most once every groundEvery seconds per flier; Barbed Nets (specialty b) hurt (dps).
        const rangePx = (st.range || 8) * this.RANGE_UNIT_PX;
        const groundsAir = st.groundsAir || 0;
        const groundEvery = st.groundEvery || 5;
        let netted = false;
        for (const cr of this.creatures) {
          if (!cr.alive) continue;
          if (Math.hypot(cr.x - def.pad.x, cr.y - def.pad.y) > rangePx) continue;
          const crCfg = CREATURES[cr.type];
          if (groundsAir && crCfg.flying && !((cr.netCool || 0) > 0)) {
            cr.swoopTimer = Math.max(cr.swoopTimer || 0, groundsAir);
            cr.netCool = groundEvery;
            this.recordSupportEffect(cr, def.type, def);
          }
          if (!crCfg.frostproof) {
            netted = true;
            const resist = crCfg.slowResist || 0;
            const mult = 1 - (st.slow || 0.5) * (1 - resist);
            if (mult < cr.slowMult) cr.slowMult = mult;
            cr.slowTimer = Math.max(cr.slowTimer, 0.45 * (1 - resist * 0.5));
            if (mult < 1) this.recordSupportEffect(cr, def.type, def);
          }
          if (st.dps) {
            this.damageCreature(cr, st.dps * rateBoost * dt, { damageType: 'frost', isDot: true, source: def.type, sourceDef: def });
          }
        }
        if (netted && Math.random() < dt * 2.2) {
          // S-205 look: AI Studio may restyle
          this.rings.push({ x: def.pad.x, y: def.pad.y, r0: 16, r1: rangePx * 0.85, color: '#a7f3d0', lineWidth: 2.5, age: 0, life: 0.65 });
        }
      } else if (def.type === 'frost') {
        const rangePx = (st.range || 3.8) * this.RANGE_UNIT_PX;
        let slowedAny = false;""")
for old, new in (("""            : this.buildSel === 'frost'
            ? 102""", """            : this.buildSel === 'frost' || this.buildSel === 'net'
            ? 102"""), ("""        : def.type === 'frost'
        ? 102""", """        : def.type === 'frost' || def.type === 'net'
        ? 102""")):
    rep(E, old, new)

P = 'src/game/sprites.ts'
rep(P, """  | 'fog'
  | 'thornback'""", """  | 'fog'
  | 'net'
  | 'thornback'""")
rep(P, """  fog: '/src/assets/images/sprite_poison_fog_1797128165989.jpg',
""", """  fog: '/src/assets/images/sprite_poison_fog_1797128165989.jpg',
  // S-205: stand-in picture (the Frost Totem). AI Studio points this at the banked Net Boat.
  net: '/src/assets/images/sprite_frost_totem_1795459978997.jpg',
""")

T = 'src/balance/testPlans.ts'
rep(T, """  fog: 'b',
};""", """  fog: 'b',
  net: 'a',
};""")

PL = 'src/balance/planned/plannedLevels.ts'
rep(PL, """(t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog'
);""", """(t) => t !== 'flak' && t !== 'flame' && t !== 'harpoon' && t !== 'laser' && t !== 'mortar' && t !== 'fog' && t !== 'net'
);""")

B = 'src/balance/bot.ts'
rep(B, """  const availableTowers = level.defenders.filter((t) => getDef(t).kind === 'tower');""",
"""  // S-205: the robot leaves the Net Boat alone until it has water spots (S-206).
  const availableTowers = level.defenders.filter((t) => getDef(t).kind === 'tower' && !(getDef(t) as { waterOnly?: boolean }).waterOnly);""", count=3)
rep(B, """  const allAvailable = level.defenders;""", """  const allAvailable = level.defenders.filter((t) => !(getDef(t) as { waterOnly?: boolean }).waterOnly);""", count=2)
rep(B, """      const legalTypes = level.defenders.filter((t) => canAddDefenderType(t, child));""",
"""      const legalTypes = level.defenders.filter((t) => !(getDef(t) as { waterOnly?: boolean }).waterOnly && canAddDefenderType(t, child));""")
rep(B, """  if (level.noBuildPolys) {
    for (const poly of level.noBuildPolys) {
      if (isInsideNoBuildPoly(wx, wy, poly.points, 12)) {
        return { valid: false, x: wx, y: wy, pathS: nearest.s };
      }
    }
  }
  if (towerGroundReason""", """  if (level.noBuildPolys) {
    for (const poly of level.noBuildPolys) {
      if (isInsideNoBuildPoly(wx, wy, poly.points, 12)) {
        return { valid: false, x: wx, y: wy, pathS: nearest.s };
      }
    }
  }
  // S-205: no ordinary tower spot on deep water.
  if (level.waterPolys) {
    for (const poly of level.waterPolys) {
      if (isInsideNoBuildPoly(wx, wy, poly.points, 12)) {
        return { valid: false, x: wx, y: wy, pathS: nearest.s };
      }
    }
  }
  if (towerGroundReason""")

ES = 'src/data/ellSpanish.ts'
rep(ES, """        nameEs: 'Niebla Corrosiva',
        descEs: 'Quita la armadura por más tiempo y golpea más fuerte.',
      },
    },
  },
""", """        nameEs: 'Niebla Corrosiva',
        descEs: 'Quita la armadura por más tiempo y golpea más fuerte.',
      },
    },
  },
  // S-205 (Claude, Dec 13). New lines for the Spanish teacher review.
  net: {
    nameEs: 'Bote de Redes',
    descEs: 'Va en aguas profundas. Sus redes frenan a las criaturas. Máximo 2.',
    spec: {
      a: {
        nameEs: 'Redes de Tierra',
        descEs: 'Las redes bajan a los voladores al suelo.',
      },
      b: {
        nameEs: 'Redes de Púas',
        descEs: 'Redes que hacen daño.',
      },
    },
  },
""")
print('S-205 patch applied')
