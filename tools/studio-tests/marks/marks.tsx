// S-366 check page (Claude's, never copied into the Studio). Draws every reading card of a world in a side panel of the
// real size, and finds marks (. , ! ? ; :) that sit on another line than the letter before them. See marks.py.
import React from 'react';
import { createRoot } from 'react-dom/client';
import { flushSync } from 'react-dom';
import '@fontsource/cinzel/latin-700.css';
import './index.css';
import { LEVELS } from './data/level1';
import { BATTLE_ORDER_BANKS } from './data/battleOrders';
import { SCOUT_REPORTS } from './data/scoutReports';
import { getRiftSeal } from './data/riftSeal';
const now = import.meta.glob('./components/{BattleOrderCard,ScoutReportCard,RiftSealScreen}.tsx', { eager: true }) as any;
const old = import.meta.glob('./components_old/{BattleOrderCard,ScoutReportCard,RiftSealScreen}.tsx', { eager: true }) as any;
const comp = (n: string, o: boolean) => (o ? old[`./components_old/${n}.tsx`] : now[`./components/${n}.tsx`])[n];
let root: any = null;
const W: any = window;
W.items = (level: string) => ({ orders: (BATTLE_ORDER_BANKS as any)[level]?.length || 0, scouts: (SCOUT_REPORTS as any)[level]?.length || 0, seal: Boolean(getRiftSeal((LEVELS as any)[level])) });
W.draw = (level: string, kind: string, size: string, w: number, h: number, useOld: boolean, length = 'normal') => {
  root?.unmount(); const el = document.getElementById('root')!; root = createRoot(el);
  const L = (LEVELS as any)[level], base = { level: L, difficulty: 'normal', speakMode: false, spanishCaptions: false, textSize: size, onPay() {}, onClose() {} };
  const box = (k: any, c: any) => <div key={k} className="card" data-text={k} style={{ position: 'relative', width: w, height: h }}>{c}</div>;
  const Order = comp('BattleOrderCard', useOld), Scout = comp('ScoutReportCard', useOld), Seal = comp('RiftSealScreen', useOld);
  flushSync(() => root.render(kind === 'order' ? <>{(BATTLE_ORDER_BANKS as any)[level].map((o: any) => box(o.text, <Order {...base} order={o} />))}</>
    : kind === 'scout' ? <>{(SCOUT_REPORTS as any)[level].map((r: any) => box(r.text, <Scout {...base} report={r} />))}</>
    : <Seal level={L} seal={getRiftSeal(L)} length={length} spanishCaptions={false} onPayOnce={() => true} onRecordMissed={() => {}} onBack={() => {}} onContinue={() => {}} />));
};
W.click = (sel: string) => { const b = [...document.querySelectorAll<HTMLElement>(sel)]; b.forEach((x) => x.click()); return b.length; };
W.keys = (kind: string, level: string) => { // the right answer on every card
  const bank = (kind === 'order' ? BATTLE_ORDER_BANKS : SCOUT_REPORTS) as any; let n = 0;
  document.querySelectorAll<HTMLElement>('.card').forEach((c, i) => { const it = bank[level][i]; const k = it.key ?? it.answer; const b = c.querySelector<HTMLElement>(`[data-testid$="-choice-${k}"]`); if (b) { b.click(); n++; } }); return n; };
W.lone = () => { // every mark that follows a letter, and whether it is on that letter's line
  const out: string[] = []; let marks = 0;
  document.querySelectorAll('.font-reading, [data-testid^="rift-seal-sentence"], [data-testid="rift-seal-check-sentence"]').forEach((p) => {
    if (p.parentElement?.closest('.font-reading')) return;
    const tw = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); let prev: DOMRect | null = null, ch = ''; let n: Node | null;
    while ((n = tw.nextNode())) { const t = n.nodeValue || '';
      for (let i = 0; i < t.length; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1); const b = r.getBoundingClientRect();
        if (/[.,!?;:]/.test(t[i]) && prev && /\S/.test(ch)) { marks++; if (b.top > prev.bottom - 4 || b.left < prev.left) out.push((p.textContent || '').slice(0, 90)); }
        if (b.width) prev = b; ch = t[i]; } } });
  return { marks, lone: out }; };
W.shape = () => [...document.querySelectorAll('.card')].map((c) => { const p = c.querySelector('p.font-reading')!; return { ok: p.textContent === c.getAttribute('data-text'), buttons: p.querySelectorAll('button').length, words: (c.getAttribute('data-text')!.match(/[A-Za-z]+(?:['’-][A-Za-z]+)*/g) || []).length }; });
