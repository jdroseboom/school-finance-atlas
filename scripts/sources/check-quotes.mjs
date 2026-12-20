// usage: node scripts/sources/check-quotes.mjs research/<state>/sources.md [--labels]
// Reads the saved texts in source-text/ beside the packet.
// Every blockquote in a "### " source must appear word for word (whitespace collapsed) in that source's File.
import fs from 'node:fs'; import path from 'node:path'; 
if (!process.argv[2]) { console.error('usage: node scripts/sources/check-quotes.mjs research/<state>/sources.md [--labels]'); process.exit(2); }
const dir = path.join(path.dirname(path.resolve(process.argv[2])), 'source-text');
if (!fs.existsSync(dir)) { console.error(`No saved source texts at ${dir}; the quotes cannot be rechecked.`); process.exit(2); }
const ws = s => s.replace(/[\s\u00a0]+/g, ' ').trim();
const cache = {};
const load = f => cache[f] ??= ws(fs.readFileSync(path.join(dir, f), 'utf8')
  .replace(/\n\s*\d+\s*\n=== PAGE \d+ ===\n/g, '\n').replace(/\n?=== PAGE \d+ ===\n/g, '\n'));
const tally = { ok: 0, missing: 0, nofile: 0 }; const warn = [];
let src = '(none)', files = [], q = [], fact = '', start = 0;
const flush = () => {
  if (!q.length) return; const text = ws(q.join(' ')); q = [];
  if (!files.length) { tally.nofile++; console.log(`NO FILE  line ${start} [${src}]`); return; }
  let hit = false;
  for (const f of files) { try { if (load(f).includes(text)) hit = true; } catch { console.log(`UNREADABLE ${f} [${src}]`); } }
  if (hit) tally.ok++; else { tally.missing++; console.log(`MISSING  line ${start} [${src}]\n   ${text.slice(0, 220)}`); }
  for (const n of fact.match(/\$?\d[\d,]*\.?\d*/g) ?? []) {
    const bare = n.replace(/[$.,]+$/,'').replace(/^\$/, '');
    if (bare.length > 2 && !text.includes(bare)) warn.push(`line ${start} [${src}] label figure ${n} not in quote`);
  }
};
fs.readFileSync(process.argv[2], 'utf8').split('\n').forEach((l, i) => {
  if (l.startsWith('>')) { if (!q.length) start = i + 1; q.push(l.replace(/^>\s?/, '')); return; }
  flush();
  if (/^#{2,3} /.test(l)) { src = l.replace(/^#+ /, '').slice(0, 70); files = []; fact = ''; }
  const f = l.match(/^- File: (.+)$/); if (f) files = f[1].split(',').map(x => x.trim().replace(/`/g, '').replace(/^source-text\//, ''));
  if (l.startsWith('**Fact:**')) fact = l;
});
flush();
console.log(`\n${tally.ok} matched, ${tally.missing} missing, ${tally.nofile} without a file`);
if (process.argv[3] === '--labels') warn.forEach(w => console.log('LABEL ' + w));
process.exit(tally.missing + tally.nofile ? 1 : 0);
