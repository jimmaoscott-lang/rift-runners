# Fix round 3 (Dec 7, 2026): Drone Bay gets a job (flier hunter) for a scratch copy of the Studio (8eddb92).
# Usage: python3 -I drone_patch.py STUDIO_ROOT [AIR_BONUS] [BOT]
#   AIR_BONUS default 1.6 (Drone Bay damage against fliers; the Anchor Harpoon already uses 1.6).
#   BOT 1 (default): the robot's damage table counts airBonus against fliers (Power Plan rules only). 0: leave the robot.
import sys

root = sys.argv[1]
bonus = sys.argv[2] if len(sys.argv) > 2 else '1.6'
bot = (sys.argv[3] if len(sys.argv) > 3 else '1') == '1'


def patch(rel, pairs):
    p = f'{root}/{rel}'
    s = open(p).read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            sys.exit(f'{rel}: expected 1 match, found {n}: {old[:70]!r}')
        s = s.replace(old, new)
    open(p, 'w').write(s)


patch('src/balance/planned/plannedDefs.ts', [
    ("""    "behavior": "archer",
    "damageType": "physical",
    "reward": [
      "a",
      "w7-l1"
    ]
  },""", f"""    "behavior": "archer",
    "damageType": "physical",
    "reward": [
      "a",
      "w7-l1"
    ],
    "airBonus": {bonus}
  }},"""),
])

if bot:
    patch('src/balance/bot.ts', [
        ("""  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {
    mult *= cfg.frostWeak;
  }
  if (
    activePowerPlanCtx &&
    cfg.shielded &&""", """  if (activePowerPlanCtx && dType === 'frost' && cfg.frostWeak) {
    mult *= cfg.frostWeak;
  }
  // Fix round 3: towers with an air bonus (Anchor Harpoon, Drone Bay) hit fliers harder, as in sim.ts.
  if (activePowerPlanCtx && cfg.flying && (def as any)?.airBonus) {
    mult *= (def as any).airBonus;
  }
  if (
    activePowerPlanCtx &&
    cfg.shielded &&"""),
    ])
print('drone patch', bonus, 'bot' if bot else 'no bot')
