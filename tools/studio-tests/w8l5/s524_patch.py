"""S-524 (Claude, Dec 29): Heart of the Rift battle orders and the last Rift Seal, "The Last Rift". Apply after S-523. Text source:
tools/battle-orders/w8l5_text.py (docs/W8-L5-ORDERS.md). Usage: python3 s524_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..')); sys.path[:0] = [HERE, f'{REPO}/tools/battle-orders']
from rep import rep
sys.argv, R = [sys.argv[0]], sys.argv[1]
import w8l5_text as X
q = lambda t: json.dumps(t, ensure_ascii=False)
O = 'src/data/battleOrders.ts'; s = open(f'{R}/{O}', encoding='utf8').read(); A = re.search(r"^// S-502 .*$", s, re.M).group(0)
bank = 'export const W8_L5_BATTLE_ORDERS: BattleOrder[] = [\n' + ''.join("  { id: 'w8f%02d', text: %s, key: '%s', others: ['%s', '%s'] },\n" % (n, q(t), k, *o) for n, (t, k, o) in enumerate(X.ORDERS, 1)) + '];'
rep(R, O, A, "// S-524 (Claude, Dec 29): Heart of the Rift battle orders, from docs/W8-L5-ORDERS.md (48, 12 for each lock, checked decodable for the\n"
    "// last level with tools/word_plan/check_passages.py). The boss is \"the heart\", the Rift Champion \"the champion\", the Photon Fortress\n"
    "// \"the photon fortress\" or \"the fortress\". Do not change an order, key or choice without Claude.\n" + bank + "\n\n" + A)
rep(R, O, "  'w8-l4': W8_L4_BATTLE_ORDERS,\n", "  'w8-l4': W8_L4_BATTLE_ORDERS,\n  'w8-l5': W8_L5_BATTLE_ORDERS,\n")
sq = lambda t: "'" + t.replace("'", "\\'") + "'"
ts = "// S-524 (Claude, Dec 29): the last Seal. Text source: docs/W8-L5-ORDERS.md.\nconst THE_LAST_RIFT: RiftSealPassage = {\n  id: 'w8-seal-last-rift',\n  title: 'The Last Rift',\n  sentences: {\n"
for k, v in X.SEAL.items(): ts += f"    {k.lower()}: [\n" + ''.join(f"      {sq(x)},\n" for x in v) + "    ],\n"
ts += "  },\n  checks: {\n"
for k, v in X.SEAL_Q.items(): ts += f"    {k.lower()}: [\n" + ''.join(f"      {{ sentence: {n - 1}, key: '{w}', others: ['{o[0]}', '{o[1]}'] }},\n" for n, w, o in v) + "    ],\n"
ts += "  },\n};\n\n"
S = 'src/data/riftSeal.ts'
rep(R, S, "/** Which passage a boss level's Seal uses.", ts + "/** Which passage a boss level's Seal uses.")
rep(R, S, "  'w7-l5': THE_LAST_THRONE,\n", "  'w7-l5': THE_LAST_THRONE,\n  'w8-l5': THE_LAST_RIFT,\n")
# The Seal screen (all Seals): the text scrolls inside its own box, the buttons and the title stay on the screen, and the lit sentence comes into
# view. Before this a student who tapped "Read it aloud" at the bottom of a long Seal could not see its first sentences.
Z = 'src/components/RiftSealScreen.tsx'
rep(R, Z, "  const fallbackInfo = fallbackWhy ? fallbackLines(fallbackWhy) : null;\n", """  // S-524: the text has its own scroll box, as in the Rift Scan. "More below" shows while there is more to read under the edge.
  const textBoxRef = useRef<HTMLDivElement | null>(null);
  const [moreBelow, setMoreBelow] = useState(false);
  const checkMore = useCallback(() => {
    const box = textBoxRef.current;
    setMoreBelow(Boolean(box) && box!.scrollHeight - box!.scrollTop - box!.clientHeight > 6);
  }, []);
  useEffect(() => {
    checkMore();
    const raf = window.requestAnimationFrame(checkMore);
    window.addEventListener('resize', checkMore);
    return () => {
      window.cancelAnimationFrame(raf);
      window.removeEventListener('resize', checkMore);
    };
  }, [stage, checkMore]);
  // S-524: the sentence to read comes into view, with the next one under it.
  useEffect(() => {
    const box = textBoxRef.current;
    if (!box || stage !== 'aloud-recording') return;
    const el = box.querySelector<HTMLElement>(`[data-testid="rift-seal-sentence-${activeSentenceIdx}"]`);
    if (el) box.scrollTop += el.getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientHeight * 0.3;
    checkMore();
  }, [stage, activeSentenceIdx, checkMore]);

  const fallbackInfo = fallbackWhy ? fallbackLines(fallbackWhy) : null;
""")
rep(R, Z, '<main className="my-3.5 flex-1 flex flex-col justify-center">\n          {showWholePassage && (\n            <div className="rounded-xl border border-slate-700/80 bg-[#161e38] px-5 py-3.5 sm:px-6 sm:py-4 space-y-1.5">',
    '<main className={`my-3.5 flex-1 flex flex-col justify-center ${showWholePassage ? \'min-h-[190px]\' : \'\'}`}>\n          {showWholePassage && (\n            <div ref={textBoxRef} onScroll={checkMore} data-testid="rift-seal-text" className="min-h-0 overflow-y-auto rounded-xl border border-slate-700/80 bg-[#161e38] px-5 py-3.5 sm:px-6 sm:py-4 space-y-1.5">')
t = open(f'{R}/{Z}', encoding='utf8').read(); i = t.index('ref={textBoxRef}'); j = t.index('\n            </div>\n          )}', i); assert t[i:j].count('sentenceTokens.map') == 1
t = t[:j] + """
              {moreBelow && (
                <div className="pointer-events-none sticky -bottom-3.5 sm:-bottom-4 inset-x-0 !-mt-10 flex h-10 items-end justify-center bg-gradient-to-t from-[#161e38] via-[#161e38]/90 to-transparent pb-1 select-none" data-testid="rift-seal-more">
                  <span className="text-sm font-bold tracking-wide text-cyan-200">More below ↓</span>
                </div>
              )}""" + t[j:]
open(f'{R}/{Z}', 'w', encoding='utf8').write(t)
print('S-524 applied')
