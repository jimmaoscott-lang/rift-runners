# Fix round 3 (Dec 7, 2026): Ion Beam "Phase Break" for a scratch copy of the Studio (8eddb92).
# A creature hit by an Ion Beam stops phasing for BREAK seconds, so every tower can hit it (Power Plan rules only).
# Usage: python3 -I ion_patch.py STUDIO_ROOT [BREAK_SECONDS] [BOT_VALUE]
#   BREAK_SECONDS default 3. BOT_VALUE (default 2): how much more the robot values a phase breaker against phase creatures.
import sys

root = sys.argv[1]
brk = sys.argv[2] if len(sys.argv) > 2 else '3'
botv = sys.argv[3] if len(sys.argv) > 3 else '2'


def patch(rel, pairs):
    p = f'{root}/{rel}'
    s = open(p).read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            sys.exit(f'{rel}: expected 1 match, found {n}: {old[:70]!r}')
        s = s.replace(old, new)
    open(p, 'w').write(s)


patch('src/balance/sim.ts', [
    ("""  detects?: boolean;
  slowsAir?: boolean;
}
""", """  detects?: boolean;
  slowsAir?: boolean;
  /** Fix round 3: seconds a phase creature stays solid after this tower hits it (Power Plan rules only). */
  breaksPhase?: number;
}
"""),
    ("""  groundUntil: number;
  groundNext: number;
  supportTrackedBy: Set<string>;""", """  groundUntil: number;
  groundNext: number;
  phaseBrokenUntil: number;
  supportTrackedBy: Set<string>;"""),
    ("""      groundUntil: 0,
      groundNext: 0,
      supportTrackedBy: new Set<string>(),""", """      groundUntil: 0,
      groundNext: 0,
      phaseBrokenUntil: 0,
      supportTrackedBy: new Set<string>(),"""),
    ("""    if (this.powerPlanRules && cfg.phase && dType !== 'laser' && dType !== 'true') return;
""", """    if (
      this.powerPlanRules &&
      cfg.phase &&
      dType !== 'laser' &&
      dType !== 'true' &&
      !(cr.phaseBrokenUntil > this.simClock)
    ) {
      return;
    }
    // Fix round 3: an Ion Beam hit makes a phase creature solid for a few seconds (Phase Break).
    if (this.powerPlanRules && cfg.phase && ownerCfg?.breaksPhase) {
      cr.phaseBrokenUntil = Math.max(cr.phaseBrokenUntil, this.simClock + ownerCfg.breaksPhase);
    }
"""),
])

patch('src/balance/bot.ts', [
    ("""    const m = towerDamageMult(t, c);
    let v = m > 0 ? towerPowerPerCrystal(t, pack) * m : 0;
""", f"""    const m = towerDamageMult(t, c);
    let v = m > 0 ? towerPowerPerCrystal(t, pack) * m : 0;
    // Fix round 3: a phase breaker lets every other tower hit phase creatures.
    if (m > 0 && activePowerPlanCtx && cfg.phase && (getDef(t) as any)?.breaksPhase) v *= {botv};
"""),
])

patch('src/balance/planned/plannedDefs.ts', [
    ("""  fieldLimit?: number;
""", """  fieldLimit?: number;
  breaksPhase?: number;
"""),
    ("""      "a",
      "w8-l1"
    ],
    "problem": "phase"
  },""", f"""      "a",
      "w8-l1"
    ],
    "problem": "phase",
    "breaksPhase": {brk}
  }},"""),
])
print('ion patch', brk, botv)
