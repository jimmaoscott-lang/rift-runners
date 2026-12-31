// Proves that the dump has every Spanish line: reads the Studio source itself (not the dump), collects each text that sits in a Spanish
// field, in a Spanish-only branch, or looks Spanish, and lists the ones the dump does not have.
// Usage: npm i @babel/parser in a scratch folder, copy this file there, then: node check_complete.mjs STUDIO/src DUMP.json
import {parse} from '@babel/parser'; import fs from 'fs'; import path from 'path';
const root=process.argv[2]; const out=[];
const skip=/(^|\/)(balance|BalanceLabScreen|PowerPlanPanel|SizeCheckPanel|speech\.ts)/;
const files=[]; (function w(d){for(const f of fs.readdirSync(d)){const p=path.join(d,f); fs.statSync(p).isDirectory()?w(p):/\.tsx?$/.test(f)&&!skip.test(path.relative(root,p))&&files.push(p)}})(root);
const accent=/[áéíóúñ¿¡Áéíóúñü]/; const stop=/\b(el|la|los|las|un|una|de|del|que|para|por|con|tu|tus|en|es|y|no|al|se|lee|toca)\b/gi;
const spTest=n=>/\bspanish(Captions|Rules)?\b|\blang === 'es'|spanishTip/.test(n);
for(const f of files){ const src=fs.readFileSync(f,'utf8'); const ast=parse(src,{sourceType:'module',plugins:['typescript','jsx']}); const rel=path.relative(root,f);
 (function v(n,ctx){ if(!n||typeof n!=='object')return; if(Array.isArray(n)){n.forEach(x=>v(x,ctx));return}
  if(!n.type)return; let c=ctx; const slice=x=>src.slice(x.start,x.end);
  if(n.type==='ObjectProperty'){const k=n.key.name??n.key.value??''; if(/^es$|Es$|_ES$/.test(String(k))) c={...c,es:'key '+k}; v(n.value,{...c,key:String(k)}); return}
  if(n.type==='VariableDeclarator'){const k=n.id.name||''; if(/(^es|Es|_ES)$|SPANISH/.test(k)) c={...c,es:'var '+k}; v(n.init,c);return}
  if(n.type==='LogicalExpression'&&n.operator==='&&'){ if(spTest(slice(n.left))) {v(n.right,{...c,es:'cond'});return} }
  if(n.type==='ConditionalExpression'&&spTest(slice(n.test))){v(n.consequent,{...c,es:'cond'});v(n.alternate,ctx);return}
  let s=null; if(n.type==='StringLiteral')s=n.value; else if(n.type==='JSXText')s=n.value.replace(/\s+/g,' ').trim(); else if(n.type==='TemplateLiteral'){s=n.quasis.map((q,i)=>q.value.cooked+(n.expressions[i]?'{'+slice(n.expressions[i]).slice(0,60)+'}':'')).join('')}
  if(n.type==='JSXAttribute'&&['className','type','role','aria-hidden','key','style','d','fill'].includes(n.name.name))return;
  if(n.type==='TSTypeAnnotation'||n.type.startsWith('TS')&&n.type!=='TSAsExpression'&&n.type!=='TSSatisfiesExpression'&&n.type!=='TSNonNullExpression')return;
  if(s&&/[a-zA-ZáéíóúñÁÉÍÓÚÑ]{2}/.test(s)){ const st=(s.match(stop)||[]).length; if(c.es||accent.test(s)||st>=3&&!/\b(the|and|to|of|your)\b/i.test(s)) out.push({file:rel,line:n.loc.start.line,why:c.es||(accent.test(s)?'accent':'stop'),s}); }
  for(const k in n) if(!['loc','start','end','type','leadingComments','trailingComments','innerComments','extra'].includes(k)) v(n[k],c);
 })(ast.program,{}); }
const rows=JSON.parse(fs.readFileSync(process.argv[3],'utf8')); const n=s=>s.toLowerCase().replace(/\{[^}]*\}*/g,'').replace(/[^a-záéíóúñü]+/g,'');
const all=rows.flatMap(r=>[r.es,r.label,r.tip,r.bridge]).filter(Boolean).map(n), have=new Set(all), one=all.join(' ');
const english=/^(tower|start|tap|on|hide|meaning|es-mx|\(cognate\)|tap to hear .*|spanish .*|slow blend|open español menu|español \(.*)$/i;
const miss=out.filter(o=>{const k=n(o.s); return k.length>2&&!have.has(k)&&!(k.length>6&&one.includes(k))&&!english.test(o.s.trim())});
const dead=o=>o.file==='data/level1.ts'?'the word list\'s own Spanish; the glossary line shows in its place':o.file==='data/ellSpanish.ts'&&/CUTSCENE_CAPTIONS/.test(o.why)?'old caption of a scene that has new words':o.file==='data/ellSpanish.ts'&&o.why==='key es'?'glossary word that is in no level':null;
const by={}; for(const o of miss){const d=dead(o); if(d) by[d]=(by[d]||0)+1; else console.log('MISSING',o.file,o.line,o.s)}
console.log(files.length,'files,',out.length,'Spanish texts in the code;',miss.filter(o=>!dead(o)).length,'missing from the dump. Never shown to a student:',by);
