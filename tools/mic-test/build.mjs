// Builds mic-test.html from the Studio game's own code (the Studio repo is only read).
// Usage: node tools/mic-test/build.mjs /path/to/rift-runners-studio ["build label"]   (run npm install there first)
// Give the label when the copy is a Studio build plus prompts that are not in the game yet.
import { createRequire } from 'module';
import { readFileSync, writeFileSync } from 'fs';
import { execSync } from 'child_process';
import path from 'path';
import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url));
const studio = path.resolve(process.argv[2]);
const esbuild = createRequire(path.join(studio, 'package.json'))('esbuild');
const build = process.argv[3] || execSync('git rev-parse --short HEAD', { cwd: studio }).toString().trim();
let swapped = 0;
const out = await esbuild.build({
  entryPoints: [path.join(here, 'main.ts')], bundle: true, write: false, minify: true, format: 'iife', target: 'es2020', charset: 'utf8',
  alias: { '@studio': path.join(studio, 'src') },
  define: { GAME_BUILD: JSON.stringify(build), 'import.meta.env.BASE_URL': '"/rift-runners-studio/"' },
  // The test page shares a web address with the game. This guard lets it read the game's saved voice
  // settings only when the box is ticked, and never write them.
  banner: { js: "window.__micLabStore={getItem:function(k){try{return new URLSearchParams(location.search).get('saved')==='1'?window.localStorage.getItem(k):null}catch(e){return null}},setItem:function(){},removeItem:function(){}};" },
  plugins: [{ name: 'guard-storage', setup(b) {
    b.onLoad({ filter: /src[\\/]lib[\\/]speech\.ts$/ }, (a) => {
      const src = readFileSync(a.path, 'utf8');
      swapped = src.split('window.localStorage').length - 1;
      const next = src.replaceAll('window.localStorage', '(window as any).__micLabStore');
      if (/(?<![\w.])localStorage[.\[]/.test(next)) throw new Error('speech.ts uses storage another way; update build.mjs');
      return { contents: next, loader: 'ts' };
    });
  } }],
});
if (!swapped) throw new Error('storage guard did not apply');
const js = out.outputFiles[0].text.replaceAll('</script', '<\\/script');
const html = readFileSync(path.join(here, 'template.html'), 'utf8').replace('__BUILD__', build).replace('__BUNDLE__', () => js);
writeFileSync(path.join(here, '../../mic-test.html'), html);
console.log('built mic-test.html from', build, '| guarded storage calls:', swapped, '| bytes:', html.length);
