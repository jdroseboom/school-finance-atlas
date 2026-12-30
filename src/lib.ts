import { getCollection } from 'astro:content';

/** Production shows only published pages; local dev shows drafts for review. */
export async function visibleStates() {
  const all = await getCollection('states');
  const list = import.meta.env.DEV ? all : all.filter((s) => s.data.status === 'published');
  return list.sort((a, b) => a.data.state.localeCompare(b.data.state));
}

/** Same rule for country pages. */
export async function visibleCountries() {
  const all = await getCollection('countries');
  const list = import.meta.env.DEV ? all : all.filter((c) => c.data.status === 'published');
  return list.sort((a, b) => a.data.country.localeCompare(b.data.country));
}

/** Same rule for the homepage's short concept sections. */
export async function visibleConcepts() {
  const all = await getCollection('concepts');
  const list = import.meta.env.DEV ? all : all.filter((c) => c.data.status === 'published');
  return list.sort((a, b) => a.data.order - b.data.order);
}

export const fmtDate = (d: Date) =>
  d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });

export const href = (path: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;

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
