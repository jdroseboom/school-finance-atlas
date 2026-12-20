// Read a source packet in parts; whole packets are too long to read in one pass.
//   node scripts/sources/packet.mjs list <state>            every section: id, lines, quote count, title
//   node scripts/sources/packet.mjs show <state> <id> ...   full sections, e.g. A2 or 2.3
//   node scripts/sources/packet.mjs find <state> <words>    every matching line, with its section id
// <state> is a folder under research/. Add --claims to read claims.md instead.
import { existsSync, readFileSync } from 'node:fs';

const args = process.argv.slice(2).filter((a) => a !== '--claims');
const file = process.argv.includes('--claims') ? 'claims.md' : 'sources.md';
const [cmd, state, ...rest] = args;
const die = (m) => { console.error(m); process.exit(2); };
if (!['list', 'show', 'find'].includes(cmd) || !state || (cmd !== 'list' && !rest.length)) die('usage: packet.mjs list|show|find <state> [ids or words] [--claims]');
const path = `research/${state}/${file}`;
if (!existsSync(path)) die(`${path} not found; run this from the project folder`);

const lines = readFileSync(path, 'utf8').split('\n');
const sections = [{ level: 0, title: '(top of file)', start: 0 }];
let fenced = false;
lines.forEach((l, i) => {
  if (/^```/.test(l)) fenced = !fenced;
  const m = !fenced && l.match(/^(#{1,4}) (.+)/);
  if (m) sections.push({ level: m[1].length, title: m[2], start: i });
});
sections.forEach((s, i) => {
  s.end = sections[i + 1]?.start ?? lines.length;
  s.id = s.title.match(/^([A-Z]?\d+(?:\.\d+)*[a-z]?)(?=[.\s:)]|$)/)?.[1] ?? `L${s.start + 1}`;
  s.quotes = lines.slice(s.start, s.end).filter((l, j, a) => l.startsWith('>') && !a[j - 1]?.startsWith('>')).length;
});

if (cmd === 'list') {
  for (const s of sections) if (s.end > s.start) console.log(`${s.id}\t${s.start + 1}-${s.end}\t${s.quotes} quotes\t${s.title.slice(0, 140)}`);
} else if (cmd === 'show') {
  for (const id of rest) {
    const hits = sections.filter((s) => s.id.toLowerCase() === id.toLowerCase());
    if (!hits.length) { console.error(`No section ${id} in ${path}; run "list" for the ids`); process.exitCode = 1; }
    for (const s of hits) {
      // A section includes its subsections.
      const next = sections.find((n) => n.start > s.start && n.level <= s.level);
      console.log(`--- ${path} lines ${s.start + 1}-${next?.start ?? lines.length}`);
      console.log(lines.slice(s.start, next?.start ?? lines.length).join('\n'));
    }
  }
} else {
  const norm = (t) => t.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').toLowerCase();
  const want = norm(rest.join(' '));
  let n = 0;
  lines.forEach((l, i) => {
    const at = norm(l).indexOf(want);
    if (at < 0) return;
    n++;
    const s = sections.findLast((x) => x.start <= i);
    console.log(`${s.id}\tline ${i + 1}\t${at > 120 ? '…' : ''}${l.slice(Math.max(0, at - 120), at + want.length + 180)}`);
  });
  console.log(`${n} matching line(s)`);
  if (!n) process.exitCode = 1;
}
