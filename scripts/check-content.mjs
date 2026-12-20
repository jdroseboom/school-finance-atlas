// Editorial checks that run before every build. Fails the build on any error.
import { existsSync, readdirSync, readFileSync } from 'node:fs';

// Countries may have several allocation mechanisms, so their second heading differs.
const COLLECTIONS = [
  { dir: 'src/content/states', method: 'How the formula works' },
  { dir: 'src/content/countries', method: 'How the money is allocated' },
];
const sectionsFor = (method) => [
  'At a glance', method, 'Where the money comes from',
  'Reform history', 'Key cases', 'What to watch',
  // "Sources" is generated from front matter by the page template.
];
let errors = 0;
const fail = (f, msg) => { console.error(`✗ ${f}: ${msg}`); errors++; };

const files = COLLECTIONS.filter((c) => existsSync(c.dir)).flatMap((c) =>
  readdirSync(c.dir).filter((n) => n.endsWith('.md')).map((n) => ({ f: `${c.dir}/${n}`, SECTIONS: sectionsFor(c.method) })));

for (const { f, SECTIONS } of files) {
  const text = readFileSync(f, 'utf8');
  const m = text.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!m) { fail(f, 'missing front matter'); continue; }
  const [, fm, body] = m;

  const headings = [...body.matchAll(/^## (.+)$/gm)].map((h) => h[1].trim());
  if (headings.join('|') !== SECTIONS.join('|')) {
    fail(f, `body sections must be exactly, in order: ${SECTIONS.join(' / ')}. Found: ${headings.join(' / ')}`);
  }
  // Every key case must also appear on the timeline (same year): the timeline opens its pop-up.
  const block = (name) => fm.match(new RegExp(`^${name}:\\n([\\s\\S]*?)(?=^\\S)`, 'm'))?.[1] ?? '';
  const caseYears = [...block('key_cases').matchAll(/^    year: (\d{4})$/gm)].map((y) => y[1]);
  const tlYears = new Set([...block('timeline').matchAll(/^  - year: (\d{4})$/gm)].map((y) => y[1]));
  for (const y of caseYears) if (!tlYears.has(y)) fail(f, `key case from ${y} has no timeline entry for ${y}`);
  if (!/^as_of: \d{4}-\d{2}-\d{2}$/m.test(fm)) fail(f, 'as_of must be a YYYY-MM-DD date');

  const status = fm.match(/^status: (\S+)/m)?.[1];
  const reviewer = fm.match(/^reviewed_by: (.*)$/m)?.[1].replace(/["']/g, '').trim();
  if (status === 'published' && !reviewer) fail(f, 'published pages need reviewed_by');
  if (status === 'published' && /_Not yet drafted\._/.test(body)) fail(f, 'published page has undrafted sections');
}

if (errors) { console.error(`\n${errors} editorial check(s) failed.`); process.exit(1); }
console.log('✓ editorial checks passed');
