// Editorial checks that run before every build. Fails the build on any error.
import { readdirSync, readFileSync } from 'node:fs';

const DIR = 'src/content/states';
const SECTIONS = [
  'At a glance', 'How the formula works', 'Where the money comes from',
  'Reform history', 'Key cases', 'What to watch',
  // "Sources" is generated from front matter by the page template.
];
let errors = 0;
const fail = (f, msg) => { console.error(`✗ ${f}: ${msg}`); errors++; };

for (const f of readdirSync(DIR).filter((n) => n.endsWith('.md'))) {
  const text = readFileSync(`${DIR}/${f}`, 'utf8');
  const m = text.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) { fail(f, 'missing front matter'); continue; }
  const [, fm, body] = m;

  const headings = [...body.matchAll(/^## (.+)$/gm)].map((h) => h[1].trim());
  if (headings.join('|') !== SECTIONS.join('|')) {
    fail(f, `body sections must be exactly, in order: ${SECTIONS.join(' / ')}. Found: ${headings.join(' / ')}`);
  }
  if (!/^as_of: \d{4}-\d{2}-\d{2}$/m.test(fm)) fail(f, 'as_of must be a YYYY-MM-DD date');

  const status = fm.match(/^status: (\S+)/m)?.[1];
  const reviewer = fm.match(/^reviewed_by: (.*)$/m)?.[1].replace(/["']/g, '').trim();
  if (status === 'published' && !reviewer) fail(f, 'published pages need reviewed_by');
  if (status === 'published' && /_Not yet drafted\._/.test(body)) fail(f, 'published page has undrafted sections');
}

if (errors) { console.error(`\n${errors} editorial check(s) failed.`); process.exit(1); }
console.log('✓ editorial checks passed');
