# S-250 (Claude, Dec 15, W5-L2 stage 2): the scout report card. Prewritten here: the card's logic
# (src/lib/scoutReport.ts) and its wiring in App.tsx. AI Studio writes the card itself
# (src/components/ScoutReportCard.tsx). Needs S-247 (the reports). Run after it.
# Usage: python3 -I s250_patch.py ROOT
import os, shutil, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

shutil.copy(os.path.join(HERE, '..', '..', '..', 'studio-code', 'S-250', 'scoutReport.ts'), os.path.join(ROOT, 'src/lib/scoutReport.ts'))
A = 'src/App.tsx'
rep(A, """import { BattleOrderCard } from './components/BattleOrderCard';
""", """import { BattleOrderCard } from './components/BattleOrderCard';
import { ScoutReportCard } from './components/ScoutReportCard';
import { newScoutRun, nextGapCard, ScoutRun } from './lib/scoutReport';
import { ScoutReport } from './data/scoutReports';
""")
rep(A, """  nextBattleOrder,
""", "")
rep(A, """  const battleOrderRunRef = useRef<BattleOrderRun>(newBattleOrderRun());
""", """  const battleOrderRunRef = useRef<BattleOrderRun>(newBattleOrderRun());
  // S-250: the scout report card (some gaps between waves, World 5 on).
  const [activeScout, setActiveScout] = useState<{ report: ScoutReport; beforeWave: number } | null>(null);
  const scoutRunRef = useRef<ScoutRun>(newScoutRun());
""")
rep(A, """    battleOrderRunRef.current = newBattleOrderRun();
    setActiveOrder(null);
""", """    battleOrderRunRef.current = newBattleOrderRun();
    setActiveOrder(null);
    scoutRunRef.current = newScoutRun();
    setActiveScout(null);
""")
rep(A, """      if (activeOrder) setActiveOrder(null);
      if (sealOpen) setSealOpen(false);
      return;
    }
    if (activeOrder) return;
    const next = nextBattleOrder(activeLevel, snap, battleOrderRunRef.current);
    if (next) {
      setActiveOrder(next);
    }""", """      if (activeOrder) setActiveOrder(null);
      if (activeScout) setActiveScout(null);
      if (sealOpen) setSealOpen(false);
      return;
    }
    if (activeOrder || activeScout) return;
    const next = nextGapCard(activeLevel, snap, battleOrderRunRef.current, scoutRunRef.current);
    if (next?.kind === 'order') {
      setActiveOrder({ order: next.order, beforeWave: next.beforeWave });
    } else if (next?.kind === 'scout') {
      setActiveScout({ report: next.report, beforeWave: next.beforeWave });
    }""")
rep(A, """    activeOrder,
    sealOpen,
  ]);""", """    activeOrder,
    activeScout,
    sealOpen,
  ]);""")
rep(A, """activeOrder !== null ||""", """activeOrder !== null ||
                    activeScout !== null ||""")
rep(A, """              {snap.sealDue && activeSeal && !activeOrder && !sealOpen && (""", """              {activeScout && (
                <ScoutReportCard
                  key={`${state.battleKey}-scout-${activeScout.beforeWave}-${activeScout.report.id}`}
                  level={activeLevel}
                  report={activeScout.report}
                  difficulty={snap.difficulty}
                  speakMode={
                    !settings.tapOnlyMode &&
                    !speech.isTapOnly() &&
                    azureStatus !== 'off' &&
                    speech.engine() !== 'off'
                  }
                  spanishCaptions={settings.spanishCaptions}
                  textSize={settings.textSize}
                  onPay={handlePayCrystals}
                  onClose={() => setActiveScout(null)}
                />
              )}
              {snap.sealDue && activeSeal && !activeOrder && !activeScout && !sealOpen && (""")
print('S-250 applied')
