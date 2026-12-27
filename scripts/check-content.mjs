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
  // Every key case must also appear on the timeline, by year or by name: the timeline opens its pop-up.
  const block = (name) => fm.match(new RegExp(`^${name}:\\n([\\s\\S]*?)(?=^\\S)`, 'm'))?.[1] ?? '';
  const items = (name) => block(name).split(/^  - /m).slice(1);
  const field = (item, key) => item.match(new RegExp(`^(?:    )?${key}: "?(.*?)"?$`, 'm'))?.[1] ?? '';
  const cases = items('key_cases').map((c) => ({ year: field(c, 'year'), name: field(c, 'short_name') }));
  const events = items('timeline');
  const named = events.map((e) => field(e, 'case')).filter(Boolean);
  for (const n of named) if (cases.filter((c) => c.name === n).length !== 1) fail(f, `timeline case "${n}" must match exactly one key case short_name`);
  for (const e of events) if (field(e, 'case') && field(e, 'detail')) fail(f, `timeline entry for "${field(e, 'case')}" has both case and detail; keep one`);
  const tlYears = new Set([...block('timeline').matchAll(/^  - year: (\d{4})$/gm)].map((y) => y[1]));
  for (const c of cases) if (!tlYears.has(c.year) && !named.includes(c.name)) fail(f, `key case from ${c.year} has no timeline entry for ${c.year}`);
  if (!/^as_of: \d{4}-\d{2}-\d{2}$/m.test(fm)) fail(f, 'as_of must be a YYYY-MM-DD date');

  const status = fm.match(/^status: (\S+)/m)?.[1];
  const reviewer = fm.match(/^reviewed_by: (.*)$/m)?.[1].replace(/["']/g, '').trim();
  if (status === 'published' && !reviewer) fail(f, 'published pages need reviewed_by');
  if (status === 'published' && /_Not yet drafted\._/.test(body)) fail(f, 'published page has undrafted sections');
}

if (errors) { console.error(`\n${errors} editorial check(s) failed.`); process.exit(1); }
console.log('✓ editorial checks passed');
