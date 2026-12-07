# Fix round 3 (Dec 7, 2026): Lab text and saved-results keys in src/components/PowerPlanPanel.tsx and the
# header comment of src/balance/powerPlanRunner.ts. No numbers change here.
# Usage: python3 -I panel_patch.py STUDIO_ROOT a|b
#   a (S-FR3a): 8-seed tune wording; saved-results keys _s100 -> _fr3a (old saved batch healths came from the 4-seed tune).
#   b (S-FR3b): saved-results keys _fr3a -> _fr3b (tower and robot changes move every Power Plan number).
import sys
root, step = sys.argv[1], sys.argv[2]


def patch(rel, pairs):
    p = f'{root}/{rel}'
    s = open(p).read()
    for old, new in pairs:
        if s.count(old) != 1:
            sys.exit(f'{rel}: expected 1 match, found {s.count(old)}: {old[:70]!r}')
        s = s.replace(old, new)
    open(p, 'w').write(s)


if step == 'a':
    patch('src/components/PowerPlanPanel.tsx', [
        ("const STORAGE_KEY = 'rift_runners_lab_power_plan_v1_s100';",
         "const STORAGE_KEY = 'rift_runners_lab_power_plan_v1_fr3a';"),
        ("const BATCH_STORAGE_KEY = 'rift_runners_lab_power_plan_batch_v1_s100';",
         "const BATCH_STORAGE_KEY = 'rift_runners_lab_power_plan_batch_v1_fr3a';"),
        ("// Batch runner for Worlds 5 to 8 (Hard & Expert, 4-seed tune then 8-seed alarms + control), saving after every step.",
         "// Batch runner for Worlds 5 to 8 (Hard & Expert, 8-seed tune then 8-seed alarms + control), saving after every step."),
        ("(4-seed tune, then 8-seed alarms &amp; control)",
         "(8-seed tune, then 8-seed alarms &amp; control)"),
    ])
    patch('src/balance/powerPlanRunner.ts', [
        ("""// Runs the Balance Lab robot on W4-L1 through W4-L5 across 4 seeds, supports
// leave-one-out checks (no newest tower, no Rail Turret, no Flamethrower),
// runs Tune to ramp (matching rerun.py, up to 6 tries), and replays each""",
         """// Runs the Balance Lab robot on the Worlds 4 to 8 stand-in levels across 8 seeds, supports
// leave-one-out checks (no newest tower, no Rail Turret, no Flamethrower, control without Archer),
// runs Tune to ramp (8 seeds, up to 6 tries, fix round 3 aiming), and replays each"""),
    ])
elif step == 'b':
    patch('src/components/PowerPlanPanel.tsx', [
        ("const STORAGE_KEY = 'rift_runners_lab_power_plan_v1_fr3a';",
         "const STORAGE_KEY = 'rift_runners_lab_power_plan_v1_fr3b';"),
        ("const BATCH_STORAGE_KEY = 'rift_runners_lab_power_plan_batch_v1_fr3a';",
         "const BATCH_STORAGE_KEY = 'rift_runners_lab_power_plan_batch_v1_fr3b';"),
    ])
    patch('src/balance/powerPlanRunner.ts', [
        ("    'Rules: Fix D (Rail pierce 3), Overcharge Beam armor pierce, Grounding Nets, W4+ economy (+15% pay per world after W3, kill cap 40x)',",
         "    'Rules: Fix D (Rail pierce 3), Overcharge Beam armor pierce, Grounding Nets, W4+ economy (+15% pay per world after W3, kill cap 40x), Ion Phase Break 3 s, Drone Bay x1.6 vs fliers (fix round 3)',"),
    ])
print('panel patch', step)
