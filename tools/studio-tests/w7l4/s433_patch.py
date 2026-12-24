"""S-433 (Claude, Dec 24): a Battle Order or scout report waits for the word in the Forge to finish.
Usage: python3 -I s433_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place (base: Studio 80d5231 with S-431 and S-432); with a second
argument it also writes the .edits.txt files for studio-code/S-433/."""
import os, sys
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

PW = 'src/data/partWords.ts'; SP = 'src/lib/speech.ts'; RF = 'src/components/RuneForgePanel.tsx'; AP = 'src/App.tsx'

# ---- RuneForgePanel.tsx: tell the game when a word is in the middle of a try
rep(RF, "  onRuleHold: (hold: boolean) => void;\n  onOpenEll: () => void;\n}", "  onRuleHold: (hold: boolean) => void;\n  onWordBusy?: (busy: boolean) => void; // S-433: a try is under way on this word\n  onOpenEll: () => void;\n}")
rep(RF, "  onRuleHold,\n  onOpenEll,\n}) => {", "  onRuleHold,\n  onWordBusy,\n  onOpenEll,\n}) => {")
rep(RF, "  const [tapCheck, setTapCheck] = useState<TapCheck | null>(null);\n", """  const [tapCheck, setTapCheck] = useState<TapCheck | null>(null);
  // S-433: the mic is open, a Sound check is up, or this word has been missed and is not forged yet. A Battle Order or a
  // scout report waits for this to end, so it never covers a word in the middle of a try.
  const wordBusy = listening || tapCheck !== null || tries > 0;
  useEffect(() => {
    onWordBusy?.(wordBusy);
  }, [wordBusy, onWordBusy]);
  useEffect(() => () => onWordBusy?.(false), [onWordBusy]);
""")
# ---- App.tsx
rep(AP, "  const [activeOrder, setActiveOrder] = useState<{\n    order: BattleOrder;\n    beforeWave: number;\n  } | null>(null);\n",
        "  const [activeOrder, setActiveOrder] = useState<{\n    order: BattleOrder;\n    beforeWave: number;\n  } | null>(null);\n"
        "  // S-433: the Forge has a try under way. A Battle Order or scout report waits for it.\n"
        "  const [forgeWordBusy, setForgeWordBusy] = useState(false);\n")
rep(AP, "    snap.bonusActive,\n    activeOrder,\n    activeScout,\n    sealOpen,\n", "    snap.bonusActive,\n    activeOrder,\n    activeScout,\n    forgeWordBusy,\n    sealOpen,\n")
rep(AP, "                  onRuleHold={handleRuleHold}\n                  onOpenEll={openEllModal}", "                  onRuleHold={handleRuleHold}\n                  onWordBusy={setForgeWordBusy}\n                  onOpenEll={openEllModal}")
rep(AP, "    if (activeOrder || activeScout) return;\n    const next = nextGapCard(", "    if (activeOrder || activeScout) return;\n    if (forgeWordBusy) return; // S-433: wait for the word in the Forge to finish\n    const next = nextGapCard(")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edit{'s' if n > 1 else ''})", 'Written and tested by Claude on Studio 80d5231 with S-431 and S-432. Apply the edits in order. Each one says: find this text',
             '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
             f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
             'commit gives exactly the file Claude tested.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
