// Save every page from the dev server, without styles and debug attributes, so two saves can be compared:
//   node scripts/snapshot-pages.mjs /tmp/before   (then make the change)
//   node scripts/snapshot-pages.mjs /tmp/after && diff -r /tmp/before /tmp/after
import { mkdirSync, readdirSync, writeFileSync } from 'node:fs';

const out = process.argv[2];
if (!out) { console.error('Usage: node scripts/snapshot-pages.mjs <folder>'); process.exit(1); }
const base = 'http://localhost:4321/school-finance-atlas/';
const pages = ['', ...['states', 'countries'].flatMap((c) =>
  readdirSync(`src/content/${c}`).filter((n) => n.endsWith('.md')).map((n) => `${c}/${n.slice(0, -3)}/`))];

mkdirSync(out, { recursive: true });
for (const p of pages) {
  const res = await fetch(base + p);
  if (!res.ok) throw new Error(`${res.status} for ${base + p}`);
  const html = (await res.text())
    .replace(/<style[\s\S]*?<\/style>/g, '')
    .replace(/ data-astro-source-(file|loc)="[^"]*"/g, '')
    .replace(/></g, '>\n<');
  writeFileSync(`${out}/${p.replace(/\/$/, '').replace('/', '-') || 'home'}.html`, html);
}
console.log(`saved ${pages.length} pages to ${out}`);
