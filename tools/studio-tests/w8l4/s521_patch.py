"""S-521 on a scratch Studio copy: the second and third reads of a passage open on "Read it again", and a leftover tap does nothing.
Usage: python3 -I s521_patch.py STUDIO_COPY"""
import sys
R = sys.argv[1]
def edit(f, pairs):
    p = f'{R}/{f}'; s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:100]); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
edit('src/components/PassageCard.tsx', [
("const READ_NAMES = ['First read', 'Second read', 'Third read'];\n",
 "const READ_NAMES = ['First read', 'Second read', 'Third read'];\n// S-521: when a new part of the card shows, its big button waits this long, so a tap meant for the last word does nothing.\nconst TAP_GUARD_MS = 900;\n"),
("  const [stage, setStage] = useState<'read' | 'question' | 'done'>('read');\n",
 "  // S-521: the second and third reads open on 'start' (\"Read it again\"), with the passage put away until the student starts the read.\n  const [stage, setStage] = useState<'start' | 'read' | 'question' | 'done'>(read > 1 ? 'start' : 'read');\n  const [readyFor, setReadyFor] = useState<string | null>(null);\n  const ready = readyFor === stage; // false from the very moment the stage changes\n"),
("  const off = disabled || heat;\n",
 "  const off = disabled || heat;\n  const doneName = read > 1 ? 'I read it again' : 'Done'; // S-521\n"),
("    onFeedback(canMic ? 'Read the passage aloud, one sentence at a time.' : 'Read the whole passage. Then tap Done.');\n    onDetail('');\n",
 "    onFeedback(\n      read > 1\n        ? 'The same passage is back. Read it again.'\n        : canMic\n        ? 'Read the passage aloud, one sentence at a time.'\n        : 'Read the whole passage. Then tap Done.'\n    );\n    onDetail('');\n"),
("  // A Battle Order or a scout report never covers a passage in the middle of a read.\n",
 "  // S-521: see TAP_GUARD_MS.\n  useEffect(() => {\n    setReadyFor(null);\n    const t = window.setTimeout(() => setReadyFor(stage), TAP_GUARD_MS);\n    return () => window.clearTimeout(t);\n  }, [stage]);\n\n  // A Battle Order or a scout report never covers a passage in the middle of a read.\n"),
("  const next = () => {\n    sound.stopSpeaking(); // a slow clip",
 "  // S-521: the student starts the second or third read.\n  const start = () => {\n    if (off || !ready || stage !== 'start') return;\n    sound.stopSpeaking();\n    sound.sfx('tap');\n    setStage('read');\n    onFeedback(canMic ? 'Read the passage aloud again, one sentence at a time.' : `Read the whole passage again. Then tap ${doneName}.`);\n  };\n\n  const next = () => {\n    if (stage === 'done' && !ready) return; // S-521\n    sound.stopSpeaking(); // a slow clip"),
("    if (disabled || listening || stage === 'question') return;\n    if (stage === 'read') setHeardAll(true);",
 "    if (disabled || listening || stage === 'question' || stage === 'start') return;\n    if (stage === 'read') setHeardAll(true);"),
("    if (off || !canMic || stage !== 'read') return;\n", "    if (off || !ready || !canMic || stage !== 'read') return;\n"),
("              onFeedback('The mic could not check that one. Read the passage. Then tap Done.');", "              onFeedback(`The mic could not check that one. Read the passage. Then tap ${doneName}.`);"),
("            onFeedback('Tap the speaker to hear the passage. Then read it again, or tap Done.');", "            onFeedback(`Tap the speaker to hear the passage. Then read it again, or tap ${doneName}.`);"),
("    if (off || listening || !tapOpen || stage !== 'read') return;\n", "    if (off || !ready || listening || !tapOpen || stage !== 'read') return;\n"),
("    onFeedback(canMic ? 'Read the passage again. Then tap Done.' : 'Read the whole passage. Then tap Done.');", "    onFeedback(canMic ? `Read the passage again. Then tap ${doneName}.` : `Read the whole passage. Then tap ${doneName}.`);"),
("      onFeedback('That word was not in it. Read the passage again. Then tap Done.');", "      onFeedback(`That word was not in it. Read the passage again. Then tap ${doneName}.`);"),
("      const k = ev.key.toLowerCase();\n      if (stage === 'done') {",
 "      const k = ev.key.toLowerCase();\n      if (stage === 'start') {\n        if (k === 'f' || k === 'm' || k === 'd') start();\n        return;\n      }\n      if (stage === 'done') {"),
("      <div className=\"rounded-2xl border-2 border-cyan-400/60 bg-[#1c1540] px-2.5 py-2 shadow-inner\">\n",
 "      <div className={`rounded-2xl border-2 bg-[#1c1540] px-2.5 py-2 shadow-inner ${stage === 'start' ? 'border-amber-300' : 'border-cyan-400/60'}`}>\n"),
("          {stage !== 'question' && (\n            <button\n              type=\"button\"\n              onClick={hearPassage}",
 "          {stage !== 'question' && stage !== 'start' && (\n            <button\n              type=\"button\"\n              onClick={hearPassage}"),
("""          <div className="truncate text-[11px] font-bold text-cyan-200">
            Passage · read {read} of {PASSAGE_READS} · {lockLabel}
          </div>
""", """          {/* S-521: which read this is. A done read has a check mark. */}
          <div className="flex h-7 min-w-0 items-center gap-1" data-passage-steps={`${read}${stage === 'done' ? ' done' : ''}`}>
            {READ_NAMES.map((name, i) => {
              const n = i + 1;
              const did = n < read || (n === read && stage === 'done');
              return (
                <span
                  key={name}
                  className={`flex h-5 w-5 shrink-0 items-center justify-center rounded-full border-2 text-[11px] font-extrabold leading-none ${
                    did ? 'border-emerald-300 bg-emerald-600 text-white' : n === read ? 'border-amber-300 bg-amber-400 text-slate-950' : 'border-purple-400/50 text-purple-200'
                  }`}
                >
                  {did ? '✓' : n}
                </span>
              );
            })}
            <span className="ml-0.5 shrink-0 text-[13px] font-extrabold text-white">
              Read {read} of {PASSAGE_READS}
              {stage === 'done' && ' is done'}
            </span>
            <span className="truncate text-[11px] font-bold text-cyan-200">· {lockLabel}</span>
          </div>
"""),
("""        {stage !== 'question' ? (
          <div className="mt-1" data-passage-text="true">
""", """        {stage === 'start' ? (
          <div className="py-2 text-center" data-passage-start="true">
            <div className="text-2xl font-extrabold leading-tight text-amber-200">{READ_AGAIN.title}</div>
            <div className="mt-0.5 text-[13px] font-bold text-white">
              Same passage{spanishRules && <span className="font-normal text-cyan-200/95"> · El mismo texto</span>}
            </div>
          </div>
        ) : stage !== 'question' ? (
          <div className="mt-1" data-passage-text="true">
"""),
("        {stage === 'read' && (\n          <>\n", "        {(stage === 'read' || stage === 'start') && (\n          <>\n"),
("              {marks.map((m) => (\n", "              {stage === 'read' && marks.map((m) => (\n"),
("        {gain && (\n", """        {stage === 'done' && (
          <div className="mt-1.5 text-[13px] font-bold leading-snug text-white" data-passage-left="true">
            {read < PASSAGE_READS ? 'You will read it one more time soon.' : 'You did all 3 reads.'}
            {spanishRules && (
              <span className="block text-xs font-normal text-cyan-200/95">{read < PASSAGE_READS ? 'Pronto lo leerás una vez más.' : 'Hiciste las 3 lecturas.'}</span>
            )}
          </div>
        )}
        {gain && (
"""),
("      {stage === 'read' && canMic && (\n", """      {stage === 'start' && (
        <button
          type="button"
          data-passage-go="true"
          disabled={off || !ready}
          onClick={start}
          className={`mt-2 w-full rounded-xl border-2 border-cyan-300 bg-cyan-700 px-3 py-2.5 text-sm font-extrabold text-white ${
            off || !ready ? 'cursor-not-allowed opacity-50' : 'cursor-pointer hover:bg-cyan-600'
          }`}
        >
          Start read {read}
        </button>
      )}

      {stage === 'read' && canMic && (
"""),
("          disabled={off || phase === 'opening' || phase === 'checking'}\n", "          disabled={off || !ready || phase === 'opening' || phase === 'checking'}\n"),
("          } ${off ? 'cursor-not-allowed opacity-50' : ''}`}\n", "          } ${off || !ready ? 'cursor-not-allowed opacity-50' : ''}`}\n"),
("                : 'READ IT ALOUD'}\n", "                : read > 1\n                ? 'READ IT ALOUD AGAIN'\n                : 'READ IT ALOUD'}\n"),
("          disabled={off || listening}\n          onClick={ask}\n", "          disabled={off || !ready || listening}\n          onClick={ask}\n"),
("            !off && !listening ? 'cursor-pointer bg-amber-400", "            !off && ready && !listening ? 'cursor-pointer bg-amber-400"),
("        >\n          Done\n        </button>\n", "        >\n          {doneName}\n        </button>\n"),
("          disabled={disabled}\n          onClick={next}\n          className=\"mt-2 w-full cursor-pointer rounded-xl bg-amber-400 px-3 py-2.5 text-sm font-extrabold text-slate-950 hover:bg-amber-300\"\n",
 "          disabled={disabled || !ready}\n          onClick={next}\n          className={`mt-2 w-full rounded-xl bg-amber-400 px-3 py-2.5 text-sm font-extrabold text-slate-950 ${\n            ready ? 'cursor-pointer hover:bg-amber-300' : 'cursor-not-allowed opacity-50'\n          }`}\n"),
])
edit('src/components/RuneForgePanel.tsx', [
("import { PASSAGE_WORDS, passageClip,", "import { PASSAGE_READS, PASSAGE_WORDS, passageClip,"),
("      setFeedback(clean ? 'Smooth. That read counts as three words.' : 'Forged. That read counts as three words.');\n",
 "      const again = passage.read < PASSAGE_READS ? ' You will read it again soon.' : ''; // S-521\n      setFeedback(`${clean ? 'Smooth.' : 'Forged.'} That read counts as three words.${again}`);\n"),
])
print('S-521 applied')
