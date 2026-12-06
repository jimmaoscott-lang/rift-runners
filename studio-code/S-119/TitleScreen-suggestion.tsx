// File: src/components/TitleScreen.tsx
// This is a TESTED SUGGESTION for the look. AI Studio may change the look (spacing, text size, wrapping) as long as the
// three behaviours stay: (a) Boss only for ids in BOSS_LEVEL_IDS, (b) short lock labels on cards that are not boss cards,
// (c) six cards in one row when a world has six or more levels.
// Claude's headless test showed no clipped labels at 1366 x 768 and 1093 x 614 with these exact classes
// (the card labels already use "truncate", so a label that did not fit would show "..."; none did).

// CHANGE 1. In the import list from '../data/level1', add getPatternRule (the list is alphabetical; it goes before LEVELS):
//   getPatternRule,
//   LEVELS,

// CHANGE 2. Add this constant directly above "interface TitleScreenProps {":
// Levels that are the boss of their world (the card says Boss).
const BOSS_LEVEL_IDS = new Set(['w1-l5', 'w2-l5', 'w3-l6']);

// CHANGE 3. Replace the opening line of the level card grid, which is today:
//   <div className="relative grid grid-cols-2 sm:grid-cols-5 gap-2">
// with:
<div
  className={`relative grid grid-cols-2 gap-2 ${
    worldLevelIds.length >= 6 ? 'sm:grid-cols-6' : 'sm:grid-cols-5'
  }`}
>
// (The thin connector line inside the grid and the rest of the grid stay as they are.)

// CHANGE 4. Replace the whole "const shortSkill = ... ;" statement (inside worldLevelIds.map, right after lvStars) with:
const isBoss = BOSS_LEVEL_IDS.has(lv.id);
const shortSkill = isUpcoming
  ? isBoss
    ? 'Boss · Next'
    : `${lv.vowels.slice(0, 3).join(' · ')} · Next`
  : isBoss
  ? `Boss · ${lv.vowels.length > 3 ? `All ${lv.vowels.length}` : lv.vowels.join(' · ')}`
  : lv.vowels.length >= 5
  ? `All ${lv.vowels.length}`
  : lv.vowels.map((k) => getPatternRule(k).shortLabel || k).join(' · ');

// CHANGE 5 (needed once World 3 has six cards; this is the "drop the small text one size" step). In the level card, replace
//   <div className="mt-1.5 text-xs font-bold leading-tight truncate w-full">
//     {lv.name}
//   </div>
// with:
<div
  className={`mt-1.5 font-bold leading-tight truncate w-full ${
    worldLevelIds.length >= 6 ? 'text-[11px]' : 'text-xs'
  }`}
>
  {lv.name}
</div>
// Why: with six cards the name "Dawnbreak Terrace" at the normal size (12px) was 7 pixels too wide and showed "Dawnbreak Terra...".
// At 11px it fits. Five-card worlds keep text-xs exactly as today. The lock labels (11px) already fit.
