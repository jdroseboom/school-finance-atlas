// Review copy for invited readers: draft J pages, written to dist/review/ after the site builds.
// The official pages still show only published states. Turn this off by removing it from "build" in package.json.
import { copyFileSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';

// Paste the feedback form's link here. While it is empty, pages ask readers to reply to whoever sent the link.
const FEEDBACK_URL = '';

const SRC = 'design-mockups/j-scholarly-swiss';
const OUT = 'dist/review';

const send = FEEDBACK_URL ? `<a href="${FEEDBACK_URL}">Send feedback</a>` : 'Send feedback to the person who shared this link';
const banner = `<p class="v-proposal"><strong>Review copy.</strong> Not published; content may change. ${send}.</p>`;
const intro = `<section class="review-note" aria-labelledby="review-h">
<h2 id="review-h">Thank you for reviewing</h2>
<p>Please pick one or two states and read them as you would any reference page. Select the events and cases to open more detail. Then tell us:</p>
<ol><li>Which state did you read?</li><li>Where did you get lost?</li><li>Which terms were unclear?</li><li>Did anything look wrong?</li></ol>
<p>${send}.</p>
</section>`;
const css = `
/* Review copy only */
.v-proposal a { color: #fff; font-weight: 700; }
.review-note { max-width: 80rem; margin: var(--space-m) auto 0; padding: 0 var(--space-m); }
.review-note h2 { font-size: var(--step-2); }
.review-note p, .review-note ol { max-width: 46rem; margin-top: var(--space-xs); }
.review-note ol { padding-left: 1.3em; }
`;

const once = (html, pattern, to, what, file) => {
  const n = (html.match(new RegExp(pattern.source, 'g')) ?? []).length;
  if (n !== 1) throw new Error(`build-review: expected one ${what} in ${file}, found ${n}`);
  return html.replace(pattern, () => to);
};

mkdirSync(OUT, { recursive: true });
const files = readdirSync(SRC).filter((f) => f.endsWith('.html'));
for (const f of files) {
  let h = readFileSync(`${SRC}/${f}`, 'utf8');
  h = once(h, /<p class="v-proposal">[^<]*<\/p>/, banner, 'draft banner', f);
  h = once(h, /<title>([^<]*?) · School Finance Atlas[^<]*<\/title>/, `<title>${h.match(/<title>([^<·]*?) ·/)[1]} · School Finance Atlas (review copy)</title><meta name="robots" content="noindex, nofollow">`, 'title', f);
  h = once(h, /\.\.\/site\.css/, 'site.css', 'stylesheet link', f);
  // Owner's notes, shown only in local previews.
  h = h.replace(/<section class="notice notice--review"[\s\S]*?<\/section>/g, '');
  if (f === 'index.html') h = once(h, /<main id="main" tabindex="-1">/, `<main id="main" tabindex="-1">${intro}`, 'main element', f);
  else h = once(h, /<p class="v-cite__text">[\s\S]*?<\/p>/, '<p class="v-cite__text">This is a review copy. Please do not cite it; the published page will have its own address.</p>', 'citation', f);
  for (const bad of ['local review only', '/Users/', 'localhost', 'href="#draft"']) if (h.includes(bad)) throw new Error(`build-review: "${bad}" left in ${f}`);
  writeFileSync(`${OUT}/${f}`, h);
}
copyFileSync('design-mockups/site.css', `${OUT}/site.css`);
writeFileSync(`${OUT}/variant.css`, readFileSync(`${SRC}/variant.css`, 'utf8') + css);
console.log(`✓ review copy: ${files.length} pages in ${OUT}`);
