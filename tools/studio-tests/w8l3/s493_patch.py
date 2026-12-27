"""S-493 on a scratch Studio copy that has S-492 (Dec 27): after a right read on the mic the sentence is not read back (Mr. Scott's play: good sound,
annoying in practice). The Hear button and the sound choices still play it. Usage: python3 s493_patch.py STUDIO_COPY"""
import os, sys
p = os.path.join(sys.argv[1], 'src/components/PhraseCard.tsx'); t = open(p, encoding='utf-8').read()
def rep(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
i = t.index('  // S-479: the sentence was read right on the mic. Its recorded clip plays once'); j = t.index('  const showAnswer = () => {'); t = t[:i] + t[j:]
i = t.index("    if (phase === 'model') {"); j = t.index('    if (listening) return;\n    sound.stopSpeaking();', i); t = t[:i] + t[j:]
rep("useState<'idle' | 'opening' | 'reading' | 'checking' | 'model'>('idle'); // S-479: model, the recorded sentence plays", "useState<'idle' | 'opening' | 'reading' | 'checking'>('idle');")
rep("  const modelRef = useRef(false); // S-479\n", ''); rep("      if (modelRef.current) sound.stopSpeaking(); // S-479\n", '')
rep("          hearModel(); // S-479\n", "          finish('speak'); // S-493: a right read goes straight to the next word\n")
rep("            disabled={phase === 'model'}\n", ''); rep("phase === 'model' ? 'border-cyan-300 bg-cyan-700 text-white' : ", ''); rep("phase === 'model' ? 'LISTEN (TAP TO GO ON)' : ", ''); rep("listening && phase !== 'model' && (", "listening && (")
rep("so it starts at once after a right read.", "so Hear plays it at once.")
open(p, 'w', encoding='utf-8').write(t)
t = open(p, encoding='utf-8').read()
rep("// The mic checks the words and never the marks. After a right read aloud the recorded sentence plays once, so the student hears what\n// the mark sounds like; one tap goes on. By tap the choices already play it.\n", "// The mic checks the words and never the marks. A right read aloud goes straight to the next word (Mr. Scott, Dec 27). Hear and the\n// tap choices play the recorded sentence.\n")
open(p, 'w', encoding='utf-8').write(t)
