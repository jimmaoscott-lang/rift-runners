import sys
root = sys.argv[1]
def patch(path, pairs):
    p = root + path; s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70]); s = s.replace(a, b)
    open(p, 'w').write(s)
patch('/src/balance/sim.ts', [
("""    // CanvasBattleEngine.ts lines 1465-1479
    if (this.powerPlanRules) {
      const locked = (this.level as LevelConfig & { lockedSpecs?: Record<string, 'a' | 'b'> })
        .lockedSpecs?.[def.type];
      if (locked === specChoice) {
        specChoice = specChoice === 'a' ? 'b' : 'a';
      }
    }
""", """    // CanvasBattleEngine.ts lines 1465-1479
    // S-144: a locked specialty (reward rule) cannot be bought on real levels either, so the robot takes the other one.
    {
      const locked = (this.level as LevelConfig & { lockedSpecs?: Record<string, 'a' | 'b'> })
        .lockedSpecs?.[def.type];
      if (locked === specChoice) {
        specChoice = specChoice === 'a' ? 'b' : 'a';
      }
    }
"""),
("""              dmg: st.dmg || 22,
              splashRadius: (st.splash || 2.3) * RANGE_UNIT_PX,
            });
          }
        }
      } else if (behavior === 'acid') {""", """              dmg: st.dmg || 22,
              // S-144: an air-only cannon with no splash (Seeker Flak) hits one target, as in the game.
              splashRadius: (st.splash || (defCfg.airOnly ? 0 : 2.3)) * RANGE_UNIT_PX,
            });
          }
        }
      } else if (behavior === 'acid') {"""),
])
patch('/src/balance/bot.ts', [
("""function beh(t: string): DefenderType {
  if (!activePowerPlanCtx) return t as DefenderType;
  return getDef(t)?.behavior ?? (t as DefenderType);
}""", """function beh(t: string): DefenderType {
  // S-144: built towers may name a behavior too (Flak Cannon fights like an Ember Cannon, air only).
  return getDef(t)?.behavior ?? (t as DefenderType);
}"""),
])
print('ok')
