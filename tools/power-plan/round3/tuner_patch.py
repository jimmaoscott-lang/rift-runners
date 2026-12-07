# Fix round 3 (Dec 7, 2026): Tune to ramp changes for a scratch copy of src/balance/powerPlanRunner.ts (Studio 8eddb92).
# Usage: python3 -I tuner_patch.py POWERPLANRUNNER_TS VARIANT
#   A: tune on the 8 alarm seeds, old aiming and old stop rule (stop within 5 points).
#   B: A, plus stop only within 2.5 points, aim with a line fitted through the tries near the target,
#      keep the next try inside the bracket, and never rerun a health already tried. (Chosen, S-FR3a.)
#   B4: B on the old 4 seeds (to separate the effect of the seeds from the effect of the aiming).
import sys

path, variant = sys.argv[1], sys.argv[2]
s = open(path).read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:70]!r}')
    s = s.replace(old, new)


# 1. Seeds: Tune uses the same 8 seeds as the alarm runs.
if variant in ('A', 'B'):
    rep(
        """export const POWER_PLAN_SEEDS: readonly number[] = [101, 202, 303, 404];
export const POWER_PLAN_ALARM_SEEDS: readonly number[] = [
  101, 202, 303, 404, 505, 606, 707, 808,
];
export const POWER_PLAN_TUNE_MAX_TRIES = 6;""",
        """export const POWER_PLAN_ALARM_SEEDS: readonly number[] = [
  101, 202, 303, 404, 505, 606, 707, 808,
];
/** Seeds for Tune to ramp. Fix round 3: the same 8 seeds as the alarm runs (was 4: 101, 202, 303, 404). */
export const POWER_PLAN_SEEDS: readonly number[] = POWER_PLAN_ALARM_SEEDS;
export const POWER_PLAN_TUNE_MAX_TRIES = 6;""")

if variant in ('B', 'B4'):
    rep(
        """export const POWER_PLAN_TUNE_MAX_TRIES = 6;
""",
        """export const POWER_PLAN_TUNE_MAX_TRIES = 6;
/** Fix round 3: a try ends the tune early only when it lands this close to the ramp target (was 5). */
export const POWER_PLAN_TUNE_STOP_WITHIN = 2.5;
""")
    # Stop rule
    rep(
        """      if (Math.abs(s - rampTargetPct) <= 5 && lw >= 90) {
        break;
      }
""",
        """      if (Math.abs(s - rampTargetPct) <= POWER_PLAN_TUNE_STOP_WITHIN && lw >= 90) {
        break;
      }
""")
    # Aiming: replace the secant step with a fit through the nearby tries, kept inside the bracket.
    rep(
        """      if (lo && hi) {
        const [b1, s1] = lo;
        const [b2, s2] = hi;
        const f = (s1 - rampTargetPct) / Math.max(1e-6, s1 - s2);
        b = Math.exp(Math.log(b1) + f * (Math.log(b2) - Math.log(b1)));
      } else if (lo) {""",
        """      if (lo && hi) {
        const [b1, s1] = lo;
        const [b2, s2] = hi;
        const f = (s1 - rampTargetPct) / Math.max(1e-6, s1 - s2);
        b = Math.exp(Math.log(b1) + f * (Math.log(b2) - Math.log(b1)));
        // Fix round 3: aim with a straight line (score against log health) fitted through every
        // try within 20 points of the target, so one noisy try cannot pull the next guess far off.
        const near = tries
          .map((t) => ({
            x: Math.log(t.step.balanceScale),
            y: tuneScore(t.step.labWinPct, t.step.labAnchorPct),
          }))
          .filter((p) => Math.abs(p.y - rampTargetPct) <= 20);
        if (near.length >= 3) {
          const mx = near.reduce((a, p) => a + p.x, 0) / near.length;
          const my = near.reduce((a, p) => a + p.y, 0) / near.length;
          let sxx = 0;
          let sxy = 0;
          for (const p of near) {
            sxx += (p.x - mx) * (p.x - mx);
            sxy += (p.x - mx) * (p.y - my);
          }
          const slope = sxx > 1e-12 ? sxy / sxx : 0;
          if (slope < 0) {
            b = Math.exp(mx + (rampTargetPct - my) / slope);
          }
        }
        // Stay strictly between the highest health that read too easy and the lowest that read too hard.
        let easyB = -Infinity;
        let hardB = Infinity;
        for (const t of tries) {
          const ts = tuneScore(t.step.labWinPct, t.step.labAnchorPct);
          if (ts > rampTargetPct) easyB = Math.max(easyB, t.step.balanceScale);
          else hardB = Math.min(hardB, t.step.balanceScale);
        }
        if (easyB < hardB) {
          const pad = (hardB - easyB) * 0.15;
          b = Math.min(hardB - pad, Math.max(easyB + pad, b));
        }
      } else if (lo) {""")
    # Never rerun a health already tried (the same seeds give the same answer).
    rep(
        """        b = roundedB / (rampTargetPct - s > 25 ? 1.3 : 1.12);
      }
    }
""",
        """        b = roundedB / (rampTargetPct - s > 25 ? 1.3 : 1.12);
      }
      const nextB = Number(Math.max(0.05, Math.min(2.0, b)).toFixed(3));
      if (tries.some((t) => t.step.balanceScale === nextB)) {
        break;
      }
    }
""")

open(path, 'w').write(s)
print('patched', variant, path)
