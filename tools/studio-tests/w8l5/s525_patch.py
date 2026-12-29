"""S-525 (Claude, Dec 29): words3, the third word sound file. words2 is closed. Code and the two Studio docs that name the open file. The clips
themselves are AI Studio's part. Apply after S-524. Usage: python3 s525_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
rep(R, 'src/lib/audio.ts', "export const WORD_PACKS = ['words', 'words2'];", "export const WORD_PACKS = ['words', 'words2', 'words3'];")
rep(R, 'scripts/check-audio.mjs', "  { dir: 'words2' },\n];", "  {\n    dir: 'words2',\n    closed: { bytes: 20016237, sha256: '607b156a8c7b516ddd55ff9aae1491c6a761ac1c74057b0cad2bbb3a02057bd8' },\n  },\n  { dir: 'words3' },\n];")
D = 'docs/VOICE-RECORDING.md'; p = f'{R}/{D}'; s = open(p, encoding='utf8').read()
A = "Never modify `public/assets/audio/words/sprite.mp3` (closed at 33,162,477 bytes)."; assert s.count(A) == 1
i = s.index(A); s = s.replace(A, "@@"); assert s.count('words2') == 6, s.count('words2'); s = s.replace('words2', 'words3')
s = s.replace("@@", "Never modify `public/assets/audio/words/sprite.mp3` (closed at 33,162,477 bytes) or `public/assets/audio/words2/sprite.mp3` (closed at 20,016,237 bytes).")
s = s.replace("(confirm `words/` stays closed at 33,162,477 bytes, `words3`", "(confirm `words/` stays closed at 33,162,477 bytes and `words2/` at 20,016,237 bytes, `words3`"); open(p, 'w', encoding='utf8').write(s)
B = 'BUILD.md'
rep(R, B, "- Word clips live in two sound files. ", "- Word clips live in three sound files (Claude, Dec 29, S-525). public/assets/audio/words2/sprite.mp3 is closed too, at 20,016,237 bytes. Every new word clip, and every word recorded again, goes at the end of public/assets/audio/words3/sprite.mp3 and its manifest, in the same format; a word recorded again leaves its older manifest. npm run check:audio checks all three. The next line is the older rule, and its words2 is now words3.\n- Word clips live in two sound files. ")
print('S-525 applied')
