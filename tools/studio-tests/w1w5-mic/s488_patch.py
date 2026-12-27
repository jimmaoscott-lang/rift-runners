"""S-488 (Claude, Dec 27): writes studio-code/S-488/speech.ts.edits.txt and S-488.patch from a base Studio copy and the tested copy's
blocks below. Usage: python3 -I s488_patch.py BASE_STUDIO OUT_FOLDER. Then check with ../apply_edits_check.py."""
import difflib, os, sys
base, out = sys.argv[1:3]
E = [("""const BLEND_LEAD_NEAR_SWAPS: Record<string, string[]> = {
  b: ['p', 'd'], p: ['b'], d: ['b', 't'], t: ['d'], k: ['g'], g: ['k'], f: ['v', 'θ'], s: ['ʃ', 'z'],
};""", """const BLEND_LEAD_NEAR_SWAPS: Record<string, string[]> = {
  b: ['p', 'd'], p: ['b'], d: ['b', 't'], t: ['d'], k: ['g'], g: ['k'], f: ['v', 'θ'], s: ['ʃ', 'z'],
};
// S-488 (Claude, Dec 27): the first sound of an l or r blend (the b of blast) is very short in normal speech. Mr. Scott's
// right readings of blast and blend were refused 5 times in 13 unless he stressed the b: the rest of the word scored 85 or
// more and only the checker's first guess for the b was another sound. His planned wrong reading "last" passed with the
// same scores, so that first guess cannot tell the two apart. When the first sound scored at least BLEND_LEAD_DOUBT_LEAD,
// the l or r is clean, the whole word scored well and the checker did not write the word without its first sound, this
// is no longer a miss. It is a doubt, as in S-406: the word passes and the Forge asks one Sound check.
const BLEND_LEAD_DOUBT_LEAD = 40;
const BLEND_LEAD_DOUBT_LIQUID = 84;
const BLEND_LEAD_DOUBT_WORD = 85;"""),
("""  const initBlendMatch = targetLower.match(/^(bl|cl|fl|gl|pl|sl|br|cr|dr|fr|gr|pr|tr)/);""",
"""  let blendLeadDoubt: { expected: string; heard: string } | null = null; // S-488
  const initBlendMatch = targetLower.match(/^(bl|cl|fl|gl|pl|sl|br|cr|dr|fr|gr|pr|tr)/);"""),
("""        (leadSwallowedByLiquid && (leadSc < BLEND_LEAD_SWALLOW_FLOOR || heardDroppedLead))
      ) {
        digraphSwapMiss = true;
        digraphBorderlineMiss = !mismatchedLead && leadSc >= 20;
        digraphExpected = blendKey;
        digraphHeard = ipaToPlainSound(leadTop);
        digraphScore = Math.round(leadSc);
      }
    }
  }

  // Catch initial S-blend drops""", """        (leadSwallowedByLiquid && (leadSc < BLEND_LEAD_SWALLOW_FLOOR || heardDroppedLead))
      ) {
        // S-488: a short first sound with a clean rest of the word is a doubt (a Sound check), not a miss.
        const leadUnsure =
          mismatchedLead &&
          leadSc >= BLEND_LEAD_DOUBT_LEAD &&
          liqSc >= BLEND_LEAD_DOUBT_LIQUID &&
          !mismatchedLiquid &&
          Math.round(w.accuracy || 0) >= BLEND_LEAD_DOUBT_WORD &&
          !heardDroppedLead &&
          !heardSingleWord;
        if (leadUnsure) {
          blendLeadDoubt = { expected: blendKey, heard: ipaToPlainSound(leadTop) || String(leadTop || '') };
          digraphDetail += ' (lead unsure)';
        } else {
          digraphSwapMiss = true;
          digraphBorderlineMiss = !mismatchedLead && leadSc >= 20;
          digraphExpected = blendKey;
          digraphHeard = ipaToPlainSound(leadTop);
          digraphScore = Math.round(leadSc);
        }
      }
    }
  }

  // Catch initial S-blend drops"""),
("""      ...(vowelDoubt || orDoubt || longENear ? { doubt: { expected: rControlled ? explicitKey : ipaToPlainSound(want) || want, heard: doubtHeard } } : {}),""",
"""      ...(vowelDoubt || orDoubt || longENear
        ? { doubt: { expected: rControlled ? explicitKey : ipaToPlainSound(want) || want, heard: doubtHeard } }
        : blendLeadDoubt
        ? { doubt: blendLeadDoubt } // S-488
        : {}),""")]
rel = 'src/lib/speech.ts'; a = open(os.path.join(base, rel), encoding='utf-8').read(); s = a
t = f"EDITS FOR {rel}  ({len(E)} edits)\nWritten and tested by Claude on Studio commit 7ba812d. Apply the edits in order. Each one says: find\nthis text (it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and\ndo not reorder. If any FIND text is not in the file, stop and tell Mr. Scott.\n"
for i, (f, r) in enumerate(E):
    assert s.count(f) == 1, f[:60]; s = s.replace(f, r)
    t += f"\n===== EDIT {i+1} of {len(E)} =====\n----- FIND this exact text (it appears once; keep every space) -----\n{f}\n----- REPLACE it with this exact text -----\n{r}\n----- END EDIT -----\n"
open(os.path.join(out, 'speech.ts.edits.txt'), 'w', encoding='utf-8').write(t)
open(os.path.join(out, 'S-488.patch'), 'w', encoding='utf-8').write(''.join(difflib.unified_diff(a.splitlines(True), s.splitlines(True), 'a/' + rel, 'b/' + rel)))
print('wrote', len(E), 'edits')
