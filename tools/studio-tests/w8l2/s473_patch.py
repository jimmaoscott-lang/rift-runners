# S-473: "Start fresh on this device", Builder Mode only (Mr. Scott, Dec 26). Usage: python3 s473_patch.py STUDIO_COPY
import sys
R = sys.argv[1]
LIB = '''// S-473 (Claude, Dec 26, 2026; Mr. Scott's decision): "Start fresh on this device", Builder Mode only.
// Erases everything this game has saved in this browser, so the next screen is what a brand new student sees.
// Every save key of the game starts with KEY_START. Anything another page saved is left alone. A web page cannot clear
// the browser's own history. Never call this from a student screen.

const KEY_START = 'rift_runners_';

/** Exact screen text. */
export const FRESH_TEXT = {
  title: 'Start fresh on this device',
  line: 'Erases everything the game saved in this browser, then opens the title screen the way a new student sees it.',
  button: 'Start fresh',
  ask: 'Erase progress, settings, the student code, shop items, voice fits, Rift Scan, Seal reads and Lab runs on this device? You cannot undo this.',
  yes: 'Erase and start fresh',
  no: 'Keep everything',
} as const;

/** One more line in the confirm box when records have not reached the teacher's Sheet. Empty when none are waiting. */
export function unsentLine(waiting: number): string {
  if (waiting <= 0) return '';
  return waiting === 1
    ? '1 record has not been sent to the Sheet. It will be lost.'
    : `${waiting} records have not been sent to the Sheet. They will be lost.`;
}

/** The game's save keys in this browser now. */
export function gameSaveKeys(store: Storage = window.localStorage): string[] {
  const out: string[] = [];
  for (let i = 0; i < store.length; i++) {
    const k = store.key(i);
    if (k && k.startsWith(KEY_START)) out.push(k);
  }
  return out;
}

/** Erases the game's saves. Returns how many keys were erased. */
export function eraseGameSaves(store: Storage = window.localStorage): number {
  const keys = gameSaveKeys(store);
  keys.forEach((k) => store.removeItem(k));
  return keys.length;
}

/** Erases the saves, blocks any late save from this page, then loads the game again. */
export function startFresh(): void {
  try {
    // A record still being sent could save itself again before the page reloads.
    Storage.prototype.setItem = () => {};
    eraseGameSaves();
  } catch {
    // storage blocked: nothing was saved
  }
  window.location.reload();
}
'''
UI = '''// S-473 (Claude, Dec 26, 2026): the "Start fresh on this device" box. SettingsModal shows it in Builder Mode only.
import React, { useState } from 'react';
import { sound } from '../lib/audio';
import { pendingCount } from '../lib/teacherReport';
import { FRESH_TEXT, startFresh, unsentLine } from '../lib/startFresh';

export const StartFreshPanel: React.FC = () => {
  const [asking, setAsking] = useState(false);
  const unsent = asking ? unsentLine(pendingCount()) : '';
  return (
    <div className="space-y-2.5 rounded-xl border border-amber-400/35 bg-slate-900/75 p-3.5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="min-w-0 flex-1">
          <div className="text-sm font-semibold text-amber-200">{FRESH_TEXT.title}</div>
          <p className="mt-0.5 text-[11px] text-slate-300">{FRESH_TEXT.line}</p>
        </div>
        {!asking && (
          <button
            type="button"
            onClick={() => {
              sound.sfx('tap');
              setAsking(true);
            }}
            className="rounded-lg border border-amber-400/75 bg-amber-400/15 px-3 py-1.5 text-xs font-bold text-amber-200 hover:bg-amber-400/25 hover:text-white transition-colors cursor-pointer whitespace-nowrap"
          >
            {FRESH_TEXT.button}
          </button>
        )}
      </div>
      {asking && (
        <div className="space-y-2.5 rounded-lg border border-rose-400/60 bg-rose-950/35 px-3 py-2.5">
          <p className="text-xs font-semibold text-rose-100">{FRESH_TEXT.ask}</p>
          {unsent && <p className="text-xs font-extrabold text-amber-200">{unsent}</p>}
          <div className="flex flex-wrap items-center gap-2">
            <button
              type="button"
              onClick={() => {
                sound.sfx('tap');
                setAsking(false);
              }}
              className="rounded-lg border border-slate-600 bg-slate-900 px-3 py-1.5 text-xs font-bold text-slate-100 hover:border-slate-400 cursor-pointer whitespace-nowrap"
            >
              {FRESH_TEXT.no}
            </button>
            <button
              type="button"
              onClick={startFresh}
              className="rounded-lg bg-rose-500 px-3 py-1.5 text-xs font-extrabold text-white hover:bg-rose-400 cursor-pointer whitespace-nowrap"
            >
              {FRESH_TEXT.yes}
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
'''
open(f'{R}/src/lib/startFresh.ts', 'w').write(LIB); open(f'{R}/src/components/StartFreshPanel.tsx', 'w').write(UI)
F = f'{R}/src/components/SettingsModal.tsx'; t = open(F, encoding='utf8').read()
def rep(a, b):
    global t; assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
rep("} from '../lib/riftScan';\n", "} from '../lib/riftScan';\nimport { StartFreshPanel } from './StartFreshPanel';\n")
rep("                {/* Builder-only Difficulty Dials */}\n", "                {/* S-473: Builder Mode only. */}\n                {builderMode && <StartFreshPanel />}\n\n                {/* Builder-only Difficulty Dials */}\n")
open(F, 'w', encoding='utf8').write(t); print('S-473 applied')
