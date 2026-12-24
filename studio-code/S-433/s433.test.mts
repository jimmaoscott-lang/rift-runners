// S-433 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-433: node_modules/.bin/tsx <this file>
// The wiring only; tools/studio-tests/w7l4/s432_433_e2e.py plays it in a browser.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const rf = fs.readFileSync('src/components/RuneForgePanel.tsx', 'utf8'), ap = fs.readFileSync('src/App.tsx', 'utf8');
assert.ok(rf.includes('const wordBusy = listening || tapCheck !== null || tries > 0;'));
assert.ok(rf.includes('onWordBusy?.(wordBusy);') && rf.includes('useEffect(() => () => onWordBusy?.(false), [onWordBusy]);'));
assert.ok(ap.includes('const [forgeWordBusy, setForgeWordBusy] = useState(false);') && ap.includes('onWordBusy={setForgeWordBusy}'));
const eff = ap.slice(ap.indexOf('// S-146: open a Battle Order between waves'), ap.indexOf('const completeTutorial'));
assert.ok(eff.indexOf('if (forgeWordBusy) return;') > 0 && eff.indexOf('if (forgeWordBusy) return;') < eff.indexOf('nextGapCard('), 'the wait comes before the card is picked');
assert.ok(/activeScout,\n    forgeWordBusy,\n    sealOpen,/.test(eff), 'the effect runs again when the word is done');
console.log('3 of 3');
