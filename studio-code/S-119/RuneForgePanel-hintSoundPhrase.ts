// File: src/components/RuneForgePanel.tsx
// Replace the whole function hintSoundPhrase with this one. Only one line is new (the one that returns 'silent e').
function hintSoundPhrase(entry: WordEntry, pat: string): string {
  if (pat === 'soft_c') return 'soft c';
  if (pat === 'soft_g') return 'soft g';
  if (pat === 'long_closed') return 'long vowel';
  if (/^[aeiou]_e$/.test(pat) || pat === 'u_e_oo') return 'silent e';
  return pat.length > 1 ? `"${hintSoundName(entry, pat)}" sound` : 'vowel sound';
}
