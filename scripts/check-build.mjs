// Runs after both builds: dist/ is the public site, dist/review/ is the review copy (drafts shown, not indexed).
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';

const html = (dir) => readdirSync(dir, { recursive: true }).filter((f) => f.endsWith('index.html'));
const fail = (msg) => { console.error(`✗ ${msg}`); process.exitCode = 1; };

const review = html('dist/review');
for (const f of html('dist')) {
  const h = readFileSync(`dist/${f}`, 'utf8');
  const inReview = f.startsWith('review/');
  for (const bad of ['local review only', '/Users/', 'localhost']) if (h.includes(bad)) fail(`"${bad}" left in dist/${f}`);
  if (inReview !== h.includes('content="noindex, nofollow"')) fail(`dist/${f}: only review pages carry noindex`);
  if (!inReview && h.includes('Draft for review.')) fail(`dist/${f}: a draft is on the public site`);
}
if (review.length < 2) fail('the review copy has no guide pages');

// Reviewers were sent addresses such as review/kansas.html before the design moved into the site.
for (const kind of ['states', 'countries']) {
  if (!existsSync(`dist/review/${kind}`)) continue;
  for (const id of readdirSync(`dist/review/${kind}`)) {
    writeFileSync(`dist/review/${id}.html`, `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page moved</title><meta http-equiv="refresh" content="0; url=${kind}/${id}/"><p><a href="${kind}/${id}/">This page has moved</a></p></html>\n`);
  }
}
if (!process.exitCode) console.log(`✓ public site: ${html('dist').length - review.length} pages; review copy: ${review.length} pages`);
