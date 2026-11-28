// Builds audio/vo/script.json + script.csv: every sentence the narrator can say to the child.
// Run: node tools/build-voice-script.mjs   (then python3 tools/generate_voice.py)
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { splitSentences, voiceKey, stripName } from '../js/voice-text.js';
import { DOMAINS, ATTRIBUTES, CHARACTERS, ACTIVE_ATTRS } from '../js/data/framework.js';
import { MISSIONS } from '../js/data/missions.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const NAME = 'Zzchildname';
const out = new Map();
const add = text => {
  const sentences = splitSentences(stripName(text, NAME))
    .flatMap(s => s.includes('§') ? s.split('§').map(x => x.trim()).filter(x => /^[A-Z0-9"“]/.test(x) && /[.!?]["”]?$/.test(x)) : [s]);
  for (const s of sentences) {
    if (!/^[A-Z0-9"“]/.test(s) || s.includes('${') || !/[a-z]/i.test(s)) continue;
    const k = voiceKey(s);
    if (k && !out.has(k)) out.set(k, /[.!?]$/.test(s) ? s : s + '!');
  }
};

// 1) string literals in child-facing code
const files = [...readdirSync(join(root, 'js/missions')).map(f => 'js/missions/' + f), 'js/ui/card.js', 'js/ui/child.js', 'js/ui/mission-runner.js'];
const PROSE = /^[A-Za-z0-9 ,.!?'’"“”:;\-—…]+$/;
function literals(src) {
  const res = []; let i = 0;
  while (i < src.length) {
    const c = src[i];
    if (c === '/' && src[i + 1] === '/') { i = src.indexOf('\n', i); if (i < 0) break; continue; }
    if (c === '/' && src[i + 1] === '*') { i = src.indexOf('*/', i) + 2; continue; }
    if (c === "'" || c === '"' || c === '`') {
      let j = i + 1, buf = '';
      while (j < src.length) {
        const d = src[j];
        if (d === '\\') { buf += src[j + 1]; j += 2; continue; }
        if (c === '`' && d === '$' && src[j + 1] === '{') {
          // skip a balanced ${ … } expression (with nested strings/braces)
          let k = j + 2, depth = 1, q = null, expr = '';
          while (k < src.length && depth) {
            const e = src[k];
            if (q) { if (e === '\\') { expr += e + src[k + 1]; k += 2; continue; } if (e === q) q = null; }
            else if (e === "'" || e === '"' || e === '`') q = e;
            else if (e === '{') depth++;
            else if (e === '}') { depth--; if (!depth) break; }
            expr += e; k++;
          }
          buf += /^\s*(ctx\.childName|name)\s*$/.test(expr) ? NAME : '§';
          res.push(...literals(expr));
          j = k + 1; continue;
        }
        if (d === c) break;
        buf += d; j++;
      }
      res.push(buf); i = j + 1; continue;
    }
    i++;
  }
  return res;
}
for (const f of files) {
  for (let lit of literals(readFileSync(join(root, f), 'utf8'))) {
    const plain = lit.replace(/§/g, '').replace(NAME, '');
    if (!PROSE.test(plain) || /\d(px|vh|vw|%|s|ms)\b/.test(lit)) continue;
    if (!/\s/.test(lit) && !/^[A-Z][a-z']+[!?.]?$/.test(lit)) continue; // single words only if Capitalised
    add(lit);
  }
}

// 2) data-driven lines
for (const d of DOMAINS) { add(d.story); add(`You finished every adventure in ${d.world}!`); add(`You explored ${d.world}!`); }
for (const m of MISSIONS) for (const o of Object.values(m.outcomes)) add(o.reflect);
const loves = Object.fromEntries([...readFileSync(join(root, 'js/ui/card.js'), 'utf8').matchAll(/^\s+(\w+): '([^']+)',$/gm)].map(x => [x[1], x[2]]));
for (const id of ACTIVE_ATTRS) {
  const A = ATTRIBUTES[id], C = CHARACTERS[A.character];
  add(A.badge); add(`${A.name}!`);
  if (loves[id]) add(`${C.name} ${loves[id]}.`);
}
for (const C of Object.values(CHARACTERS)) { add(`Meet ${C.name}!`); add(`${C.name} is cheering for you!`); }

const list = [...out.entries()].map(([key, text]) => ({ key, text })).sort((a, b) => a.key.localeCompare(b.key));
writeFileSync(join(root, 'audio/vo/script.json'), JSON.stringify(list, null, 1));
writeFileSync(join(root, 'audio/vo/script.csv'), 'key,text\n' + list.map(x => `"${x.key}","${x.text.replace(/"/g, '""')}"`).join('\n') + '\n');
console.log(`${list.length} sentences → audio/vo/script.json, script.csv`);
