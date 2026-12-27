"""S-491 on a scratch Studio copy (Dec 27, Test 221): a fallen hydra's three small ones come out one behind the other along the road, so a student can
count them; the Rift Hydra card says to slow them; the Lab's Intel cards plan follows the card. Usage: python3 s491_patch.py STUDIO_COPY"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = sys.argv[1]
def rep(f, a, b):
    p = os.path.join(R, f); t = open(p, encoding='utf-8').read(); assert t.count(a) == 1, (f, t.count(a), a[:70]); open(p, 'w', encoding='utf-8').write(t.replace(a, b))
G = 'src/game/CanvasBattleEngine.ts'
rep(G, """            cfg.splitsInto.type,
            childHpMult,
            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true,
            cr.pathIdx
          );""", """            cfg.splitsInto.type,
            childHpMult,
            // S-491: a hydra's three come out one behind the other along the road (one ahead, one behind), so a student can count three. The Lab has the same line.
            Math.min(0.95, Math.max(0.02, cr.s + (cr.type === 'rifthydra' ? (1 - i) * 0.022 : 0))),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true,
            cr.pathIdx
          );""")
rep('src/balance/sim.ts', """            Math.min(0.95, Math.max(0.02, cr.s)),
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true
          );""", """            Math.min(0.95, Math.max(0.02, cr.s + (cr.type === 'rifthydra' ? (1 - i) * 0.022 : 0))), // S-491, as in the game
            Math.max(-24, Math.min(24, cr.lane + offset)),
            true
          );""")
rep('src/balance/testPlans.ts', "  rifthydra: ['starfall', 'mortar', 'photonspire'],\n", "  rifthydra: ['frost', 'mortar', 'starfall'], // S-491: the card says to slow the three down, then blast them\n")
rep('src/data/intel.ts', "So a hydra is two jobs: drop the big beast, then stop the three.'", "So a hydra is two jobs. Drop the big beast. Then slow the three down and blast them.'")
rep('src/data/intel.ts', "Así que una hidra son dos trabajos: tumbar a la bestia grande y luego parar a las tres.'", "Así que una hidra son dos trabajos. Tumba a la bestia grande. Luego haz ir más lento a las tres y usa una explosión.'")
rep('src/game/sprites.ts', "  vaultdrake: [[0.678, 0.699]],\n};", "  vaultdrake: [[0.678, 0.699]],\n  // S-491: between the Rift Hydra's necks, and behind its front leg.\n  rifthydra: [[0.678, 0.222], [0.513, 0.316], [0.451, 0.775]],\n};")
