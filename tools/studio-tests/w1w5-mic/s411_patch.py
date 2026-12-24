"""S-411 (Claude, Dec 24): one-beat words (Worlds 1 to 5). A word that passes with a doubtful vowel opens the Sound check.
Usage: python3 -I s411_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place (base: Studio dfa11ff with S-406 in;
S-404 may be in or not); with a second argument it also writes speech.ts.edits.txt for studio-code/S-411/."""
import os, sys
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

assert 'clearSoundDoubt' in open(os.path.join(R, 'src/lib/speech.ts'), encoding='utf-8').read(), 'S-406 must be in first'
rep('src/lib/speech.ts', "const NASAL = ['m', 'n', 'ŋ'];", 'const NASAL = [\'m\', \'n\', \'ŋ\'];\n// S-411 (Claude, Dec 24): one-beat words (Worlds 1 to 5). Robot voice tests found wrong vowels that pass ("jit" for jet,\n// "chop" for chap, "curd" for card, "cone" for core): the word\'s own vowel scores well enough, yet the checker\'s first guess\n// is plainly another vowel. A few right readings look the same, so this is never a miss. It is a doubt, as in S-406: the\n// word still passes, and the Forge asks one Sound check with the word\'s own three choices. A doubt is:\n//   - the first guess for the vowel is a vowel the word does not accept, at 95 or more, while the word\'s own vowel is under\n//     80 in the guesses (or not in them); or\n//   - an or, ore or oar word whose first guess is a plain long o with no r, while the or sound scored under 60.\n// With the Spanish voice fit on, the vowel pairs Spanish does not keep apart are left alone.\nconst ONE_BEAT_DOUBT_GUESS = 95;\nconst ONE_BEAT_DOUBT_OWN = 80;\nconst OR_LONG_O_SCORE = 60;\nconst ONE_BEAT_NEAR_VOWEL_ES: Record<string, string[]> = {\n  \'æ\': [\'ɑ\', \'ɔ\', \'a\'], \'ɑ\': [\'æ\', \'a\', \'oʊ\', \'o\'], \'ɔ\': [\'oʊ\', \'o\', \'æ\'], \'ɪ\': [\'ɛ\', \'i\', \'e\'], \'ɛ\': [\'ɪ\', \'e\', \'eɪ\'],\n  \'ʌ\': [\'ɑ\', \'ɔ\', \'a\', \'æ\'], \'ɝ\': [\'ɛ\', \'e\', \'eɪ\', \'i\', \'ɪ\', \'u\', \'ʊ\'],\n};')
rep('src/lib/speech.ts', "  if (passed) {\n    diagnostic = {\n      kind: 'pass',\n      score: Math.round(w.accuracy || 0),", "  // S-411: the word passed, but its vowel may be another vowel.\n  const vowelDoubt =\n    passed && topOther && !usedSpanishL1 && !relaxedShortIOK &&\n    (bestList[0]?.score || 0) >= ONE_BEAT_DOUBT_GUESS && targetCandScore < ONE_BEAT_DOUBT_OWN &&\n    !(spanishL1 && top && (ONE_BEAT_NEAR_VOWEL_ES[want] || []).includes(top));\n  const orDoubt = passed && !vowelDoubt && rKey === 'or' && Boolean(top && ['oʊ', 'o'].includes(top)) && vs < OR_LONG_O_SCORE;\n  const doubtHeard = orDoubt ? 'long o' : (rControlled && top && R_CONTROLLED_NAME[top]) || ipaToPlainSound(top) || String(top || '');\n  if (passed) {\n    diagnostic = {\n      kind: 'pass',\n      ...(vowelDoubt || orDoubt ? { doubt: { expected: rControlled ? explicitKey : ipaToPlainSound(want) || want, heard: doubtHeard } } : {}),\n      score: Math.round(w.accuracy || 0),")
rep('src/lib/speech.ts', "  const note = `vowel ${v.p} ${Math.round(vs)}${top ? ` (heard ${top})` : ''}", "  const note = `vowel ${v.p} ${Math.round(vs)}${top ? ` (heard ${top})` : ''}${vowelDoubt || orDoubt ? ` doubt>${doubtHeard}` : ''}")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edits)", 'Written and tested by Claude on Studio commit dfa11ff with S-406 built. Apply the edits in order. Each one says: find',
             'this text (it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and',
             'do not reorder. If any FIND text is not in the file, stop and tell Mr. Scott.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
