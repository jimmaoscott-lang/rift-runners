import React from 'react'; import { createRoot } from 'react-dom/client'; import './index.css';
import { SoundRuleModal } from './components/SoundRuleModal'; import { LEVELS } from './data/level1'; import { sound } from './lib/audio';
const q = new URLSearchParams(location.search); const w = q.get('w')!, pat = q.get('p');
let e: any = null; for (const lv of Object.values(LEVELS as any) as any[]) for (const x of [...lv.realWords, ...lv.runes]) if (x.w === w && (!e || x.pattern === pat)) e = x;
(window as any).__entry = e; (window as any).__sound = sound;
createRoot(document.getElementById('root')!).render(e ? <SoundRuleModal word={e.w} pattern={(pat || e.pattern) as any} vowelSound={e.vowelSound} tiles={e.tiles} targetTileIdx={e.targetTileIdx} fullRule={q.get('full') !== '0'} showSpanishRule={q.get('es') === '1'} onExpandFull={() => {}} onClose={() => {}} /> : <p>no word</p>);
