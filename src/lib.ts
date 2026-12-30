import { getCollection } from 'astro:content';

/** The review copy (REVIEW=1) shows drafts to invited readers, without the owner's notes. */
export const REVIEW = process.env.REVIEW === '1';
const showDrafts = import.meta.env.DEV || REVIEW;

/** Production shows only published pages; local dev and the review copy show drafts. */
export async function visibleStates() {
  const all = await getCollection('states');
  const list = showDrafts ? all : all.filter((s) => s.data.status === 'published');
  return list.sort((a, b) => a.data.state.localeCompare(b.data.state));
}

/** Same rule for country pages. */
export async function visibleCountries() {
  const all = await getCollection('countries');
  const list = showDrafts ? all : all.filter((c) => c.data.status === 'published');
  return list.sort((a, b) => a.data.country.localeCompare(b.data.country));
}

/** Same rule for the homepage's short concept sections. */
export async function visibleConcepts() {
  const all = await getCollection('concepts');
  const list = showDrafts ? all : all.filter((c) => c.data.status === 'published');
  return list.sort((a, b) => a.data.order - b.data.order);
}

/** The United Kingdom's nations, whose pages sit under it. */
export const NATIONS = ['england', 'scotland', 'wales', 'northern-ireland'];

export const fmtDate = (d: Date) =>
  d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });

export const href = (path: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;

/** The name in the byline, the citations and the About page. */
export const AUTHOR = 'John Roseboom';

/** The site's own address for a page, for citations: no "https://". */
export const address = (site: URL | undefined, path: string) => `${site?.host}${href(path)}`;

/** First sentence of the "At a glance" paragraph. It ends before a capital letter, so "K.S.A. 72-5131" is not cut. */
export const firstSentence = (html: string) => {
  const p = html.match(/<h2 id="at-a-glance">[\s\S]*?<p>([\s\S]*?)<\/p>/)?.[1] ?? '';
  return p && p.split(/\. (?=[A-Z])/)[0].replace(/\.$/, '') + '.';
};

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
/** Minimal inline Markdown for front-matter text: paragraphs, [links](url), **bold**, *italics*. */
export const inlineMd = (src: string) =>
  src
    .trim()
    .split(/\n\s*\n/)
    .map((para) =>
      '<p>' +
      esc(para.trim())
        .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, '<a href="$2">$1</a>')
        .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
        .replace(/(^|[^*])\*([^*]+)\*/g, '$1<em>$2</em>') +
      '</p>',
    )
    .join('');
