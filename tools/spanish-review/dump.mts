import * as L from '../studio/src/data/level1';
import { TUTORIAL_STEPS } from '../studio/src/data/tutorial';
import { CREATURE_INTEL } from '../studio/src/data/intel';
import * as E from '../studio/src/data/ellSpanish';
import { writeFileSync } from 'fs';
const out: any = { words: [], tips: [], captions: [] };
const seen = new Set<string>();
for (const id of L.LEVEL_ORDER as string[]) {
  const lv: any = (L.LEVELS as any)[id];
  for (const w of (lv.realWords as any[])) {
    if (seen.has(w.w)) continue; seen.add(w.w);
    const g: any = (E.WORD_GLOSSES as any)[w.w];
    out.words.push({ word: w.w, level: lv.name ?? id, es: g?.es ?? w.es ?? '', enDef: g?.enDef ?? '', cognate: !!(g ? g.cognate : w.cognate) });
  }
}
for (const [k, t] of Object.entries(E.SPANISH_RULE_TIPS) as any) {
  const r: any = L.getPatternRule ? (L.getPatternRule as any)(k) : null;
  out.tips.push({ pattern: k, en: r ? [r.label, r.rule ?? r.tip ?? r.text ?? ''].filter(Boolean).join(': ') : '', labelEs: t.labelEs, tipEs: t.tipEs, bridgeEs: t.bridgeEs });
}
for (const s of TUTORIAL_STEPS as any[]) out.captions.push({ where: 'Tutorial step ' + s.number, en: s.en, es: s.es });
for (const [k, d] of Object.entries(E.SPANISH_DEFENDERS) as any) {
  const en: any = (L.DEFENDERS as any)[k] ?? {};
  out.captions.push({ where: 'Defender name', en: en.name ?? k, es: d.nameEs });
  out.captions.push({ where: 'Defender card', en: en.description ?? en.desc ?? '', es: d.descEs });
  for (const b of ['a', 'b']) {
    const sp = en.specializations?.[b] ?? en.spec?.[b] ?? {};
    out.captions.push({ where: 'Upgrade name', en: sp.name ?? '', es: d.spec[b].nameEs });
    out.captions.push({ where: 'Upgrade card', en: sp.description ?? sp.desc ?? '', es: d.spec[b].descEs });
  }
}
for (const [k, d] of Object.entries(E.SPANISH_HERO_POWERS) as any) {
  const en: any = (L.HERO_POWERS as any)[k] ?? {};
  out.captions.push({ where: 'Hero power name', en: en.name ?? k, es: d.nameEs });
  out.captions.push({ where: 'Hero power card', en: en.description ?? en.desc ?? '', es: d.descEs });
}
for (const [k, c] of Object.entries(CREATURE_INTEL) as any) {
  out.captions.push({ where: 'Creature card (' + k + '), what it does', en: c.does, es: c.esDoes });
  out.captions.push({ where: 'Creature card (' + k + '), what beats it', en: c.beats, es: c.esBeats });
}
writeFileSync('dump.json', JSON.stringify(out, null, 1));
console.log(out.words.length, out.tips.length, out.captions.length, out.words.filter((w: any) => w.cognate).length, out.words.filter((w: any) => !w.es).length);
console.log(JSON.stringify(out.tips[0]), JSON.stringify(out.captions.slice(15, 20)), JSON.stringify(out.words[0]));
console.log(Object.keys((L.DEFENDERS as any).archer), Object.keys((L.LEVELS as any)[(L.LEVEL_ORDER as any)[0]]).slice(0,12));
