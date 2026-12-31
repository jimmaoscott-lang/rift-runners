// Puts the Sheet script together: src/receiver.gs + src/names.json + src/page.html + src/page-data.gs = Code.gs, the one file Mr. Scott pastes.
//   node tools/apps-script/report/build.mjs
import { readFileSync, writeFileSync } from 'node:fs';
const at = (f) => new URL(f, import.meta.url), read = (f) => readFileSync(at(f), 'utf8');
const html = read('src/page.html');
if (html.split('"%DATA%"').length !== 2) throw new Error('page.html needs "%DATA%" once');
const lines = html.trimEnd().split('\n').map((l) => '  ' + JSON.stringify(l).replace(/[\u007f-\uffff]/g, (c) => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0')));
const out = read('src/receiver.gs').trimEnd() + '\n\n' + read('src/page-data.gs').trimEnd() +
  "\n\n// The game's own names, made by names.mts.\nvar NAMES = " + read('src/names.json').trim() + ';\n\n// The page itself, made from src/page.html.\nvar PAGE_HTML = [\n' + lines.join(',\n') + "\n].join('\\n');\n";
writeFileSync(at('Code.gs'), out);
console.log(`Code.gs: ${out.split('\n').length} lines, ${Math.round(out.length / 1024)} KB`);
